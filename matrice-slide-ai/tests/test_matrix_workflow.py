import hashlib
import json
import os
import re
import runpy
import shutil
import sys
import unittest
import zipfile
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory


class MatrixWorkflowTest(unittest.TestCase):
    def test_parts_are_generated_and_missing_part_blocks_publication(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as directory:
            target = self.create_temp_variant(repo, directory)
            slides = json.loads((target / "slides.json").read_text())
            metadata = json.loads((target / "variant.json").read_text())
            midpoint = len(slides) // 2
            metadata["download_parts"] = [
                {"filename": "jeu-test-slides.zip", "label": "Alternatives textuelles", "first": 1, "last": midpoint},
                {"filename": "jeu-test-partie-2.zip", "label": "Alternatives textuelles", "first": midpoint + 1, "last": len(slides)},
            ]
            (target / "variant.json").write_text(json.dumps(metadata))
            result = self.run_variant_build(target)
            self.assertEqual(result.returncode, 0, result.stderr)
            for part in metadata["download_parts"]:
                with zipfile.ZipFile(target / "assets/downloads" / part["filename"]) as archive:
                    self.assertEqual(len(archive.namelist()), part["last"] - part["first"] + 2)
            publisher = target.parent / "matrice-slide-ai/publish_variant.py"
            command = [sys.executable, str(publisher), "--slug", target.name]
            result = run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            root_before = self.read_sensitive_root_files(target.parent)
            self.assertIn('href="jeu-test/alternatives.html"', root_before["index.html"])
            self.assertIn("jeu-test-partie-2.zip", root_before["index.html"])
            (target / "assets/downloads/jeu-test-partie-2.zip").unlink()
            result = run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("jeu-test-partie-2.zip", result.stderr)
            self.assertEqual(root_before, self.read_sensitive_root_files(target.parent))

    def test_root_footer_lists_each_download_part_and_preserves_legacy_link(self):
        build = runpy.run_path(str(Path(__file__).resolve().parents[1] / "build.py"))
        footer = build["footer"]
        with TemporaryDirectory() as tmp_dir:
            footer.__globals__["REPO_ROOT"] = Path(tmp_dir)
            target = Path(tmp_dir) / "jeu-test"
            target.mkdir()
            legacy = footer(False, "jeu-test")
            self.assertIn('href="jeu-test/assets/downloads/jeu-test-slides.zip"', legacy)
            (target / "variant.json").write_text(json.dumps({"download_parts": [
                {"filename": "jeu-test-slides.zip", "label": "Slides 1 à 66", "first": 1, "last": 66},
                {"filename": "jeu-test-slides-partie-2.zip", "label": "Slides 67 à 132", "first": 67, "last": 132},
            ]}))
            rendered = footer(False, "jeu-test")
            self.assertIn('href="jeu-test/assets/downloads/jeu-test-slides.zip">Slides 1 à 66', rendered)
            self.assertIn('href="jeu-test/assets/downloads/jeu-test-slides-partie-2.zip">Slides 67 à 132', rendered)
            self.assertNotIn('>Télécharger les slides</a>', rendered)

    def file_sha256(self, path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def read_sensitive_root_files(self, repo):
        sensitive_paths = [
            repo / "index.html",
            repo / "published-versions.json",
        ]
        return {
            path.name: path.read_text(encoding="utf-8")
            for path in sensitive_paths
            if path.exists()
        }

    def create_temp_variant(self, repo, tmp_dir):
        temp_repo = Path(tmp_dir) / "repo"
        temp_repo.mkdir()
        shutil.copytree(
            repo / "matrice-slide-ai",
            temp_repo / "matrice-slide-ai",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        result = run(
            [
                sys.executable,
                str(temp_repo / "matrice-slide-ai" / "create_variant.py"),
                "--slug",
                "jeu-test",
                "--title",
                "Jeu test",
                "--storyboard",
                str(
                    repo
                    / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                    / "source"
                    / "storyboard.md"
                ),
                "--slides-dir",
                str(
                    repo
                    / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                    / "assets"
                    / "slides"
                ),
            ],
            cwd=temp_repo,
            stdout=PIPE,
            stderr=PIPE,
            text=True,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        return temp_repo / "jeu-test"

    def write_first_slide_override(self, target, override):
        slides_path = target / "slides.json"
        slides = json.loads(slides_path.read_text(encoding="utf-8"))
        slides[0].update(override)
        slides_path.write_text(
            json.dumps(slides, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def run_variant_build(self, target):
        return run(
            [sys.executable, str(target / "build.py")],
            cwd=target,
            stdout=PIPE,
            stderr=PIPE,
            text=True,
        )

    def rewrite_json(self, path, change):
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def test_message_alone_changes_the_three_exports(self):
        repo = Path(__file__).resolve().parents[2]
        names = ("index.html", "alternatives.html", "alternatives.md")
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            result = self.run_variant_build(target)
            self.assertEqual(0, result.returncode, result.stderr)
            before = {name: (target / name).read_text(encoding="utf-8") for name in names}
            self.write_first_slide_override(target, {"message": "Message témoin unique."})
            result = self.run_variant_build(target)
            self.assertEqual(0, result.returncode, result.stderr)
            for name in names:
                with self.subTest(page=name):
                    after = (target / name).read_text(encoding="utf-8")
                    self.assertEqual(0, before[name].count("Message témoin unique."))
                    self.assertEqual(1, after.count("Message témoin unique."))

    def test_build_rejects_an_image_with_wrong_real_dimensions(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            image = target / "assets" / "slides" / "slide-04.png"
            content = bytearray(image.read_bytes())
            content[16:20] = (1671).to_bytes(4, "big")
            image.write_bytes(content)
            result = self.run_variant_build(target)
            self.assertNotEqual(0, result.returncode)
            for expected in ("slide 4", "1671 x 941", "1672 x 941"):
                self.assertIn(expected, result.stderr)
            self.assertFalse((target / "index.html").exists())

    def test_variant_can_declare_other_dimensions(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            for image in (target / "assets" / "slides").glob("slide-*.png"):
                content = bytearray(image.read_bytes())
                content[16:24] = (1920).to_bytes(4, "big") + (1080).to_bytes(4, "big")
                image.write_bytes(content)
            self.rewrite_json(
                target / "variant.json",
                lambda data: data.update(slide_dimensions={"width": 1920, "height": 1080}),
            )
            result = self.run_variant_build(target)
            self.assertEqual(0, result.returncode, result.stderr)
            page = (target / "index.html").read_text(encoding="utf-8")
            self.assertIn('width="1920" height="1080"', page)
            self.assertNotIn('width="1672"', page)
            tests = run(
                [sys.executable, "-m", "unittest", "discover", "-s", str(target / "tests")],
                cwd=target, capture_output=True, text=True, check=False,
            )
            self.assertEqual(0, tests.returncode, tests.stderr)

    def test_local_artifacts_stay_out_of_the_readme(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            source = target / "source"
            for name in (
                ".DS_Store", "essai.pyc", "Thumbs.db", "__pycache__/a.cpython-312.pyc",
                ".cache/b.txt", "prompts/slide-01.md", "prompts/.DS_Store",
            ):
                (source / name).parent.mkdir(exist_ok=True)
                (source / name).write_bytes(b"x")
            result = self.run_variant_build(target)
            self.assertEqual(0, result.returncode, result.stderr)
            readme = (target / "README.md").read_text(encoding="utf-8")
            for name in (".DS_Store", ".pyc", "Thumbs.db", "__pycache__", ".cache"):
                with self.subTest(name=name):
                    self.assertNotIn(name, readme)
            self.assertIn("`source/storyboard.md`", readme)
            self.assertRegex(readme, r"`source/prompts/` : .*\(1 fichiers?\)")
            tests = run(
                [sys.executable, "-m", "unittest", "discover", "-s", str(target / "tests")],
                cwd=target, capture_output=True, text=True, check=False,
            )
            self.assertEqual(0, tests.returncode, tests.stderr)

    def test_provenance_matches_the_copied_generator_and_signals_drift(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            metadata = json.loads((target / "variant.json").read_text(encoding="utf-8"))
            self.assertEqual({"width": 1672, "height": 941}, metadata["slide_dimensions"])
            provenance = metadata["generator_provenance"]
            self.assertEqual("matrice-slide-ai", provenance["source"])
            self.assertIs(int, type(provenance["schema_version"]))
            self.assertEqual(self.file_sha256(target / "build.py"), provenance["build_sha256"])
            self.assertNotIn("empreinte", self.run_variant_build(target).stderr)
            with (target / "build.py").open("a", encoding="utf-8") as stream:
                stream.write("# correctif local\n")
            result = self.run_variant_build(target)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertIn("empreinte", result.stderr)

    def test_homepage_places_new_opquast_games_before_igpde(self):
        repo = Path(__file__).resolve().parents[2]
        build = runpy.run_path(str(repo / "matrice-slide-ai" / "build.py"))
        catalog = [
            {"slug": "ancien-jeu", "label": "Ancien jeu"},
            {
                "slug": "introduction-et-idees-recues",
                "label": "Partie 0 - Introduction et idées reçues",
            },
            {
                "slug": "partie-1-accessibilite-numerique-et-cadre-legal",
                "label": "Partie I - Accessibilité numérique et cadre légal",
            },
            {
                "slug": "partie-2-documents-bureautiques-accessibles",
                "label": "Partie II - Documents bureautiques accessibles - TP",
            },
            {
                "slug": "web-accessible-points-de-controle-rapides",
                "label": "Partie III - Web accessible - TP",
            },
            {
                "slug": "publier-de-facon-accessible-sur-les-reseaux-sociaux-v5",
                "label": "Partie IV - Réseaux sociaux accessibles",
            },
            {
                "slug": "liens-et-pdf-opquast-v5",
                "label": "Liens et PDF selon Opquast V5",
            },
            {
                "slug": "accessibilite-web-octobre",
                "label": "Octobre, Web et accessibilité",
            },
        ]
        initial_order = [entry["slug"] for entry in catalog]

        html = build["render_root"](catalog)

        expected_order = [
            "ancien-jeu",
            "liens-et-pdf-opquast-v5",
            "accessibilite-web-octobre",
            "introduction-et-idees-recues",
            "partie-1-accessibilite-numerique-et-cadre-legal",
            "partie-2-documents-bureautiques-accessibles",
            "web-accessible-points-de-controle-rapides",
            "publier-de-facon-accessible-sur-les-reseaux-sociaux-v5",
        ]
        positions = [html.find(f'href="{slug}/"') for slug in expected_order]
        self.assertTrue(all(position >= 0 for position in positions))
        self.assertEqual(sorted(positions), positions)
        self.assertIn('href="accessibilite-web-octobre/?projection=1#slide-01"', html)
        self.assertEqual(initial_order, [entry["slug"] for entry in catalog])

    def test_variant_build_generates_deterministic_zip(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)

            zip_path = target / "assets" / "downloads" / "jeu-test-slides.zip"
            first_slide = target / "assets" / "slides" / "slide-01.png"
            os.utime(first_slide, (946684800, 946684800))
            first_build = self.run_variant_build(target)
            self.assertEqual(0, first_build.returncode, first_build.stderr)
            first_sha = self.file_sha256(zip_path)

            os.utime(first_slide, (946771200, 946771200))
            second_build = self.run_variant_build(target)
            self.assertEqual(0, second_build.returncode, second_build.stderr)
            second_sha = self.file_sha256(zip_path)

            self.assertEqual(first_sha, second_sha)

    def run_build_with_first_slide_override(self, override):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            self.write_first_slide_override(target, override)
            return self.run_variant_build(target)

    def test_validate_variant_uses_locked_local_npm_validators(self):
        repo = Path(__file__).resolve().parents[2]
        script = (repo / "scripts" / "validate_variant.sh").read_text(encoding="utf-8")

        self.assertIsNone(
            re.search(r"npx\s+--yes\s+(html-validate|vnu-jar)", script),
            msg=(
                "validate_variant.sh ne doit pas télécharger les validateurs "
                "HTML avec npx --yes."
            ),
        )
        self.assertIn("node_modules/.bin/html-validate", script)
        self.assertIn("node_modules/.bin/vnu", script)
        self.assertIn("npm ci", script)

    def test_variant_build_rejects_slide_images_outside_assets_slides(self):
        repo = Path(__file__).resolve().parents[2]
        invalid_cases = [
            ("../secret.png", "secret.png"),
            ("source/image-interne.png", "jeu-test/source/image-interne.png"),
        ]

        for image_value, file_to_create in invalid_cases:
            with self.subTest(image=image_value), TemporaryDirectory() as tmp_dir:
                target = self.create_temp_variant(repo, tmp_dir)
                temp_repo = target.parent
                (temp_repo / file_to_create).parent.mkdir(parents=True, exist_ok=True)
                (temp_repo / file_to_create).write_bytes(b"not a public slide")
                slides_path = target / "slides.json"
                slides = json.loads(slides_path.read_text(encoding="utf-8"))
                slides[0]["image"] = image_value
                slides_path.write_text(
                    json.dumps(slides, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )

                result = run(
                    [sys.executable, str(target / "build.py")],
                    cwd=target,
                    stdout=PIPE,
                    stderr=PIPE,
                    text=True,
                )

                self.assertNotEqual(0, result.returncode)
                self.assertIn("assets/slides", result.stderr)

    def test_variant_build_accepts_valid_slide_images_and_keeps_public_src(self):
        repo = Path(__file__).resolve().parents[2]

        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            slides_path = target / "slides.json"
            slides = json.loads(slides_path.read_text(encoding="utf-8"))
            slides[0]["image"] = "assets/slides/slide-01.png"
            slides_path.write_text(
                json.dumps(slides, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            result = run(
                [sys.executable, str(target / "build.py")],
                cwd=target,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )

            self.assertEqual(0, result.returncode, result.stderr)
            index_html = (target / "index.html").read_text(encoding="utf-8")
            self.assertIn('src="assets/slides/slide-01.png"', index_html)
            with zipfile.ZipFile(
                target / "assets" / "downloads" / "jeu-test-slides.zip"
            ) as archive:
                self.assertIn("slide-01.png", archive.namelist())

    def test_variant_build_rejects_invalid_slides_root_type(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            (target / "slides.json").write_text(
                json.dumps({"numero": 1}, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            result = self.run_variant_build(target)

            self.assertNotEqual(0, result.returncode)
            self.assertIn("slides.json", result.stderr)
            self.assertIn("liste", result.stderr)

    def test_variant_build_rejects_invalid_slide_field_types(self):
        invalid_cases = [
            (None, "objet"),
            ({"numero": "1"}, "numero"),
            ({"numero": True}, "numero"),
            ({"numero": 2}, "numero"),
            ({"titre": ["Titre"]}, "titre"),
            ({"titre": " "}, "titre"),
            ({"image": 42}, "image"),
            ({"image": " "}, "image"),
            ({"alt": None}, "alt"),
            ({"alt": " "}, "alt"),
            ({"description": 42}, "description"),
            ({"description": " "}, "description"),
            ({"textes_visibles": "texte au lieu de liste"}, "textes_visibles"),
            ({"textes_visibles": []}, "textes_visibles"),
            ({"textes_visibles": [""]}, "textes_visibles"),
            ({"message": {}}, "message"),
            ({"message": " "}, "message"),
            ({"donnees_a_transcrire": None}, "donnees_a_transcrire"),
            ({"donnees_a_transcrire": []}, "donnees_a_transcrire"),
            ({"donnees_a_transcrire": [" "]}, "donnees_a_transcrire"),
            ({"donnees_a_transcrire": ["donnée absente"]}, "donnees_a_transcrire"),
        ]

        for override, field_name in invalid_cases:
            value = override if not isinstance(override, dict) else override[field_name]
            with self.subTest(field=field_name, value=value):
                if isinstance(override, dict):
                    result = self.run_build_with_first_slide_override(override)
                else:
                    repo = Path(__file__).resolve().parents[2]
                    with TemporaryDirectory() as tmp_dir:
                        target = self.create_temp_variant(repo, tmp_dir)
                        slides_path = target / "slides.json"
                        slides = json.loads(slides_path.read_text(encoding="utf-8"))
                        slides[0] = override
                        slides_path.write_text(
                            json.dumps(slides, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8",
                        )
                        result = self.run_variant_build(target)
                self.assertNotEqual(0, result.returncode)
                self.assertIn("slides.json", result.stderr)
                self.assertIn(field_name, result.stderr)

    def test_variant_build_accepts_valid_slide_field_types(self):
        repo = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as tmp_dir:
            target = self.create_temp_variant(repo, tmp_dir)
            self.write_first_slide_override(
                target,
                {
                    "numero": 1,
                    "titre": "Titre valide",
                    "image": "assets/slides/slide-01.png",
                    "alt": "Alternative valide.",
                    "description": "Description valide.",
                    "textes_visibles": ["Texte visible valide"],
                    "message": "Message valide.",
                    "donnees_a_transcrire": ["BCI, BDA, DAJ, DGCCRF, DGE et BGS"],
                },
            )

            result = self.run_variant_build(target)

            self.assertEqual(0, result.returncode, result.stderr)
            index_html = (target / "index.html").read_text(encoding="utf-8")
            self.assertIn('src="assets/slides/slide-01.png"', index_html)

    def assert_generated_files_are_autonomous(self, target):
        forbidden_references = [
            "matrice-slide-ai",
            "../matrice-slide-ai",
            "matrice_slide_ai",
        ]
        checked_suffixes = {".html", ".json", ".md", ".py"}
        generated_files = [
            path
            for path in target.rglob("*")
            if path.is_file() and path.suffix in checked_suffixes
        ]

        self.assertTrue(
            generated_files,
            msg="Aucun fichier texte généré n'a été trouvé dans la variante.",
        )
        for path in generated_files:
            content = path.read_text(encoding="utf-8")
            if path == target / "variant.json":
                # Seule la provenance déclarative peut nommer la matrice.
                metadata = json.loads(content)
                self.assertEqual(
                    "matrice-slide-ai", metadata["generator_provenance"].pop("source")
                )
                content = json.dumps(metadata, ensure_ascii=False)
            for forbidden_reference in forbidden_references:
                with self.subTest(path=path, reference=forbidden_reference):
                    self.assertNotIn(forbidden_reference, content)

    def test_create_variant_copies_sources_without_publishing(self):
        repo = Path(__file__).resolve().parents[2]

        with TemporaryDirectory() as tmp_dir:
            target = Path(tmp_dir) / "jeu-test"
            source_slides_dir = (
                repo
                / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                / "assets"
                / "slides"
            )
            root_files_before = self.read_sensitive_root_files(repo)
            result = run(
                [
                    sys.executable,
                    str(repo / "matrice-slide-ai" / "create_variant.py"),
                    "--slug",
                    "jeu-test",
                    "--title",
                    "Jeu test",
                    "--storyboard",
                    str(
                        repo
                        / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                        / "source"
                        / "storyboard.md"
                    ),
                    "--slides-dir",
                    str(source_slides_dir),
                ],
                cwd=tmp_dir,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )

            self.assertEqual(
                0,
                result.returncode,
                msg=(
                    "create_variant.py a échoué.\n"
                    f"stdout:\n{result.stdout}\n"
                    f"stderr:\n{result.stderr}"
                ),
            )
            self.assertEqual(
                root_files_before,
                self.read_sensitive_root_files(repo),
                msg="La création autonome ne doit pas modifier les fichiers racine.",
            )

            self.assertTrue((target / "build.py").is_file())
            self.assertTrue((target / "slides.json").is_file())
            self.assertIn(
                "Jeu test",
                (target / "variant.json").read_text(encoding="utf-8"),
            )
            self.assertTrue((target / "source" / "storyboard.md").is_file())
            source_slide_names = sorted(
                path.name for path in source_slides_dir.glob("slide-*.png")
            )
            target_slide_names = sorted(
                path.name for path in (target / "assets" / "slides").glob("slide-*.png")
            )
            self.assertTrue(
                source_slide_names,
                msg="Aucune image slide-*.png trouvée dans le dossier source.",
            )
            self.assertEqual(
                source_slide_names,
                target_slide_names,
                msg="La variante doit copier toutes les images slide-*.png.",
            )
            for slide_name in source_slide_names:
                with self.subTest(slide=slide_name):
                    self.assertEqual(
                        (source_slides_dir / slide_name).read_bytes(),
                        (target / "assets" / "slides" / slide_name).read_bytes(),
                        msg=f"L'image {slide_name} doit être copiée à l'identique.",
                    )
            self.assert_generated_files_are_autonomous(target)

            build_result = run(
                [sys.executable, str(target / "build.py")],
                cwd=target,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(
                0,
                build_result.returncode,
                msg=(
                    "Le build du jeu généré a échoué.\n"
                    f"stdout:\n{build_result.stdout}\n"
                    f"stderr:\n{build_result.stderr}"
                ),
            )
            self.assertFalse(
                (target.parent / "index.html").exists(),
                msg="Le build ordinaire du jeu ne doit pas écrire l’accueil parent.",
            )
            self.assertIn(
                "Jeu test",
                (target / "index.html").read_text(encoding="utf-8"),
            )
            self.assertEqual(
                root_files_before,
                self.read_sensitive_root_files(repo),
                msg="Le build du jeu temporaire ne doit pas modifier les fichiers racine.",
            )

            tests_result = run(
                [
                    sys.executable,
                    "-m",
                    "unittest",
                    "discover",
                    "-s",
                    str(target / "tests"),
                ],
                cwd=target,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(
                0,
                tests_result.returncode,
                msg=(
                    "Les tests du jeu généré ont échoué.\n"
                    f"stdout:\n{tests_result.stdout}\n"
                    f"stderr:\n{tests_result.stderr}"
                ),
            )

    def test_create_variant_accepts_prefixed_slide_sources(self):
        repo = Path(__file__).resolve().parents[2]

        with TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            source_slides_dir = tmp_path / "source-slides"
            source_slides_dir.mkdir()
            for index in range(1, 4):
                source = (
                    repo
                    / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                    / "assets"
                    / "slides"
                    / f"slide-{index:02}.png"
                )
                shutil.copy2(
                    source,
                    source_slides_dir / f"checklist-span-slide-{index:02}.png",
                )

            result = run(
                [
                    sys.executable,
                    str(repo / "matrice-slide-ai" / "create_variant.py"),
                    "--slug",
                    "jeu-prefixe",
                    "--title",
                    "Jeu préfixé",
                    "--storyboard",
                    str(
                        repo
                        / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                        / "source"
                        / "storyboard.md"
                    ),
                    "--slides-dir",
                    str(source_slides_dir),
                    "--slide-prefix",
                    "checklist-span-",
                ],
                cwd=tmp_path,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )

            self.assertEqual(0, result.returncode, result.stderr)
            copied_names = sorted(
                path.name
                for path in (tmp_path / "jeu-prefixe" / "assets" / "slides").glob(
                    "*.png"
                )
            )
            self.assertEqual(
                ["slide-01.png", "slide-02.png", "slide-03.png"],
                copied_names,
            )

    def test_publish_variant_requires_generated_outputs(self):
        repo = Path(__file__).resolve().parents[2]

        root_files_before = self.read_sensitive_root_files(repo)
        result = run(
            [
                sys.executable,
                str(repo / "matrice-slide-ai" / "publish_variant.py"),
                "--slug",
                "jeu-absent",
            ],
            cwd=repo,
            text=True,
            stderr=PIPE,
        )

        self.assertNotEqual(0, result.returncode)
        self.assertEqual(
            root_files_before,
            self.read_sensitive_root_files(repo),
            msg="Une publication invalide ne doit pas modifier les fichiers racine.",
        )
        self.assertIn("jeu non vérifiable", result.stderr)

    def test_publish_variant_updates_catalog_and_root_after_build(self):
        repo = Path(__file__).resolve().parents[2]

        with TemporaryDirectory() as tmp_dir:
            temp_repo = Path(tmp_dir) / "repo"
            temp_repo.mkdir()
            shutil.copytree(
                repo / "matrice-slide-ai",
                temp_repo / "matrice-slide-ai",
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
            )
            (temp_repo / "published-versions.json").write_text(
                "[]\n",
                encoding="utf-8",
            )

            create_result = run(
                [
                    sys.executable,
                    str(temp_repo / "matrice-slide-ai" / "create_variant.py"),
                    "--slug",
                    "jeu-test",
                    "--title",
                    "Jeu test",
                    "--storyboard",
                    str(
                        repo
                        / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                        / "source"
                        / "storyboard.md"
                    ),
                    "--slides-dir",
                    str(
                        repo
                        / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                        / "assets"
                        / "slides"
                    ),
                ],
                cwd=temp_repo,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(0, create_result.returncode, create_result.stderr)

            build_result = run(
                [sys.executable, str(temp_repo / "jeu-test" / "build.py")],
                cwd=temp_repo / "jeu-test",
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(0, build_result.returncode, build_result.stderr)

            metadata_path = temp_repo / "jeu-test" / "variant.json"
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            metadata["catalog_label"] = "Partie test"
            metadata_path.write_text(
                json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            publish_result = run(
                [
                    sys.executable,
                    str(temp_repo / "matrice-slide-ai" / "publish_variant.py"),
                    "--slug",
                    "jeu-test",
                ],
                cwd=temp_repo,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(
                0,
                publish_result.returncode,
                msg=(
                    "publish_variant.py a échoué.\n"
                    f"stdout:\n{publish_result.stdout}\n"
                    f"stderr:\n{publish_result.stderr}"
                ),
            )

            catalog = json.loads(
                (temp_repo / "published-versions.json").read_text(encoding="utf-8")
            )
            self.assertEqual(1, len(catalog))
            entry = catalog[0]
            self.assertEqual("jeu-test", entry["slug"])
            self.assertEqual("Partie test", entry["label"])
            self.assertRegex(entry["date_publication"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertNotIn(
                "date_maj",
                entry,
                msg="un jeu publié pour la première fois n'a pas de date de mise à jour",
            )
            root_html = (temp_repo / "index.html").read_text(encoding="utf-8")
            self.assertIn('href="jeu-test/"', root_html)
            self.assertIn("Partie test", root_html)
            self.assertNotIn(
                '<p class="fr-tile__desc">Présentation.</p>',
                root_html,
                msg="la tuile doit porter la date de publication, pas le libellé générique",
            )
            self.assertRegex(root_html, r"Publié le \d{1,2}(?:er)? \w+ \d{4}")
            self.assertIn(
                "jeu-test/assets/downloads/jeu-test-slides.zip",
                root_html,
            )
            self.assertNotIn("matrice-slide-ai", root_html)

    def test_publish_variant_rejects_stale_generated_pages(self):
        repo = Path(__file__).resolve().parents[2]

        with TemporaryDirectory() as tmp_dir:
            temp_repo = Path(tmp_dir) / "repo"
            temp_repo.mkdir()
            shutil.copytree(
                repo / "matrice-slide-ai",
                temp_repo / "matrice-slide-ai",
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
            )
            (temp_repo / "published-versions.json").write_text(
                "[]\n",
                encoding="utf-8",
            )
            (temp_repo / "index.html").write_text(
                "<!doctype html><title>Racine intacte</title>\n",
                encoding="utf-8",
            )

            create_result = run(
                [
                    sys.executable,
                    str(temp_repo / "matrice-slide-ai" / "create_variant.py"),
                    "--slug",
                    "jeu-test",
                    "--title",
                    "Jeu test",
                    "--storyboard",
                    str(
                        repo
                        / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                        / "source"
                        / "storyboard.md"
                    ),
                    "--slides-dir",
                    str(
                        repo
                        / "miweb-offre-mutualisee-listes-diffusion-2026-longue"
                        / "assets"
                        / "slides"
                    ),
                ],
                cwd=temp_repo,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(0, create_result.returncode, create_result.stderr)

            build_result = run(
                [sys.executable, str(temp_repo / "jeu-test" / "build.py")],
                cwd=temp_repo / "jeu-test",
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )
            self.assertEqual(0, build_result.returncode, build_result.stderr)

            root_files_before = self.read_sensitive_root_files(temp_repo)
            slides_path = temp_repo / "jeu-test" / "slides.json"
            slides = json.loads(slides_path.read_text(encoding="utf-8"))
            slides[0]["titre"] = "Titre modifié après génération"
            slides_path.write_text(
                json.dumps(slides, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            publish_result = run(
                [
                    sys.executable,
                    str(temp_repo / "matrice-slide-ai" / "publish_variant.py"),
                    "--slug",
                    "jeu-test",
                ],
                cwd=temp_repo,
                stdout=PIPE,
                stderr=PIPE,
                text=True,
            )

            self.assertNotEqual(0, publish_result.returncode)
            self.assertEqual(
                root_files_before,
                self.read_sensitive_root_files(temp_repo),
                msg="Une variante périmée ne doit pas modifier les fichiers racine.",
            )
            # Les tests du jeu signalent la page périmée avant le contrôle de fraîcheur.
            self.assertRegex(
                publish_result.stderr, r"artefacts générés périmés|n’est pas à jour"
            )

    def test_variant_build_does_not_publish_root_index(self):
        repo = Path(__file__).resolve().parents[2]
        variant_slugs = [
            "miweb-objectifs-2030-v1",
            "miweb-objectifs-2030-v2",
            "miweb-objectifs-2030-v3",
            "miweb-objectifs-2030-v4",
            "miweb-offre-mutualisee-listes-diffusion-2026-condensee",
            "miweb-offre-mutualisee-listes-diffusion-2026-longue",
        ]

        for slug in variant_slugs:
            with self.subTest(slug=slug), TemporaryDirectory() as tmp_dir:
                temp_repo = Path(tmp_dir) / "repo"
                temp_repo.mkdir()
                root_index = temp_repo / "index.html"
                root_index.write_text(
                    "<!doctype html><title>Accueil racine intact</title>\n",
                    encoding="utf-8",
                )
                shutil.copytree(
                    repo / slug,
                    temp_repo / slug,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
                )

                root_before = root_index.read_text(encoding="utf-8")
                build_result = run(
                    [
                        sys.executable,
                        str(temp_repo / slug / "build.py"),
                    ],
                    cwd=temp_repo / slug,
                    stdout=PIPE,
                    stderr=PIPE,
                    text=True,
                )

                self.assertEqual(0, build_result.returncode, build_result.stderr)
                self.assertEqual(
                    root_before,
                    root_index.read_text(encoding="utf-8"),
                    msg=(
                        "Le build d'une variante ne doit pas publier "
                        f"l'accueil racine : {slug}"
                    ),
                )


if __name__ == "__main__":
    unittest.main()
