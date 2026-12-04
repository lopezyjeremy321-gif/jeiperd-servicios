"""Contraste de tokens, sin hex fuera de la capa 1, y contenido honesto del sitio generado."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "web" / "site.css").read_text(encoding="utf-8")
END = CSS.index("Capa 2")
PRIMS = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", CSS[:END]))


def block(rx):
    return dict(re.findall(r"--([\w-]+):\s*var\(--([\w-]+)\)", re.search(rx + r"\s*\{([^}]*)\}", CSS).group(1)))


LIGHT, DARK, PREF = block(r"Capa 2[^\n]*\n:root"), block(r':root\[data-theme="dark"\]'), block(r':root:not\(\[data-theme="light"\]\)')


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


TEXT = [("fg", "bg"), ("fg", "surface"), ("fg", "surface-2"), ("fg-muted", "bg"), ("fg-muted", "surface"), ("accent", "bg"), ("accent", "surface"),
        ("fg", "accent-bg"), ("fg", "warm-bg"), ("warm", "warm-bg"), ("ok", "ok-bg"), ("action-fg", "action-bg")]
UI = [("border-strong", "surface"), ("focus", "bg"), ("ok", "bg"), ("warm", "bg")]


class Tokens(unittest.TestCase):
    def test_contraste(self):
        for name, th in (("claro", LIGHT), ("oscuro", DARK)):
            for a, b in TEXT:
                self.assertGreaterEqual(ratio(PRIMS[th[a]], PRIMS[th[b]]), 4.5, f"{name}: {a}/{b}")
            for a, b in UI:
                self.assertGreaterEqual(ratio(PRIMS[th[a]], PRIMS[th[b]]), 3.0, f"{name}: {a}/{b}")

    def test_oscuro_preferido(self):
        self.assertEqual(DARK, PREF)

    def test_sin_hex(self):
        self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b", CSS[END:]), [])


class Content(unittest.TestCase):
    PAGES = sorted((ROOT / "site").rglob("index.html"))

    def test_hay_20_paginas(self):
        # 6 servicios x 2 idiomas + 2 portadas + 2 directorios (todos los servicios)
        self.assertEqual(len(self.PAGES), 20)  # 18 del hub (7 servicios x 2 + inicio x 2 + directorio x 2) + /terminos/ + /privacidad/ (las crea scripts/seo.py)

    def test_sin_promesas_prohibidas(self):
        banned = re.compile(r"\b(guaranteed|garantizad[oa]s?|certified|certificad[oa]|100 ?% (secure|seguro|compliant)|#1 en google|ADA compliant guaranteed)\b", re.I)
        for p in self.PAGES:
            text = re.sub(r"<[^>]+>", " ", p.read_text(encoding="utf-8"))
            # "certificar" aparece solo para decir que NADIE puede certificar: se permite esa frase
            text = text.replace("Nadie puede certificarlo", "").replace("No one can honestly certify", "")
            self.assertIsNone(banned.search(text), f"{p}: {banned.search(text)}")

    def test_jsonld_valido_y_un_h1(self):
        for p in self.PAGES:
            html = p.read_text(encoding="utf-8")
            self.assertEqual(html.count("<h1"), 1, p)
            for block_ in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
                data = json.loads(block_)
                self.assertIn("@type", data)


if __name__ == "__main__":
    unittest.main()
