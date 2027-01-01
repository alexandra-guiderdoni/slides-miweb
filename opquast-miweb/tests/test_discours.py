import copy
import hashlib
import html
import json
import unittest
from pathlib import Path

from test_site_contracts import load_build_module


class DiscoursTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = load_build_module()
        cls.slides = cls.build.load_slides()

    def test_all_slides_expose_distinct_transcription_and_discours(self):
        index = self.build.render_v1_index(self.slides)
        alternatives = self.build.render_alternatives(self.slides)
        markdown = self.build.render_markdown(self.slides)
        self.assertEqual(44, len(self.slides))
        self.assertEqual(44, markdown.count("### Discours oral"))
        for slide in self.slides:
            sid = self.build.slide_id(slide)
            self.assertIn(f'aria-controls="discours-{sid}"', index)
            self.assertIn(f'id="alternative-{sid}"', index)
            self.assertIn(slide["notes_orateur"].strip(), markdown)
            first_line = html.escape(
                slide["notes_orateur"].strip().splitlines()[0], quote=True
            )
            first_line = first_line.removeprefix("- ")
            self.assertIn(first_line, alternatives)

    def test_price_matches_in_visual_notes_and_exports(self):
        slide = self.slides[-1]
        self.assertIn("Prix public : 485 euros HT", slide["textes_visibles"])
        self.assertIn("485 euros hors taxes", slide["notes_orateur"])
        self.assertNotIn("450 euros hors taxes", slide["notes_orateur"])
        for output in (
            self.build.render_v1_index(self.slides),
            self.build.render_alternatives(self.slides),
            self.build.render_markdown(self.slides),
        ):
            self.assertIn("485 € HT", output)
            self.assertNotIn("450 euros", output)
            self.assertIn("https://www.opquast.com/certification/", output)

    def test_quote_and_code_markers_are_rendered_without_injecting_html(self):
        notes = "> Va Pas Te Croire Supérieur\n\nUn élément `label` et du code `<script>alert(1)</script>`."
        slide = {"notes_orateur": notes}
        output = self.build.render_discours(slide)
        self.assertIn(
            "<blockquote><p>Va Pas Te Croire Supérieur</p></blockquote>", output
        )
        self.assertIn("<code>label</code>", output)
        self.assertIn("<code>&lt;script&gt;alert(1)&lt;/script&gt;</code>", output)
        self.assertNotIn("<script>", output)
        self.assertEqual(notes, slide["notes_orateur"])

    def test_markdown_links_bold_and_bare_urls_render_safely(self):
        slide = {
            "notes_orateur": (
                "Vérifier l’**authentification** et lire "
                "[la documentation](https://example.org/auth).\n\n"
                "Source complémentaire : https://example.org/guide."
            )
        }
        output = self.build.render_discours(slide)

        self.assertIn("<strong>authentification</strong>", output)
        self.assertIn(
            '<a href="https://example.org/auth">la documentation</a>',
            output,
        )
        self.assertIn(
            '<a href="https://example.org/guide">https://example.org/guide</a>.',
            output,
        )

    def test_published_assets_and_notes_match_provenance(self):
        root = Path(__file__).resolve().parents[1]
        provenance = json.loads((root / "source/provenance.json").read_text())
        self.assertEqual(44, len(provenance["slides"]))
        for slide, source in zip(self.slides, provenance["slides"]):
            with self.subTest(slide=slide["numero"]):
                self.assertEqual(slide["numero"], source["slide"])
                image = (root / slide["image"]).read_bytes()
                self.assertEqual(
                    hashlib.sha256(image).hexdigest(), source["published_sha256"]
                )
                notes = slide["notes_orateur"]
                if slide["numero"] == 15:
                    notes, formulas = notes.split(
                        "\n\nAutres formules mnémotechniques :\n\n", 1
                    )
                    self.assertEqual(10, len(formulas.splitlines()))
                self.assertEqual(
                    hashlib.sha256(notes.encode()).hexdigest(),
                    source.get(
                        "published_notes_sha256", source["original_notes_sha256"]
                    ),
                )

    def test_editorial_precisions_remain_visible_with_accordions_closed(self):
        for number in (39, 40, 41, 42, 44):
            slide = self.slides[number - 1]
            rendered = self.build.render_slide(slide, len(self.slides))
            self.assertEqual(1, rendered.count('class="fr-callout"'))
            self.assertLess(
                rendered.index('class="fr-callout"'),
                rendered.index('class="fr-accordions-group"'),
            )
        slide = self.slides[41]
        for output in (
            self.build.render_slide(slide, 44),
            self.build.render_markdown(self.slides),
        ):
            self.assertIn("https://www.opquast.com/a-propos/faq/", output)
            self.assertIn(
                "https://www.opquast.com/metiers/ecoles-et-centres-de-formation/",
                output,
            )
        invalid = copy.deepcopy(slide)
        invalid["precision"]["source_complementaire"]["url"] = "javascript:alert(1)"
        with self.assertRaises(ValueError):
            self.build.validate_slide_contract(invalid, 42)

    def test_declared_image_size_matches_each_file(self):
        root = Path(__file__).resolve().parents[1]
        for slide in self.slides:
            with self.subTest(slide=slide["numero"]):
                header = (root / slide["image"]).read_bytes()[16:24]
                width = int.from_bytes(header[:4], "big")
                height = int.from_bytes(header[4:], "big")
                self.assertIn(
                    f'width="{width}" height="{height}"',
                    self.build.render_slide(slide, len(self.slides)),
                )

    def test_notes_are_required_and_escaped(self):
        slide = copy.deepcopy(self.slides[0])
        slide["notes_orateur"] = ""
        with self.assertRaises(ValueError):
            self.build.validate_slide_contract(slide, 1)
        slide["notes_orateur"] = (
            '<script>alert("x")</script>\nDeuxième ligne\n\n- Une étape'
        )
        rendered = self.build.render_discours(slide)
        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("<br>Deuxième ligne", rendered)
        self.assertIn("<ul><li>Une étape</li></ul>", rendered)

    def test_precision_rejects_active_urls(self):
        slide = copy.deepcopy(self.slides[-1])
        slide["precision"]["url"] = "javascript:alert(1)"
        with self.assertRaises(ValueError):
            self.build.validate_slide_contract(slide, 44)
