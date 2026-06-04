import re
from pathlib import Path
from typing import Optional, Tuple


class LazarusDaemon:
    """
    Autonomic Immune System for the U.T.A.H. Runtime.
    Performs deterministic syntax and reference error healing at runtime.
    """

    def __init__(self, target_file: Path):
        self.target_file = target_file

    def analyze_and_heal(self, stack_trace: str, raw_code: str) -> bool:
        """
        Ingests the error trace, identifies the point of failure,
        and applies a structural patch to the source code.
        Returns True if a patch was applied, False if unrecoverable.
        """
        error_line, error_type, error_message = self._extract_failure_coordinates(
            stack_trace
        )

        if not error_line:
            print("[LAZARUS DAEMON] Critical System Failure. Coordinates unreadable.")
            return False

        print(
            f"[LAZARUS DAEMON] Anomaly detected at Line {error_line}: {error_type}"
        )

        lines = raw_code.split("\n")
        target_index = error_line - 1

        if target_index >= len(lines) or target_index < 0:
            return False

        patched_code = self._apply_mutation(
            lines, target_index, error_type, error_message
        )

        if patched_code:
            self._write_patch(patched_code)
            print("[LAZARUS DAEMON] Mutagenesis successful. Code patched.")
            return True

        return False

    def _extract_failure_coordinates(
        self, stack_trace: str
    ) -> Tuple[Optional[int], Optional[str], str]:
        """Parses Node.js/V8 stack trace for line, error type, and message."""
        error_type_match = re.search(r"([A-Za-z]+Error): (.+)", stack_trace)
        error_type = (
            error_type_match.group(1) if error_type_match else "UnknownError"
        )
        error_message = (
            error_type_match.group(2).strip() if error_type_match else ""
        )

        line_match = re.search(r":(\d+):\d+", stack_trace)
        if line_match:
            return int(line_match.group(1)), error_type, error_message
        return None, None, ""

    def _apply_mutation(
        self,
        lines: list[str],
        target_index: int,
        error_type: str,
        error_message: str,
    ) -> Optional[str]:
        """Applies deterministic corrections to the failing code line."""
        faulty_line = lines[target_index]

        if error_type == "ReferenceError":
            missing_var_match = re.search(
                r"([a-zA-Z_$][0-9a-zA-Z_$]*) is not defined", error_message
            )
            if missing_var_match:
                missing_var = missing_var_match.group(1)
                insert_at = self._find_declaration_site(lines, missing_var, target_index)
                lines.insert(insert_at, f"let {missing_var} = null;")
                return "\n".join(lines)

        if error_type == "SyntaxError":
            if not faulty_line.strip().endswith(";"):
                lines[target_index] = faulty_line.rstrip() + ";"
                return "\n".join(lines)

        return None

    def heal_code_in_memory(self, stack_trace: str, raw_code: str) -> tuple[bool, str]:
        """
        Heals code without writing to disk. Used by the Transmutation API.
        Returns (healed, resulting_code).
        """
        error_line, error_type, error_message = self._extract_failure_coordinates(
            stack_trace
        )
        if not error_line:
            return False, raw_code

        lines = raw_code.split("\n")
        target_index = error_line - 1
        if target_index >= len(lines) or target_index < 0:
            return False, raw_code

        patched = self._apply_mutation(
            lines, target_index, error_type, error_message
        )
        if patched:
            return True, patched
        return False, raw_code

    def _find_declaration_site(
        self, lines: list[str], variable: str, fallback_index: int
    ) -> int:
        """Find the first line that uses the variable before declaring it."""
        pattern = re.compile(rf"\b{re.escape(variable)}\b")
        for i, line in enumerate(lines):
            if pattern.search(line) and not re.match(
                r"\s*(let|const|var|function)\s+", line
            ):
                return i
        return min(max(fallback_index, 0), len(lines))

    def _write_patch(self, patched_code: str) -> None:
        with open(self.target_file, "w", encoding="utf-8") as f:
            f.write(patched_code)
