"""Family adapter F2A: landing folder, one file per provision.

Interface (WIP): units.load_units(manifest) -> list of unit dicts;
adapter.build_act(unit, act_row, files) -> Bundle rows for one act tree;
run.main(argv) -> shards s00.. under the build store.
Pins: glcv harness from glc-verify c2e0eeb; frontends/__init__ from glc-p1-uk.
"""
