"""Unit tests for tools/validate_templates_metadata.py.

Run from the repository root:

    python -m unittest discover -s tools/tests -v
"""

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "tools" / "validate_templates_metadata.py"
SCHEMA = json.loads((ROOT / "templates.metadata.schema.yaml").read_text(encoding="utf-8"))

spec = importlib.util.spec_from_file_location("validate_templates_metadata", MODULE_PATH)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


def template(name, image=None, container_name=None):
    return {
        "name": name,
        "image": image or f"{name.lower().replace(' ', '-')}/app:latest",
        "container_name": container_name or name.lower().replace(" ", "-"),
        "category": "Test",
        "description": "",
        "website": "https://example.com",
        "services": {},
    }


def metadata(name, image):
    return {
        "name": name,
        "image": image,
        "category": "Test",
        "description": "",
        "container_name": name.lower(),
        "source": "templates.yaml",
        "access": {"urls": [], "ports": []},
        "environment": [],
        "credentials": [],
        "volumes": [],
        "setup_notes": [],
        "documentation_urls": ["https://example.com"],
        "verification": {"status": "partially_verified", "source": "test", "runtime_test": "unknown"},
    }


class ValidateTests(unittest.TestCase):
    def test_valid_pair(self):
        templates = [template("Alpha"), template("Beta")]
        entries = [metadata("Alpha", templates[0]["image"]), metadata("Beta", templates[1]["image"])]
        self.assertEqual(validator.validate(entries, templates, SCHEMA), [])

    def test_count_mismatch(self):
        templates = [template("Alpha"), template("Beta")]
        entries = [metadata("Alpha", templates[0]["image"])]
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("entry count mismatch" in e for e in errors))

    def test_extra_template_metadata(self):
        templates = [template("Alpha")]
        entries = [
            metadata("Alpha", templates[0]["image"]),
            metadata("Ghost", "ghost/app:latest"),
        ]
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("entry count mismatch" in e for e in errors))
        self.assertTrue(any("join mismatch" in e for e in errors))

    def test_duplicate_name(self):
        templates = [template("Alpha"), template("Alpha", image="other/app:latest", container_name="alpha-2")]
        entries = [metadata(t["name"], t["image"]) for t in templates]
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("duplicate template name" in e for e in errors), errors)

    def test_duplicate_container_name(self):
        templates = [template("Alpha"), template("Beta", container_name="alpha")]
        entries = [metadata(t["name"], t["image"]) for t in templates]
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("duplicate template container_name" in e for e in errors), errors)

    def test_duplicate_image_repository_ignores_tag(self):
        templates = [template("Alpha", image="shared/app:1.0"), template("Beta", image="shared/app:2.0")]
        entries = [metadata(t["name"], t["image"]) for t in templates]
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("duplicate template image repository" in e for e in errors), errors)

    def test_declared_variant_can_share_base_image_repository(self):
        base = template("n8n", image="n8nio/n8n:latest", container_name="n8n")
        variant = template("n8n with PostgreSQL", image="n8nio/n8n:latest", container_name="n8n-postgres")
        variant["variant_of"] = "n8n"
        templates = [base, variant]
        entries = [metadata(item["name"], item["image"]) for item in templates]
        entries[1]["variant_of"] = "n8n"
        self.assertEqual(validator.validate(entries, templates, SCHEMA), [])

    def test_variant_must_reference_existing_template(self):
        base = template("Alpha", image="shared/app:1.0")
        variant = template("Beta", image="shared/app:2.0")
        variant["variant_of"] = "Missing"
        templates = [base, variant]
        entries = [metadata(item["name"], item["image"]) for item in templates]
        entries[1]["variant_of"] = "Missing"
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("variant_of 'Missing' is not a template" in error for error in errors), errors)
        self.assertTrue(any("duplicate template image repository" in error for error in errors), errors)

    def test_variant_must_share_base_image_repository(self):
        base = template("Alpha", image="shared/app:1.0")
        variant = template("Beta", image="other/app:1.0")
        variant["variant_of"] = "Alpha"
        templates = [base, variant]
        entries = [metadata(item["name"], item["image"]) for item in templates]
        entries[1]["variant_of"] = "Alpha"
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("uses a different image repository" in error for error in errors), errors)

    def test_image_tag_variants_are_not_duplicates_for_name_check(self):
        self.assertEqual(validator.image_repository("ghcr.io/org/app:latest"), "ghcr.io/org/app")
        self.assertEqual(validator.image_repository("localhost:5000/app"), "localhost:5000/app")

    def test_name_image_mismatch(self):
        templates = [template("Alpha")]
        entries = [metadata("Alpha", "different/app:latest")]
        errors = validator.validate(entries, templates, SCHEMA)
        self.assertTrue(any("join mismatch" in e for e in errors), errors)

    def test_missing_metadata_field(self):
        templates = [template("Alpha")]
        entry = metadata("Alpha", templates[0]["image"])
        del entry["setup_notes"]
        errors = validator.validate([entry], templates, SCHEMA)
        self.assertTrue(any("missing ['setup_notes']" in e for e in errors), errors)

    def test_missing_notes_reports_all_names(self):
        templates = [template("Alpha"), template("Beta"), template("Gamma")]
        notes = {"Beta": ["has notes"]}
        self.assertEqual(validator.missing_notes(templates, notes), ["Alpha", "Gamma"])

    def test_notes_do_not_require_code_changes(self):
        notes = {"Alpha": ["a note"]}
        entry = validator.metadata_for(template("Alpha"), notes)
        self.assertEqual(entry["setup_notes"][0], "a note")

    def test_quoted_template_name_is_unquoted(self):
        text = (
            '- name: "ARK: Survival Evolved"\n'
            "  description: Dedicated ARK server\n"
            "  category: Games\n"
            "  image: hermsi/ark-server:latest\n"
            "  container_name: ark\n"
            "  website: https://example.com\n"
            "  compose: |\n"
            "    services:\n"
            "      ark:\n"
            "        image: hermsi/ark-server:latest\n"
        )
        parsed = validator.parse_templates(text)
        self.assertEqual(parsed[0]["name"], "ARK: Survival Evolved")

    def test_variant_of_is_parsed_into_metadata(self):
        text = (
            "- name: n8n with PostgreSQL\n"
            "  variant_of: n8n\n"
            "  description: Workflow automation\n"
            "  category: Test\n"
            "  image: n8nio/n8n:latest\n"
            "  container_name: n8n-postgres\n"
            "  website: https://example.com\n"
            "  compose: |\n"
            "    services:\n"
            "      n8n:\n"
            "        image: n8nio/n8n:latest\n"
        )
        parsed = validator.parse_templates(text)
        entry = validator.metadata_for(parsed[0], {"n8n with PostgreSQL": []})
        self.assertEqual(entry["variant_of"], "n8n")

    def test_n8n_catalog_covers_supported_database_types(self):
        templates = validator.parse_templates((ROOT / "templates.yaml").read_text(encoding="utf-8"))
        n8n_templates = {
            item["name"]: item
            for item in templates
            if item["name"] == "n8n" or item.get("variant_of") == "n8n"
        }
        self.assertEqual(set(n8n_templates), {"n8n", "n8n with PostgreSQL"})
        self.assertEqual(
            n8n_templates["n8n"]["services"]["n8n"]["environment"].get("DB_TYPE", "sqlite"),
            "sqlite",
        )

        postgres_template = n8n_templates["n8n with PostgreSQL"]
        postgres = postgres_template["services"]
        postgres_environment = postgres["postgres"]["environment"]
        n8n_environment = postgres["n8n"]["environment"]
        self.assertEqual(n8n_environment["DB_TYPE"], "postgresdb")
        self.assertEqual(n8n_environment["DB_POSTGRESDB_HOST"], "postgres")
        self.assertEqual(
            n8n_environment["DB_POSTGRESDB_DATABASE"],
            postgres_environment["POSTGRES_DB"],
        )
        self.assertEqual(
            n8n_environment["DB_POSTGRESDB_USER"],
            postgres_environment["POSTGRES_USER"],
        )
        self.assertEqual(
            n8n_environment["DB_POSTGRESDB_PASSWORD"],
            postgres_environment["POSTGRES_PASSWORD"],
        )
        self.assertEqual(postgres["n8n"]["ports"], ["18567:5678"])
        self.assertEqual(postgres["postgres"]["image"], "postgres:18")
        for service_name, service in postgres.items():
            with self.subTest(service=service_name):
                self.assertIn(
                    service.get("restart", "no"),
                    {"no", "always"},
                    f"{service_name} restart policy is unsupported by WinContainers",
                )
        self.assertEqual(
            postgres_environment["PGDATA"],
            "/var/lib/postgresql/data",
        )
        self.assertEqual(postgres["postgres"]["ports"], [])
        self.assertIn(
            '        healthcheck:\n          test: ["CMD-SHELL", "pg_isready -U n8n -d n8n"]',
            postgres_template["compose"],
        )
        self.assertIn(
            "            condition: service_healthy",
            postgres_template["compose"],
        )
        self.assertIn(
            "n8n_postgres_data:/var/lib/postgresql/data",
            postgres["postgres"]["volumes"],
        )
        self.assertIn(
            "n8n_postgres_config:/home/node/.n8n",
            postgres["n8n"]["volumes"],
        )
        generated_metadata = validator.metadata_for(
            postgres_template,
            {"n8n with PostgreSQL": []},
        )
        credentials = {item["name"]: item for item in generated_metadata["credentials"]}
        self.assertTrue(credentials["POSTGRES_PASSWORD"]["insecure_demo_default"])

    def test_schema_count_pin_mismatch_is_reported(self):
        pinned = json.loads(json.dumps(SCHEMA))
        pinned["minItems"] = 1
        templates = [template("Alpha"), template("Beta")]
        entries = [metadata(t["name"], t["image"]) for t in templates]
        errors = validator.validate(entries, templates, pinned)
        self.assertTrue(any("minItems" in e for e in errors), errors)

    def test_passed_runtime_test_requires_evidence(self):
        templates = [template("Alpha")]
        entry = metadata("Alpha", templates[0]["image"])
        entry["verification"]["runtime_test"] = {"status": "passed"}
        errors = validator.validate([entry], templates, SCHEMA)
        self.assertTrue(any("without tested_at/evidence_url" in e for e in errors), errors)

    def test_passed_runtime_test_with_evidence(self):
        templates = [template("Alpha")]
        entry = metadata("Alpha", templates[0]["image"])
        entry["verification"]["runtime_test"] = {
            "status": "passed",
            "app_version": "1.0",
            "windows_build": "26100",
            "tested_at": "2026-12-11",
            "evidence_url": "https://example.com/evidence",
        }
        self.assertEqual(validator.validate([entry], templates, SCHEMA), [])

    def test_invalid_connect_protocol(self):
        templates = [template("Alpha")]
        entry = metadata("Alpha", templates[0]["image"])
        entry["access"]["connect"] = [{"service": "game", "protocol": "sctp", "host_port": 25565, "container_port": 25565}]
        errors = validator.validate([entry], templates, SCHEMA)
        self.assertTrue(any("connect protocol" in e for e in errors), errors)

    def test_replacement_must_exist(self):
        templates = [template("Alpha")]
        entry = metadata("Alpha", templates[0]["image"])
        entry["deprecated"] = True
        entry["replacement"] = "Missing"
        errors = validator.validate([entry], templates, SCHEMA)
        self.assertTrue(any("is not a template" in e for e in errors), errors)

    def test_requirements_must_be_boolean(self):
        templates = [template("Alpha")]
        entry = metadata("Alpha", templates[0]["image"])
        entry["requirements"] = {"gpu": "yes"}
        errors = validator.validate([entry], templates, SCHEMA)
        self.assertTrue(any("requirements.gpu" in e for e in errors), errors)

    def test_game_ports_get_connect_entries(self):
        services = validator.parse_compose([
            "    services:",
            "      game:",
            "        image: itzg/minecraft-server:latest",
            "        ports:",
            "          - \"25565:25565\"",
            "        environment:",
            "          EULA: \"TRUE\"",
            "",
        ])
        access = validator.access_for(services)
        self.assertEqual(access["connect"][0]["container_port"], 25565)
        self.assertTrue(validator.requirements_for(services)["eula"])


if __name__ == "__main__":
    unittest.main()
