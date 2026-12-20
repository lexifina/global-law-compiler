"""Independent probe of the build store core: duplicate trees, promotion and roll back as seen by
a concurrent reader and across killed writers, generations, collection, reader, and a folder
beside the store. Synthetic data only. Manifests come from the store's own smoke builder; every
assertion is made here. Usage: python store_probe.py <clone root> <scratch folder>
A writer that finds a staging release left by a killed writer drops it with discard_staging
before staging its own. Each value is [right, examined]; the two killed_writer_rounds rows are counts, not thresholds."""
import sys, json, tempfile, shutil, threading, hashlib, pathlib, subprocess, random, time

CHILD = '''import sys
sys.path.insert(0, %r)
from compiler.store import Store, smoke
s = Store(%r); i = int(sys.argv[1])
st = s.pointer()["staging"]
if st: s.discard_staging(st["release"])
while True:
    r = "k%%d" %% i
    s.stage_release(smoke._manifest(s, r, i), min_free_bytes=0)
    s.sign_off(r, role="probe", statement="synthetic release of the probe"); s.promote(r); i += 1
'''

def main(clone, scratch):
    sys.path.insert(0, clone)
    from compiler.store import Store, smoke
    ids = lambda s: tuple(smoke._ids(s.pointer()))
    out = {}; rnd = random.Random(20261215)
    work = pathlib.Path(tempfile.mkdtemp(prefix="store-probe-", dir=scratch))
    try:
        beside = work / "index-standin"; beside.mkdir()
        (beside / "levels.parquet").write_bytes(b"x" * 4096)
        listing = lambda: sorted((p.name, p.stat().st_size, p.stat().st_mtime_ns,
                                  hashlib.sha256(p.read_bytes()).hexdigest()) for p in beside.iterdir())
        before = listing()
        root = work / "store"; store = Store.init(root)
        ok = 0
        for seed in range(100, 140):
            t = smoke._tables("acts", seed)
            k1 = store.put_tree(t); st = store.stats(); keys = set(store.object_keys())
            k2 = store.put_tree(dict(reversed(list(t.items()))))
            ok += k1 == k2 and store.stats() == st and set(store.object_keys()) == keys
        orphans = set(store.object_keys())
        out["duplicate_tree_stored_once"] = [ok, 40]
        legal = {ids(store)}; seen = []; errs = []; stop = []
        def reader():
            ro = Store(root, read_only=True)
            while not stop:
                try: seen.append(ids(ro))
                except Exception as e: errs.append(repr(e)[:90])
        th = threading.Thread(target=reader); th.start()
        steps = land = gens = refused = 0
        def step(want):
            nonlocal steps, land, gens
            legal.add(ids(store)); steps += 1
            land += ids(store)[0] == want; gens += len(store.generations()) <= 2
        for i in range(1, 13):
            r = "r%d" % i
            store.stage_release(smoke._manifest(store, r, i), min_free_bytes=0)
            if i == 1:
                try: store.promote(r)
                except Exception: refused = int(ids(store)[0] is None)
                legal.add(ids(store))
            store.sign_off(r, role="probe", statement="synthetic release of the probe")
            store.promote(r); step(r)
            if i % 3 == 2:
                prev = ids(store)[1]; store.rollback(); step(prev)
        stop.append(1); th.join()
        out["promotion_without_sign_off_refused"] = [refused, 1]
        out["reader_sees_only_whole_pointer_states"] = [sum(s in legal for s in seen), len(seen) + len(errs)]
        out["promote_and_roll_back_land_on_the_expected_release"] = [land, steps]
        out["at_most_2_generations_after_every_step"] = [gens, steps]
        keep = [g["release"] for g in store.generations()]
        ro = Store(root, read_only=True)
        def whole(s, which):
            rel = s.release(which)
            return sum(1 for u in rel.units() for t in rel.tables(u) if rel.read(u, t, check=True) is not None)
        b4 = set(store.object_keys()); store.gc(dry_run=True, grace_seconds=0)
        out["dry_run_removes_nothing"] = [int(set(store.object_keys()) == b4), 1]
        store.gc(grace_seconds=0); after = set(store.object_keys())
        out["collection_removes_every_orphan_object"] = [len(orphans - after), len(orphans)]
        out["kept_generations_read_whole_after_collection"] = [sum(whole(ro, k) for k in keep), 4 * len(keep)]
        store.gc(grace_seconds=0)
        out["second_collection_removes_nothing"] = [int(set(store.object_keys()) == after), 1]
        out["every_object_hashes_to_its_key"] = [sum(hashlib.sha256(store.read_blob(k)).hexdigest() == k for k in after), len(after)]
        try: ro.put_blob(b"x"); wrote = 1
        except Exception: wrote = 0
        out["read_only_store_refuses_a_write"] = [1 - wrote, 1]
        child = work / "child.py"; child.write_text(CHILD % (clone, str(root)))
        usable = moved = left = 0; last = ids(store)[0]; kerr = []
        for n in range(20):
            p = subprocess.Popen([sys.executable, str(child), str(1000 * (n + 1))],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(rnd.uniform(0.3, 0.7)); p.kill(); p.wait()
            try:
                r2 = Store(root, read_only=True); cur = ids(r2)[0]
                usable += whole(r2, "current") == 4; moved += cur != last; last = cur
                left += bool(r2.pointer()["staging"])
            except Exception as e: kerr.append(repr(e)[:120])
        out["store_whole_after_a_killed_writer"] = [usable, 20]
        out["killed_writer_rounds_that_had_promoted"] = [moved, 20]
        out["killed_writer_rounds_that_left_a_staging_release"] = [left, 20]
        try:
            w = Store(root); st = w.pointer()["staging"]
            if st: w.discard_staging(st["release"])
            out["left_over_staging_dropped_by_discard_staging"] = [int(not w.pointer()["staging"]), 1]
            w.stage_release(smoke._manifest(w, "z1", 77), min_free_bytes=0)
            w.sign_off("z1", role="probe", statement="synthetic release of the probe"); w.promote("z1")
            good = int(ids(w)[0] == "z1" and len(w.generations()) <= 2 and whole(Store(root, read_only=True), "current") == 4)
        except Exception as e: good = 0; kerr.append(repr(e)[:120])
        out["writer_works_after_killed_writers"] = [good, 1]
        out["folder_beside_the_store_unchanged"] = [int(listing() == before and sorted(
            p.name for p in work.iterdir()) == ["child.py", "index-standin", "store"]), 1]
        out["errors"] = errs[:2] + kerr[:3]
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return out

if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1], sys.argv[2]), indent=1))
