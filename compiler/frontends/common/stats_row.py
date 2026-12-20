"""One reading of a per-tree stats.jsonl row, whichever frontend wrote it.

Frontends write stats rows with different field names for the same facts:
  failed checks : "failed_checks" (list of names) or "checks_failed" (dict name -> detail)
  validator     : "validator" ("pass"/"fail") or "validator_ok" (bool)
  replay        : "replay" ("pass"/"ok"/"fail"/...)
  source hash   : "sha_ok" (bool)
normalize(row) returns a StatsRow with one meaning per field; unknown fields stay in .extra.
A frontend keeps writing its own row; consumers (measurement, verifiers) read through this.
New frontends should write: id, tree_id, sha_ok, validator ("pass"/"fail"), failed_checks (list),
provisions, stated, unparsed, unit.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Iterable, Iterator

_PASS = {"pass", "ok", "true", "passed"}
_FAIL = {"fail", "failed", "false", "error"}
_KNOWN = {"id", "tree_id", "sha_ok", "validator", "validator_ok", "failed_checks", "checks_failed",
          "replay", "provisions", "stated", "unparsed", "unit", "errors"}


def _verdict(v: Any) -> bool | None:
    if v is None:
        return None
    if isinstance(v, bool):
        return v
    s = str(v).strip().lower()
    if s in _PASS:
        return True
    if s in _FAIL:
        return False
    return None


@dataclass(frozen=True)
class StatsRow:
    id: str | None
    tree_id: str | None
    sha_ok: bool | None
    validator_ok: bool | None
    replay_ok: bool | None
    failed: dict[str, str]          # check name -> detail ("" when the writer gave a list)
    errors: tuple[str, ...]
    provisions: int | None
    stated: int | None
    unparsed: int | None
    unit: str | None
    extra: dict[str, Any] = field(default_factory=dict)

    @property
    def has_tree(self) -> bool:
        return bool(self.tree_id)

    @property
    def basic_ok(self) -> bool:
        """A tree exists, its source hash matches, the validator did not fail and no check failed."""
        return (self.has_tree and self.sha_ok is True and self.validator_ok is not False
                and not self.failed and not self.errors)

    @property
    def count_ok(self) -> bool | None:
        """B1 check 4 for this row: None when the source states no count."""
        if self.stated is None or self.provisions is None:
            return None
        return self.stated == self.provisions


def _failed(row: dict) -> dict[str, str]:
    out: dict[str, str] = {}
    fc = row.get("failed_checks")
    if isinstance(fc, dict):
        out.update({str(k): str(v) for k, v in fc.items()})
    elif isinstance(fc, (list, tuple)):
        out.update({str(k): "" for k in fc})
    cf = row.get("checks_failed")
    if isinstance(cf, dict):
        out.update({str(k): str(v) for k, v in cf.items()})
    elif isinstance(cf, (list, tuple)):
        out.update({str(k): "" for k in cf})
    return out


def _int(v: Any) -> int | None:
    return v if isinstance(v, int) and not isinstance(v, bool) else None


def normalize(row: dict) -> StatsRow:
    if "validator_ok" in row:
        vok = _verdict(row.get("validator_ok"))
    else:
        vok = _verdict(row.get("validator"))
    errs = row.get("errors") or []
    if isinstance(errs, str):
        errs = [errs]
    return StatsRow(
        id=row.get("id"), tree_id=row.get("tree_id") or None,
        sha_ok=_verdict(row.get("sha_ok")), validator_ok=vok,
        replay_ok=_verdict(row.get("replay")), failed=_failed(row),
        errors=tuple(str(e) for e in errs), provisions=_int(row.get("provisions")),
        stated=_int(row.get("stated")), unparsed=_int(row.get("unparsed")),
        unit=row.get("unit"), extra={k: v for k, v in row.items() if k not in _KNOWN})


def read(lines: Iterable[str]) -> Iterator[StatsRow]:
    """Rows from stats.jsonl lines; blank lines skipped, bad JSON raises with the line number."""
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            yield normalize(json.loads(line))
        except json.JSONDecodeError as e:
            raise ValueError(f"stats line {n}: {e}") from e


def summary(rows: Iterable[StatsRow]) -> dict[str, Any]:
    n = trees = ok = 0
    by_check: dict[str, int] = {}
    for r in rows:
        n += 1
        trees += r.has_tree
        ok += r.basic_ok
        for c in r.failed:
            by_check[c] = by_check.get(c, 0) + 1
    return {"rows": n, "trees": trees, "basic_ok": ok,
            "basic_rate": (ok / trees) if trees else None, "failed_by_check": by_check}
