# -*- coding: utf-8 -*-
"""Smoke test: the translations this module ships must actually translate something.

Generated because this module shipped no tests. An .po file whose msgstr entries are all
empty installs without error and leaves every label in English, which looks like the module
being broken rather than the translation being incomplete.
"""
import os
import re

from odoo.tests.common import TransactionCase
from odoo.tests import tagged

MODULE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIR = re.compile(r'msgid ((?:"(?:[^"\\]|\\.)*"\s*)+)msgstr ((?:"(?:[^"\\]|\\.)*"\s*)+)')


@tagged("post_install", "-at_install")
class TestTranslationFiles(TransactionCase):

    def test_po_files_translate_something(self):
        po_dir = os.path.join(MODULE_DIR, 'i18n')
        files = sorted(f for f in os.listdir(po_dir) if f.endswith('.po'))
        self.assertTrue(files, "module ships no .po files")
        for name in files:
            with open(os.path.join(po_dir, name), encoding='utf-8') as handle:
                text = handle.read()
            translated = 0
            for msgid, msgstr in PAIR.findall(text):
                if msgid.strip() in ('""', '') or msgstr.strip() in ('""', ''):
                    continue
                translated += 1
            self.assertTrue(translated, "%s translates nothing" % name)
