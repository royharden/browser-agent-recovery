"""Durable authority round-trip and documented refusals.

Drives the shipped Authority and the rlab CLI. A second process reopens the
same SQLite file. Expected content is whatever the first process committed.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from rlab.authority import Authority
from rlab.cli import main
from rlab.contracts import Intent, PublicTask, Target


def _outside_onedrive() -> Path:
    root = Path(tempfile.gettempdir()) / "rlab-durable-authority"
    root.mkdir(exist_ok=True)
    if any("onedrive" in part.casefold() for part in root.resolve().parts):
        raise RuntimeError("temp directory is inside OneDrive")
    return root


class DurableAuthorityTest(unittest.TestCase):
    def test_commit_close_reopen_round_trip(self) -> None:
        store = Path(tempfile.mkdtemp(dir=_outside_onedrive())) / "authority.sqlite3"
        store.touch()
        first = Authority(store)
        task = first.setup("F1", 7)
        result = first.mutate(
            task,
            Intent(
                "root-order",
                "order",
                "widget-7",
                (("quantity", "1"),),
                Target("w", "snap", "item", "widget-7", "row"),
                0,
            ),
            "req-1",
            "agent_direct",
        )
        committed = first.committed_state(task.run_id)
        first.close()
        self.assertEqual(result["changed"], True)
        self.assertEqual(committed["version"], result["state_version"])
        self.assertEqual(committed["run_id"], task.run_id)
        self.assertTrue(any(item["id"] == "widget-7" and item["deleted"] == 0
                            for item in committed["items"]))
        self.assertEqual(committed["effects"][-1]["target"], "widget-7")
        self.assertEqual(committed["effects"][-1]["kind"], "order")

        reader = (
            "import json,sys\n"
            "from rlab.authority import Authority\n"
            "path, run_id, epoch = sys.argv[1:]\n"
            "authority = Authority(__import__('pathlib').Path(path))\n"
            "state = authority.committed_state(run_id)\n"
            "refusal = None\n"
            "try:\n"
            "    from rlab.contracts import PublicTask\n"
            "    authority.visible_items(PublicTask(run_id, epoch, 'x', '/tasks/' + run_id))\n"
            "except ValueError as exc:\n"
            "    refusal = str(exc)\n"
            "authority.close()\n"
            "json.dump({'state': state, 'refusal': refusal}, sys.stdout)\n"
        )
        env = os.environ.copy()
        env["PYTHONPATH"] = str(SRC)
        completed = subprocess.run(
            [sys.executable, "-c", reader, str(store), task.run_id, task.epoch],
            check=False,
            capture_output=True,
            text=True,
            env=env,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["state"], committed)
        self.assertIn("CLOCK_DOMAIN", payload["refusal"])

    def test_cross_epoch_refusal_is_not_success(self) -> None:
        store = Path(tempfile.mkdtemp(dir=_outside_onedrive())) / "authority.sqlite3"
        store.touch()
        authority = Authority(store)
        task = authority.setup("F2", 3)
        other = PublicTask(task.run_id, "0" * 32, task.goal, task.start_path)
        with self.assertRaises(ValueError) as caught:
            authority.visible_items(other)
        authority.close()
        self.assertIn("cross-epoch", str(caught.exception))
        self.assertNotIn("PASS", str(caught.exception))

    def test_missing_admission_refuses_execution(self) -> None:
        from io import StringIO
        from contextlib import redirect_stdout

        buffer = StringIO()
        with redirect_stdout(buffer):
            code = main(["run"])
        body = json.loads(buffer.getvalue())
        self.assertEqual(code, 3)
        self.assertEqual(body["status"], "pending")
        self.assertEqual(body["execution"], "not_run")
        self.assertNotEqual(body["status"], "complete")


if __name__ == "__main__":
    unittest.main()
