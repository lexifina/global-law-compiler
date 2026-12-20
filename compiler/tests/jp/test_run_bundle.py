"""Routing of corpus files: held listings, tax profile, emitted text (P5)."""
from jp_git import run_bundle as R

LAWS = {"act/1898/014": "131AC0000000014", "act/1965/033": "340AC0000000033"}


def test_root_files_held():
    assert R.route_of("LICENSE", LAWS)[:2] == ("held", "repository_root_file")


def test_readme_is_gold_listing_not_parsed():
    assert R.route_of("act/1898/014/README.md", LAWS) == ("held", "gold_listing", "act/1898/014")


def test_order_listing_held():
    assert R.route_of("act/1898/014/suppl/order.txt", LAWS)[:2] == ("held", "listing")


def test_tax_act_is_profile():
    assert R.route_of("act/1965/033/art-001.md", LAWS)[:2] == ("profile", "tax_act")


def test_text_emitted():
    assert R.route_of("act/1898/014/suppl/h11-125.md", LAWS) == ("emit", None, "act/1898/014")


def test_folder_without_listing_held():
    assert R.route_of("act/1999/999/art-001.md", LAWS)[:2] == ("held", "no_law_listing")
