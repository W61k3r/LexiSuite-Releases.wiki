#!/usr/bin/env python3
"""UX1-25 regression tests against the real public wiki and packet wiki checker.

Run: python3 -m unittest discover -s source/docs/wiki/public/Getting-Started -p 'ux125_*.py'
The wiki pages, not a simulated renderer, are the production entry points.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PACKET = Path(__file__).resolve().parents[5]
ROOT = PACKET / 'source'
PUBLIC = ROOT / 'docs/wiki/public'
CHECKER = PACKET / 'tools/check_wiki.py'
INDEX = PACKET / 'context/PAGE-INDEX.md'
CORE = (
    'Home', 'Getting-Started', 'Install-From-USB', 'Secure-Boot',
    'First-Boot', 'Kernels', 'Hardware', 'Benchmarks', 'Security',
    'Troubleshooting', 'FAQ', 'Licence', 'Release-Notes',
    '_Sidebar', '_Footer',
)


def run_checker(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / 'tools/check_wiki.py')],
        cwd=root, text=True, capture_output=True, check=False,
    )


class UX125WikiTests(unittest.TestCase):
    """Verify actual GitHub wiki source artifacts and real link/security checking."""

    def temp_packet(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        ctx = tempfile.TemporaryDirectory(prefix='ux125-wiki-')
        dest = Path(ctx.name)
        (dest / 'context').mkdir()
        (dest / 'tools').mkdir()
        (dest / 'source/docs/wiki').mkdir(parents=True)
        shutil.copyfile(INDEX, dest / 'context/PAGE-INDEX.md')
        shutil.copyfile(CHECKER, dest / 'tools/check_wiki.py')
        shutil.copytree(PUBLIC, dest / 'source/docs/wiki/public')
        private = ROOT / 'docs/wiki/private'
        if private.is_dir():
            shutil.copytree(private, dest / 'source/docs/wiki/private')
        return ctx, dest

    def test_ux125_complete_production_pages_and_sidebar_registry(self) -> None:
        for page in CORE:
            path = PUBLIC / f'{page}.md'
            self.assertTrue(path.is_file(), f'missing published page {page}')
            self.assertGreater(path.stat().st_size, 250, page)
        index_text = INDEX.read_text(encoding='utf-8')
        public_section = index_text.split('## public', 1)[1].split('## private', 1)[0]
        expected = {row[2:].strip() for row in public_section.splitlines() if row.startswith('- ')}
        sidebar = (PUBLIC / '_Sidebar.md').read_text(encoding='utf-8')
        self.assertEqual(expected, set(re.findall(r'\]\(([^)]+)\)', sidebar)))
        self.assertEqual(len(expected), len(re.findall(r'\]\(([^)]+)\)', sidebar)))

    def test_ux125_real_checker_accepts_wiki(self) -> None:
        result = run_checker(PACKET)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('wiki check passed', result.stdout)

    def test_ux125_real_checker_rejects_invalid_links_and_source_path_leak(self) -> None:
        temp, root = self.temp_packet()
        with temp:
            home = root / 'source/docs/wiki/public/Home.md'
            home.write_text(home.read_text(encoding='utf-8') +
                            '\n[bad](Nonexistent-UX125-Page)\nlexipanel-rs/crates/private\n',
                            encoding='utf-8')
            result = run_checker(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('link to unknown page', result.stdout)
            self.assertIn('source paths do not belong in public pages', result.stdout)

    def test_ux125_real_checker_rejects_private_addresses_and_placeholders(self) -> None:
        temp, root = self.temp_packet()
        with temp:
            home = root / 'source/docs/wiki/public/Home.md'
            home.write_text(home.read_text(encoding='utf-8') +
                            '\nTODO: write to operator@example.com at 192.0.2.123\n',
                            encoding='utf-8')
            result = run_checker(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('forbidden or placeholder text', result.stdout)

    def test_ux125_setup_code_permission_boundary_matches_production_ui(self) -> None:
        # A negative-permission regression: do not claim a universal gate that
        # the actual enrollment UI only enables through an owner-controlled flag.
        first_boot = (ROOT / 'lexipanel-rs/crates/lexi/src/ui/first_boot.rs').read_text(encoding='utf-8')
        self.assertIn('pub fn page(error: Option<&str>, code_required: bool)', first_boot)
        self.assertIn('if code_required {', first_boot)
        self.assertIn('input("code", "Temporary setup password or console code"', first_boot)
        self.assertIn('fn default_form_has_no_setup_code_field()', first_boot)
        doc = (PUBLIC / 'First-Boot.md').read_text(encoding='utf-8')
        self.assertIn('**by default no code field appears**', doc)
        self.assertIn('trusted', doc.lower())
        self.assertIn('Complete first-boot setup', doc)
        self.assertIn('12+ characters', doc)
        for name in ('Security', 'FAQ', 'Troubleshooting'):
            text = (PUBLIC / f'{name}.md').read_text(encoding='utf-8').lower()
            self.assertIn('default', text, name)
            self.assertIn('code', text, name)

    def test_ux125_admin_and_licence_permission_denials_are_not_misrepresented(self) -> None:
        src_licence = (ROOT / 'lexipanel-rs/LICENSE').read_text(encoding='utf-8')
        self.assertIn('written agreement signed by the copyright holder', src_licence)
        self.assertIn('in production', src_licence)
        page = (PUBLIC / 'Licence.md').read_text(encoding='utf-8')
        self.assertIn('US$100', page)
        self.assertIn('honor system', page)
        self.assertIn('written agreement', page)
        self.assertIn('not a grant', page)
        security = (PUBLIC / 'Security.md').read_text(encoding='utf-8')
        self.assertIn('A non-administrator must not be given', security)
        self.assertIn('refused', security)
        self.assertIn('scoped token', security)

    def test_ux125_required_technical_context_is_present_with_caveats(self) -> None:
        checks = {
            'Getting-Started': ('051033e', '7.4-rc1', 'sha256sum', '8 GB'),
            'Install-From-USB': ('balenaEtcher', 'Raspberry Pi Imager', 'pipefail', 'dd'),
            'Secure-Boot': ('OWNER.DER', 'Append', 'db', '30-day', 'virtual machine'),
            'Hardware': ('IOMMU', 'RTL8125B', 'RX 7900 XTX', 'physical'),
            'Benchmarks': ('a806753a', 'b12180', '291 W', 'three runs', 'one request'),
            'Release-Notes': ('2.8.0-rc.2', '2.8.0-rc.1', '2.7.0', '2.6.0', '2.5.0',
                              '2.4.0', '2.3.0', '2.2.1', '2.2.0 and earlier'),
        }
        for name, terms in checks.items():
            contents = (PUBLIC / f'{name}.md').read_text(encoding='utf-8')
            for term in terms:
                self.assertIn(term, contents, f'{name} must include {term}')


if __name__ == '__main__':
    unittest.main()
