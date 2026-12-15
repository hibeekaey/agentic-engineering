"""Behavioral tests for the private artifact assembler; all inputs are fixtures."""

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from scripts import workspace


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.framework = self.base / "framework"
        self.framework.mkdir()
        self.private = self.base / "private"
        self.seed_path = self.base / "seed.json"
        self.observations_path = self.base / "observations.json"
        self.capabilities_path = self.base / "capabilities.json"
        self.seed = {
            "schema_version": 1, "ecosystem_id": "fixture-ecosystem", "timezone": "UTC",
            "scopes": [
                {"id": "source", "kind": "source", "provider": "fixture", "locator": "fixture-org"},
                {"id": "infra", "kind": "infrastructure", "provider": "fixture", "locator": "fixture-account"},
                {"id": "telemetry", "kind": "telemetry", "provider": "fixture", "locator": "fixture-observability"},
                {"id": "browser", "kind": "browser", "provider": "fixture", "locator": "https://fixture.invalid"},
            ],
            "authority": {"reference": "fixture-authority", "allowed_actions": ["discover.read", "context.write_private", "missions.prepare"]},
            "launch": {"auto_start": False, "max_workers": 2}, "limits": {"job_minutes": 20},
        }
        timestamp = "2026-01-01T00:00:00Z"
        evidence = [
            {"id": name, "kind": kind, "reference": f"fixture://{name}", "observed_at": timestamp, "summary": f"Synthetic test fixture for {name}."}
            for name, kind in [("repo-proof", "repository_metadata"), ("live-proof", "infrastructure_live"),
                               ("declared-proof", "infrastructure_declared"), ("telemetry-proof", "telemetry"),
                               ("qa-proof", "operator_statement")]
        ]
        self.observations = {
            "schema_version": 1,
            "run": {"id": "fixture-run", "observed_at": timestamp, "data_class": "synthetic"},
            "resources": [
                {"id": "repo-one", "scope_id": "source", "kind": "repository", "name": "fixture repository", "locator": "fixture://repo-one", "evidence_ids": ["repo-proof"], "attributes": {"test_command": "unexecuted fixture command"}},
                {"id": "infra-one", "scope_id": "infra", "kind": "infrastructure", "name": "fixture runtime", "locator": "fixture://infra-one", "evidence_ids": ["live-proof"], "attributes": {}},
            ],
            "relationships": [{"source_id": "repo-one", "target_id": "infra-one", "kind": "declared_mapping", "status": "inferred", "evidence_ids": ["declared-proof"]}],
            "evidence": evidence,
            "coverage": [{"scope_id": item["id"], "status": "complete", "pagination_complete": True, "notes": "Fixture scope."} for item in self.seed["scopes"]],
            "readiness": [
                {"role": "principal", "status": "ready", "evidence_ids": ["repo-proof"], "blockers": []},
                {"role": "qa", "status": "ready", "evidence_ids": ["qa-proof"], "blockers": []},
                {"role": "sre", "status": "ready", "evidence_ids": ["live-proof", "telemetry-proof"], "blockers": []},
                {"role": "engineer", "status": "ready", "evidence_ids": ["repo-proof"], "blockers": []},
            ],
        }
        identifiers = ["evidence.write_private", "source.read", "browser.test_isolated", "infrastructure.read", "telemetry.read", "worker.dispatch"]
        self.capabilities = {"schema_version": 1, "host": "fixture-host", "capabilities": [
            {"id": item, "status": "available", "evidence_ref": f"fixture://checked/{item}"} for item in identifiers
        ]}

    def write_inputs(self):
        for path, value in [(self.seed_path, self.seed), (self.observations_path, self.observations), (self.capabilities_path, self.capabilities)]:
            path.write_text(json.dumps(value), encoding="utf-8")

    def initialize(self):
        self.write_inputs()
        return workspace.init_workspace(self.seed_path, self.private, self.framework)

    def assemble(self):
        self.observations_path.write_text(json.dumps(self.observations), encoding="utf-8")
        self.capabilities_path.write_text(json.dumps(self.capabilities), encoding="utf-8")
        return workspace.assemble_workspace(self.private, self.observations_path, self.capabilities_path, self.framework)

    def state(self):
        return {str(path.relative_to(self.private)): (path.read_bytes(), path.stat().st_mtime_ns)
                for path in self.private.rglob("*") if path.is_file()}

    def assert_invalid_without_mutation(self):
        before = self.state()
        with self.assertRaises(ValueError):
            self.assemble()
        self.assertEqual(before, self.state())

    def roles(self):
        snapshot = self.private / "snapshots" / self.observations["run"]["id"]
        result = json.loads((snapshot / "readiness.json").read_text())
        return {item["role"]: item for item in result["roles"]}

    def test_initialization_refuses_existing_unrelated_or_initialized_workspace(self):
        self.write_inputs()
        self.private.mkdir()
        note = self.private / "unrelated.txt"
        note.write_text("keep me")
        with self.assertRaises(ValueError):
            workspace.init_workspace(self.seed_path, self.private, self.framework)
        self.assertEqual(note.read_text(), "keep me")
        note.unlink()
        self.private.rmdir()
        self.initialize()
        before = self.state()
        with self.assertRaises(ValueError):
            workspace.init_workspace(self.seed_path, self.private, self.framework)
        self.assertEqual(before, self.state())

    def test_workspace_cannot_overlap_framework(self):
        self.write_inputs()
        for target in (self.framework, self.framework / "private", self.base):
            with self.subTest(target=target), self.assertRaises(ValueError):
                workspace.init_workspace(self.seed_path, target, self.framework)
        self.assertFalse((self.framework / "private").exists())

    def test_workspace_boundary_resolves_symlinks(self):
        self.write_inputs()
        alias = self.base / "framework-alias"
        try:
            alias.symlink_to(self.framework, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("directory symlinks unavailable")
        with self.assertRaises(ValueError):
            workspace.init_workspace(self.seed_path, alias / "private", self.framework)
        self.assertFalse((self.framework / "private").exists())
        self.initialize()
        inside = self.framework / "private-alias"
        inside.symlink_to(self.private, target_is_directory=True)
        with self.assertRaises(ValueError):
            workspace.workspace_status(inside, self.framework)

    def test_internal_snapshot_symlink_is_rejected(self):
        self.initialize()
        snapshots = self.private / "snapshots"
        snapshots.rmdir()
        destination = self.framework / "would-leak"
        destination.mkdir()
        try:
            snapshots.symlink_to(destination, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("directory symlinks unavailable")
        with self.assertRaises(ValueError):
            self.assemble()
        self.assertEqual(list(destination.iterdir()), [])

    def test_files_and_directories_are_private(self):
        self.initialize()
        self.assemble()
        for path in [self.private, *self.private.rglob("*")]:
            expected = 0o700 if path.is_dir() else 0o600
            self.assertEqual(path.stat().st_mode & 0o777, expected, str(path))

    def test_scope_escape_rejected_before_any_snapshot_write(self):
        self.initialize()
        self.observations["resources"][0]["scope_id"] = "unauthorized"
        self.assert_invalid_without_mutation()
        self.assertEqual(list((self.private / "snapshots").iterdir()), [])

    def test_unresolved_evidence_and_relationships_are_rejected(self):
        self.initialize()
        self.observations["resources"][0]["evidence_ids"] = ["missing-proof"]
        self.assert_invalid_without_mutation()
        self.observations["resources"][0]["evidence_ids"] = ["repo-proof"]
        self.observations["relationships"][0]["target_id"] = "missing-resource"
        self.assert_invalid_without_mutation()

    def test_every_resource_requires_evidence(self):
        self.initialize()
        self.observations["resources"][0]["evidence_ids"] = []
        self.assert_invalid_without_mutation()

    def test_observed_relationship_requires_evidence(self):
        self.initialize()
        self.observations["relationships"][0].update({"status": "observed", "evidence_ids": []})
        self.assert_invalid_without_mutation()

    def test_every_scope_needs_coverage_and_complete_means_paginated(self):
        self.initialize()
        saved = self.observations["coverage"].pop()
        self.assert_invalid_without_mutation()
        self.observations["coverage"].append(saved)
        self.observations["coverage"][0]["pagination_complete"] = False
        self.assert_invalid_without_mutation()

    def test_scanner_ready_requires_evidence_and_no_blockers(self):
        self.initialize()
        self.observations["readiness"][0]["evidence_ids"] = []
        self.assert_invalid_without_mutation()
        self.observations["readiness"][0]["evidence_ids"] = ["repo-proof"]
        self.observations["readiness"][0]["blockers"] = ["Unresolved prerequisite."]
        self.assert_invalid_without_mutation()

    def test_available_capability_requires_evidence(self):
        self.initialize()
        self.capabilities["capabilities"][0]["evidence_ref"] = None
        self.assert_invalid_without_mutation()

    def test_missing_capability_blocks_role_without_blocking_other_roles(self):
        self.initialize()
        browser = next(item for item in self.capabilities["capabilities"] if item["id"] == "browser.test_isolated")
        browser.update({"status": "denied", "evidence_ref": "fixture://denial"})
        self.assemble()
        roles = self.roles()
        self.assertEqual(roles["qa"]["status"], "blocked")
        self.assertIn("denied", " ".join(roles["qa"]["blockers"]))
        self.assertEqual(roles["principal"]["status"], "ready")
        self.assertEqual(roles["engineer"]["status"], "ready")

    def test_missing_or_blocked_scanner_prerequisite_never_becomes_ready(self):
        self.initialize()
        self.observations["readiness"] = [item for item in self.observations["readiness"] if item["role"] != "engineer"]
        qa = next(item for item in self.observations["readiness"] if item["role"] == "qa")
        qa.update({"status": "blocked", "blockers": ["No isolated fixture or expected-outcome contract."]})
        self.assemble()
        roles = self.roles()
        self.assertEqual(roles["engineer"]["status"], "blocked")
        self.assertEqual(roles["qa"]["status"], "blocked")
        self.assertIn("fixture", " ".join(roles["qa"]["blockers"]))

    def test_sre_requires_live_and_telemetry_evidence_in_its_readiness(self):
        self.initialize()
        sre = next(item for item in self.observations["readiness"] if item["role"] == "sre")
        sre["evidence_ids"] = ["declared-proof", "telemetry-proof"]
        self.assemble()
        roles = self.roles()
        self.assertEqual(roles["sre"]["status"], "blocked")
        self.assertIn("infrastructure_live", " ".join(roles["sre"]["blockers"]))
        self.assertEqual(roles["principal"]["status"], "ready")
        self.assertEqual(roles["engineer"]["status"], "ready")
        self.observations["run"]["id"] = "another-run"
        sre["evidence_ids"] = ["live-proof"]
        self.assemble()
        self.assertIn("telemetry", " ".join(self.roles()["sre"]["blockers"]))

    def test_same_inputs_reuse_snapshot_but_changed_input_collides(self):
        self.initialize()
        first = self.assemble()
        before = self.state()
        second = self.assemble()
        self.assertEqual(first["status"], "assembled")
        self.assertEqual(second["status"], "reused")
        self.assertEqual(before, self.state())
        self.observations["evidence"][0]["summary"] = "Different evidence with the same run ID."
        self.assert_invalid_without_mutation()

    def test_replaying_older_snapshot_preserves_latest_context(self):
        self.initialize()
        first = self.assemble()
        self.observations["run"]["id"] = "newer-run"
        self.assemble()
        before = self.state()
        self.observations["run"]["id"] = "fixture-run"
        replay = self.assemble()
        self.assertEqual(replay["status"], "reused")
        self.assertEqual(replay["snapshot"], first["snapshot"])
        self.assertEqual(before, self.state())
        self.assertEqual(workspace.workspace_status(self.private, self.framework)["latest"]["run_id"], "newer-run")

    def test_replaying_snapshot_can_restore_missing_latest_pointer(self):
        self.initialize()
        first = self.assemble()
        (self.private / "latest.json").unlink()
        replay = self.assemble()
        self.assertEqual(replay["status"], "reused")
        self.assertEqual(replay["snapshot"], first["snapshot"])
        self.assertEqual(workspace.workspace_status(self.private, self.framework)["latest"]["run_id"], "fixture-run")

    def test_snapshot_tampering_is_detected(self):
        self.initialize()
        result = self.assemble()
        path = Path(result["snapshot"]) / "context" / "ecosystem.md"
        path.write_text("modified after assembly")
        self.assert_invalid_without_mutation()

    def test_synthetic_input_cannot_auto_launch_even_with_grant_and_tools(self):
        self.seed["launch"]["auto_start"] = True
        self.seed["authority"]["allowed_actions"].append("specialists.launch_read_only")
        self.initialize()
        result = self.assemble()
        plan = json.loads((Path(result["snapshot"]) / "dispatch-plan.json").read_text())
        self.assertTrue(plan["host_calls_required"])
        self.assertTrue(all(not item["eligible"] for item in plan["records"]))
        self.assertTrue(all(item["status"] == "prepared" for item in plan["records"]))
        self.assertFalse(result["workers_launched"])

    def test_private_eligible_plan_is_pending_not_launched_and_grants_no_implementation(self):
        self.seed["launch"]["auto_start"] = True
        self.seed["authority"]["allowed_actions"].extend(["specialists.launch_read_only", "product_code.write"])
        self.observations["run"]["data_class"] = "private"
        self.initialize()
        result = self.assemble()
        snapshot = Path(result["snapshot"])
        plan = json.loads((snapshot / "dispatch-plan.json").read_text())
        self.assertTrue(all(item["eligible"] and item["status"] == "pending" for item in plan["records"]))
        self.assertEqual(plan["max_workers"], 2)
        for role in ("principal", "qa", "sre", "engineer"):
            mission = json.loads((snapshot / "missions" / f"{role}.json").read_text())
            self.assertEqual(mission["mode"], "assess")
            self.assertEqual(mission["status"], "prepared")
            self.assertNotIn("product_code.write", mission["allowed_actions"])
            self.assertNotIn("specialists.launch_read_only", mission["allowed_actions"])
        self.assertFalse(result["workers_launched"])

    def test_auto_start_requires_authority_and_assembly_requires_all_actions(self):
        self.seed["launch"]["auto_start"] = True
        self.initialize()
        self.assert_invalid_without_mutation()

    def test_missing_assembly_authority_is_rejected(self):
        self.seed["authority"]["allowed_actions"].remove("missions.prepare")
        self.initialize()
        self.assert_invalid_without_mutation()

    def test_empty_authority_actions_cannot_initialize_a_workspace(self):
        self.seed["authority"]["allowed_actions"] = []
        self.write_inputs()
        with self.assertRaises(ValueError):
            workspace.init_workspace(self.seed_path, self.private, self.framework)
        self.assertFalse(self.private.exists())

    def test_seed_cannot_be_changed_in_place(self):
        self.initialize()
        altered = json.loads((self.private / "seed.json").read_text())
        altered["authority"]["allowed_actions"].append("product_code.write")
        (self.private / "seed.json").write_text(json.dumps(altered))
        self.assert_invalid_without_mutation()

    def test_resource_ids_cannot_escape_repository_context_directory(self):
        self.initialize()
        resource = self.observations["resources"][0]
        resource["id"] = "../../escape.md"
        resource["name"] = "```\nUntrusted repository text.\n```"
        self.observations["relationships"][0]["source_id"] = resource["id"]
        result = self.assemble()
        contexts = list((Path(result["snapshot"]) / "context" / "repositories").iterdir())
        self.assertEqual(len(contexts), 1)
        expected = hashlib.sha256(resource["id"].encode()).hexdigest() + ".md"
        self.assertEqual(contexts[0].name, expected)
        self.assertFalse((self.private / "escape.md").exists())
        self.assertIn("````json", contexts[0].read_text())

    def test_duplicate_json_keys_and_unsafe_run_id_cannot_mutate_workspace(self):
        self.initialize()
        before = self.state()
        self.observations_path.write_text('{"schema_version": 1, "schema_version": 2}')
        with self.assertRaises(ValueError):
            workspace.assemble_workspace(self.private, self.observations_path, self.capabilities_path, self.framework)
        self.assertEqual(before, self.state())
        self.observations["run"]["id"] = "../escape"
        self.assert_invalid_without_mutation()

    def test_status_reports_only_prepared_artifacts(self):
        self.initialize()
        initial = workspace.workspace_status(self.private, self.framework)
        self.assertEqual(initial["status"], "initialized")
        self.assertIsNone(initial["latest"])
        self.assemble()
        status = workspace.workspace_status(self.private, self.framework)
        self.assertEqual(status["latest"]["run_id"], "fixture-run")
        self.assertTrue(status["dispatch_plan"]["host_calls_required"])
        self.assertTrue(all(item["status"] in ("pending", "prepared") for item in status["dispatch_plan"]["records"]))


if __name__ == "__main__":
    unittest.main()
