"""Flat Formex row list for compiler.frontends.fmx.run --meta, from the canonical EU corpus metadata.

usage: python tools/fmx_instruments_meta.py METADATA.jsonl OUT.jsonl
One output row per Formex zip: every instrument whose text_file is a .fmx4.zip under instruments/
(path = text_file), then every linked Formex manifestation (path as held, record_celex = instrument).
Field mapping for instrument rows (no field is invented; a missing value stays missing):
  source_url    <- retrieval_url, else acquisition.source_url, else acquisition.issue_zip_url, else official_url
  retrieved_utc <- archive_retrieved_utc, else acquisition.retrieved_utc
  sha256        <- sha256 (the held instrument file); members_sha256 as held
  note          <- text_representation, acquisition method and source archive sha256 where held
Run with --corpus <corpus>/instruments and --only <instrument celex list>: the manifestation rows then
only widen the held set used for reference resolution, so it equals the set of the manifestation pass
plus the instrument celex."""
import json, sys


def instrument_row(r):
    acq = r.get("acquisition") or {}
    z = {"celex": r["celex"], "path": r["text_file"], "sha256": r.get("sha256"), "format": "fmx4.zip",
         "language": r.get("language"), "version_date": None, "origin_set": "instruments"}
    z["source_url"] = (r.get("retrieval_url") or acq.get("source_url") or acq.get("issue_zip_url")
                       or r.get("official_url"))
    z["retrieved_utc"] = r.get("archive_retrieved_utc") or acq.get("retrieved_utc")
    if r.get("members_sha256"):
        z["members_sha256"] = r["members_sha256"]
    if r.get("attribution"):
        z["attribution"] = r["attribution"]
    note = ["text_representation=" + str(r.get("text_representation"))]
    if acq.get("method"):
        note.append("acquisition=" + acq["method"])
    src = acq.get("source_archive_sha256") or r.get("archive_sha256")
    if src and src != r.get("sha256"):
        note.append("source_archive_sha256=" + src)
    z["note"] = "; ".join(note)
    return z


def rows(path):
    inst, man = [], []
    with open(path, encoding="utf-8") as f:
        for l in f:
            if not l.strip():
                continue
            r = json.loads(l)
            tf = str(r.get("text_file") or "")
            if tf.startswith("instruments/") and tf.endswith(".fmx4.zip"):
                inst.append(instrument_row(r))
            for m in r.get("manifestations") or []:
                if isinstance(m, dict) and (m.get("format") == "fmx4.zip" or str(m.get("path", "")).endswith(".fmx4.zip")):
                    z = dict(m)
                    z.setdefault("record_celex", r.get("celex"))
                    z["origin_set"] = "manifestations"
                    man.append(z)
    return inst, man


def main():
    inst, man = rows(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        for z in inst + man:
            f.write(json.dumps(z, sort_keys=True) + "\n")
    print(json.dumps({"instruments": len(inst), "manifestations": len(man),
                      "no_source_url": sum(1 for z in inst if not z["source_url"]),
                      "no_retrieved": sum(1 for z in inst if not z["retrieved_utc"])}))


if __name__ == "__main__":
    main()
