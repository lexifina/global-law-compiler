"""Identity for court decision trees: every key comes from the identity core (compiler.ids at
CORE_PIN, an untracked copy at the pin, kept out of git by the local exclude). Work and expression keys are minted by the registry,
one pair per decision, bound in <registry>.bind.jsonl so a restart or a new shard reuses them.
The parser never makes a provision key (the resolver does)."""
import fcntl, hashlib, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
from compiler.ids import canon, keys as K, registry  # noqa: E402

CORE_PIN = "97e42aad3cd9de74dd704ed90738f0651e7b2425"
KEY_SPEC = "identity/1@" + CORE_PIN
GENERATION = "courts-b1"
SCHEMA_ID = "glc-ast-schema/31-tables"
IdentityError = K.IdentityError


def sha(b):
    return hashlib.sha256(b).hexdigest()


BIND_FIELDS = ("decision", "work", "expression", "generation", "seq", "work_seq", "prev", "hash")
BIND_GENESIS = "0" * 64


def bind_hash(b):
    """Chained digest of one binding line: every field but the hash itself, with the previous line's hash."""
    body = json.dumps({f: b[f] for f in BIND_FIELDS if f != "hash"}, sort_keys=True, ensure_ascii=False)
    return sha(("courts-binding\n" + body).encode("utf-8"))


class Minter:
    """Registry-minted (work, expression) per decision id, in call order (callers sort input).
    Without a path one process-wide in-memory namespace is shared (tests, dev runs)."""
    _shared = None

    def __new__(cls, path=None, generation=GENERATION):
        if path is None:
            if cls._shared is None or cls._shared.gen != generation:
                cls._shared = super().__new__(cls)
                cls._shared._init(None, generation)
            return cls._shared
        self = super().__new__(cls)
        self._init(path, generation)
        return self

    def __init__(self, path=None, generation=GENERATION):
        pass

    def _init(self, path, generation):
        self.reg, self.gen, self.seen, self.path = registry.Registry(path), generation, {}, path
        self.bind = None if path is None else path + ".bind.jsonl"
        self.bseq, self.bhead = 0, BIND_GENESIS
        if self.bind and os.path.exists(self.bind):
            rows, last = self.reg.rows, 0
            with open(self.bind, encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    b = json.loads(line)
                    if set(b) != set(BIND_FIELDS):
                        raise ValueError("binding_unauthenticated line %d: fields %s" % (i, sorted(b)))
                    if b["seq"] != i or b["prev"] != self.bhead or b["hash"] != bind_hash(b):
                        raise ValueError("binding_chain line %d: %s" % (i, b["decision"]))
                    w, x, ws = b["work"], b["expression"], b["work_seq"]
                    self.reg.require(w, "work"); self.reg.require(x, "expression")
                    # the registry (its own hash chain) is the independent record: the pair was minted
                    # as two consecutive rows, in the order of the binding lines, in this generation
                    if type(ws) is not int or not last < ws < len(rows) \
                            or rows[ws - 1].get("key") != w or rows[ws].get("key") != x \
                            or rows[ws - 1].get("op") != "mint" or rows[ws].get("op") != "mint" \
                            or rows[ws - 1].get("generation") != b["generation"] \
                            or rows[ws].get("generation") != b["generation"]:
                        raise ValueError("binding_registry line %d: %s not the pair minted at registry row %s"
                                         % (i, b["decision"], ws))
                    last = ws + 1
                    if b["decision"] in self.seen:
                        raise ValueError("binding_conflict line %d: %s" % (i, b["decision"]))
                    self.seen[b["decision"]] = (w, x)
                    self.bseq, self.bhead = i, b["hash"]
            used = [k for p in self.seen.values() for k in p]
            if len(used) != len(set(used)):
                raise ValueError("binding_reuse: one key bound to two decisions")
        elif self.bind and self.reg.rows:
            raise ValueError("binding_store_missing: registry %s has rows but no %s" % (path, self.bind))
        self.recovered, self.pending = [], []
        if self.bind and os.path.exists(self.bind):
            # a stop between minting a pair and writing its binding line leaves unbound mints after the last
            # bound pair. They are only noted here; recover() retires them with a tombstone once the caller
            # has checked every pinned shard head (verify_against), so a rejected restart writes nothing
            for r in self.reg.rows[last:]:
                if r.get("op") == "mint" and r.get("kind") in ("work", "expression") \
                        and not self.reg.is_retired(r["key"]):
                    self.pending.append(r["key"])
        if self.bind:
            held = {k for k, r in self.reg.keys.items() if r.get("kind") in ("work", "expression")
                    and not self.reg.is_retired(k) and k not in self.pending}
            bound = {k for p in self.seen.values() for k in p}
            if held != bound:
                raise ValueError("binding_incomplete: %d minted keys unbound, %d bound keys not held"
                                 % (len(held - bound), len(bound - held)))

    def recover(self):
        """Retire the noted trailing unbound mints (a retired key is never given again) and record them.
        Call after every pinned head has been checked; minting calls it first."""
        for k in self.pending:
            r = self.reg.require(k)
            z = canon.hashed_key("tombstone", ["courts-interrupted-mint", k, r["hash"]])
            self.reg.retire(k, z, self.gen)
            self.recovered.append(k)
        if self.pending:
            print("binding_recovered: retired %d unbound trailing keys %s" % (len(self.pending), self.pending),
                  file=sys.stderr)
        self.pending = []

    def head(self):
        """The binding chain head and the registry head: pinned in every shard manifest (bulk), the
        record that is independent of the binding file."""
        return dict(bind_seq=self.bseq, bind_hash=self.bhead, registry=self.reg.head())

    def verify_against(self, pin):
        """A pinned head must be a prefix of the binding chain read now (same line, same hash)."""
        if not pin:
            return
        n = pin["bind_seq"]
        if n > self.bseq:
            raise ValueError("binding_truncated: pinned line %d, file has %d" % (n, self.bseq))
        h = BIND_GENESIS
        if n:
            with open(self.bind, encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    if i == n:
                        h = json.loads(line)["hash"]; break
        if h != pin["bind_hash"]:
            raise ValueError("binding_pin: line %d differs from the pinned head" % n)
        self.reg.verify_against(pin["registry"])

    def work_expr(self, did):
        if did not in self.seen:
            if self.pending:
                self.recover()
            pair = (self.reg.mint("work", "first_seen", self.gen),
                    self.reg.mint("expression", "first_seen", self.gen))
            if self.bind:
                b = dict(decision=did, work=pair[0], expression=pair[1], generation=self.gen,
                         seq=self.bseq + 1, work_seq=len(self.reg.rows) - 1, prev=self.bhead)
                b["hash"] = bind_hash(b)
                with open(self.bind, "a", encoding="utf-8") as f:
                    fcntl.flock(f.fileno(), fcntl.LOCK_EX)
                    f.write(json.dumps(b, sort_keys=True) + "\n")
                    f.flush(); os.fsync(f.fileno())
                self.bseq, self.bhead = b["seq"], b["hash"]
            self.seen[did] = pair
        return self.seen[did]
