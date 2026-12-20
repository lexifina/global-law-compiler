"""Bundle loader. A bundle is a directory:
  manifest.json            {"branch", "commit", "run", "key_spec"?, "releasable"?, ...}
  tables/<table>.jsonl     one JSON object per row
  blobs/<sha256>           bytes of each source file and each extracted text, named by hash
"""
import hashlib, json, os

class Bundle:
    def __init__(self, manifest=None, tables=None, blobs=None, path=None):
        self.manifest = manifest or {}
        self.tables = tables or {}
        self.blobs = blobs or {}
        self.path = path

    def rows(self, t):
        return self.tables.get(t, [])

    @classmethod
    def load(cls, path):
        with open(os.path.join(path, "manifest.json"), encoding="utf-8") as f:
            man = json.load(f)
        tables = {}
        tdir = os.path.join(path, "tables")
        for fn in sorted(os.listdir(tdir)):
            if fn.endswith(".jsonl"):
                with open(os.path.join(tdir, fn), encoding="utf-8") as f:
                    tables[fn[:-6]] = [json.loads(l) for l in f if l.strip()]
        blobs = {}
        bdir = os.path.join(path, "blobs")
        if os.path.isdir(bdir):
            for fn in os.listdir(bdir):
                with open(os.path.join(bdir, fn), "rb") as f:
                    blobs[fn] = f.read()
        return cls(man, tables, blobs, path)

    def save(self, path):
        os.makedirs(os.path.join(path, "tables"), exist_ok=True)
        os.makedirs(os.path.join(path, "blobs"), exist_ok=True)
        _atomic(os.path.join(path, "manifest.json"),
                json.dumps(self.manifest, sort_keys=True, indent=1).encode())
        for t, rows in self.tables.items():
            data = "".join(canon(r) + "\n" for r in rows).encode()
            _atomic(os.path.join(path, "tables", t + ".jsonl"), data)
        for h, b in self.blobs.items():
            _atomic(os.path.join(path, "blobs", h), b)

    def copy(self):
        return Bundle(json.loads(json.dumps(self.manifest)),
                      json.loads(json.dumps(self.tables)), dict(self.blobs), self.path)

    def digest(self):
        h = hashlib.sha256()
        for t in sorted(self.tables):
            h.update(t.encode() + b"\0")
            for line in sorted(canon(r) for r in self.tables[t]):
                h.update(line.encode() + b"\n")
        for k in sorted(self.blobs):
            h.update(k.encode() + hashlib.sha256(self.blobs[k]).digest())
        return h.hexdigest()

def canon(r):
    return json.dumps(r, sort_keys=True, ensure_ascii=False, separators=(",", ":"))

def _atomic(p, data):
    tmp = p + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, p)
