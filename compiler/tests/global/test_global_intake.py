"""Census path gate, using only an in-memory filesystem model."""
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
import stat
from types import SimpleNamespace
import intake_paths


class Intake(TestCase):
    def setUp(self):
        self.root = Path('/virtual')
        self.home = self.root / 'jud/corpora'
        self.seen = []
        self.modes = {}

        def lookup(path):
            self.seen.append(path)
            if path in self.modes:
                mode = self.modes[path]
                if mode is None:
                    raise PermissionError
            elif path.name == 'SEALED.md':
                raise FileNotFoundError
            else:
                mode = stat.S_IFREG if path.suffix else stat.S_IFDIR
            return SimpleNamespace(st_mode=mode)

        self.enterContext(patch.object(Path, 'lstat', lookup))

    def test_excluded_before_lookup(self):
        for name in ('coe-ecthr', '.stage', '../other', 'x/y', '', '.', '..', '/tmp'):
            with self.subTest(name=name):
                self.assertFalse(intake_paths.member(self.home, name))
        self.assertEqual([], self.seen)

    def test_ancestor_gate(self):
        for parent in (self.root, self.home, self.home / 'ok', self.home / 'ok/text'):
            for mode in (stat.S_IFREG, stat.S_IFLNK, None):
                with self.subTest(parent=parent, mode=mode):
                    marker = parent / 'SEALED.md'
                    self.modes = {marker: mode}
                    self.seen.clear()
                    self.assertFalse(intake_paths.allowed(self.home / 'ok/text/item.txt'))
                    self.assertEqual(marker, self.seen[-1])

    def test_links(self):
        target = self.home / 'ok/item.txt'
        for link in (target.parent, target):
            self.modes = {link: stat.S_IFLNK}
            self.assertFalse(intake_paths.allowed(target))
            self.assertEqual(link, self.seen[-1])

    def test_controls(self):
        self.assertTrue(intake_paths.member(self.home, 'ok'))
        self.assertTrue(intake_paths.allowed(self.home / 'ok/text/item.txt'))
        self.assertFalse(intake_paths.allowed(self.home / 'ok/../other/item.txt'))
        self.assertFalse(intake_paths.allowed(self.home / 'ok/.temp/item.txt'))
        self.assertFalse(intake_paths.allowed(self.home / 'ok/SEALED.md'))
