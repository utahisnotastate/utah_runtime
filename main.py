import argparse
import json
import sys
import uuid
from pathlib import Path
from typing import Any, Dict, Optional

from core.chrono_snapshot import ChronoSnapshot
from core.engine import UtahEngine
from core.lazarus_patcher import LazarusDaemon
from core.semantic_binder import SemanticBinder


class UtahOrchestrator:
    """
    Central integration layer for the U.T.A.H. Runtime.
    Manages execution, Lazarus healing, and Chrono-State rewind.
    """

    def __init__(
        self,
        file_path: str,
        max_retries: int = 5,
        context: Optional[Dict[str, Any]] = None,
        session_id: Optional[str] = None,
        api_key: Optional[str] = None,
    ):
        self.target_file = Path(file_path)
        self.max_retries = max_retries
        self.context: Dict[str, Any] = dict(context or {})
        self.session_id = session_id or f"exec_{uuid.uuid4().hex[:8]}"
        self.api_key = api_key
        self.chrono = ChronoSnapshot(session_id=self.session_id)
        self.binder = SemanticBinder()

    def execute(self) -> bool:
        print(
            f"[U.T.A.H. ORCHESTRATOR] Initiating lifecycle for "
            f"{self.target_file.name} (session={self.session_id})"
        )

        engine = UtahEngine(
            str(self.target_file),
            api_key=self.api_key,
            semantic_binder=self.binder,
        )
        patcher = LazarusDaemon(self.target_file)

        self.chrono.capture_state(self.context)

        for attempt in range(1, self.max_retries + 1):
            stdout, stderr, success = engine.execute_with_sandbox()

            if success:
                print(
                    f"[U.T.A.H. ORCHESTRATOR] Execution successful on attempt "
                    f"{attempt}."
                )
                self.chrono.clear_snapshot()
                print("-" * 40)
                if stdout:
                    print(stdout)
                print("-" * 40)
                return True

            print(
                f"[U.T.A.H. ORCHESTRATOR] Fault detected on attempt {attempt}. "
                "Halting execution."
            )

            with open(self.target_file, encoding="utf-8") as f:
                raw_code = f.read()

            repaired = patcher.analyze_and_heal(stderr, raw_code)

            if not repaired:
                print(
                    "[U.T.A.H. ORCHESTRATOR] Error is unrecoverable by standard "
                    "mutagenesis. Manual intervention required."
                )
                if stderr:
                    print(stderr)
                return False

            restored = self.chrono.rewind_state()
            if restored is not None:
                self.context = restored
                print(
                    "[U.T.A.H. ORCHESTRATOR] Code healed. Memory restored. "
                    f"Resuming execution (context keys: {list(self.context.keys())})."
                )
            else:
                print(
                    "[U.T.A.H. ORCHESTRATOR] Code healed. No snapshot to rewind; "
                    "continuing with current context."
                )

            self.chrono.capture_state(self.context)

        print(
            "[U.T.A.H. ORCHESTRATOR] Maximum repair limits exceeded. "
            "Execution halted."
        )
        return False


def transmute_code(
    code: str,
    max_retries: int = 5,
    context: Optional[Dict[str, Any]] = None,
    api_key: Optional[str] = None,
) -> dict:
    """
    In-memory transmutation with Chrono-State and Semantic Resolution.
    """
    import tempfile

    iterations = 0
    current_code = code
    session_id = f"transmute_{uuid.uuid4().hex[:8]}"
    chrono = ChronoSnapshot(session_id=session_id)
    working_context: Dict[str, Any] = dict(context or {})
    binder = SemanticBinder()

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".js", delete=False, encoding="utf-8"
    ) as tmp:
        tmp_path = Path(tmp.name)
        tmp.write(current_code)

    try:
        engine = UtahEngine(
            str(tmp_path), api_key=api_key, semantic_binder=binder
        )
        patcher = LazarusDaemon(tmp_path)
        chrono.capture_state(working_context)

        for _attempt in range(1, max_retries + 1):
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(current_code)

            stdout, stderr, success = engine.execute_with_sandbox()

            if success:
                chrono.clear_snapshot()
                with open(tmp_path, encoding="utf-8") as f:
                    current_code = f.read()
                return {
                    "status": "healed" if iterations > 0 else "ok",
                    "iterations": iterations,
                    "healed_code": current_code,
                    "stdout": stdout,
                    "context": working_context,
                }

            healed, new_code = patcher.heal_code_in_memory(stderr, current_code)
            if not healed:
                return {
                    "status": "failed",
                    "iterations": iterations,
                    "healed_code": current_code,
                    "context": working_context,
                    "error": stderr,
                }

            current_code = new_code
            iterations += 1

            restored = chrono.rewind_state()
            if restored is not None:
                working_context = restored
            chrono.capture_state(working_context)

        return {
            "status": "failed",
            "iterations": iterations,
            "healed_code": current_code,
            "context": working_context,
            "error": "Maximum repair limits exceeded.",
        }
    finally:
        chrono.clear_snapshot()
        if tmp_path.exists():
            tmp_path.unlink()


def gateway_call(
    service: str,
    action: str,
    payload: Dict[str, Any],
    api_key: str,
) -> Dict[str, Any]:
    """Universal SDK Gateway — routes intent to HTTP without NPM."""
    binder = SemanticBinder()
    return binder.execute_dynamic_call(service, action, payload, api_key)


def _load_context_file(path: Optional[str]) -> Dict[str, Any]:
    if not path:
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="U.T.A.H. Runtime Environment")
    parser.add_argument("script", help="The JavaScript file to execute and auto-heal")
    parser.add_argument(
        "--context",
        help="JSON file with execution context (cart, user, etc.) for Chrono rewind",
    )
    parser.add_argument(
        "--api-key",
        help="API key for Semantic Network Resolution (or set UTAH_API_KEY)",
    )
    args = parser.parse_args()

    orchestrator = UtahOrchestrator(
        args.script,
        context=_load_context_file(args.context),
        api_key=args.api_key,
    )
    if not orchestrator.execute():
        sys.exit(1)
