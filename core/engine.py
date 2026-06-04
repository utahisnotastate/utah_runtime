import hashlib
import os
import re
import subprocess
import urllib.request
from pathlib import Path
from typing import Any, Dict, Optional

from core.semantic_binder import SemanticBinder

UTAH_CACHE_DIR = Path.home() / ".utah_cache"
UTAH_CACHE_DIR.mkdir(exist_ok=True)

PROJECT_CACHE_DIR = Path(__file__).resolve().parent.parent / "cache"
PROJECT_CACHE_DIR.mkdir(exist_ok=True)


class UtahEngine:
    """
    The Universal Task and Application Handler.
    A secure, zero-install execution environment for JavaScript.
    """

    def __init__(
        self,
        target_file: str,
        *,
        api_key: Optional[str] = None,
        semantic_binder: Optional[SemanticBinder] = None,
    ):
        self.target_file = Path(target_file)
        if not self.target_file.exists():
            raise FileNotFoundError(
                f"U.T.A.H. could not find the file: {self.target_file}"
            )
        self.api_key = api_key or os.environ.get("UTAH_API_KEY", "")
        self.binder = semantic_binder or SemanticBinder()
        self._shim_line_count = 0

    def _extract_and_cache_dependencies(self, code: str) -> str:
        """Scans code for direct URL imports and caches them globally."""
        url_pattern = re.compile(r'from\s+["\'](https?://[^\s"\']+)["\']')
        urls = url_pattern.findall(code)

        updated_code = code
        for url in urls:
            url_hash = hashlib.sha256(url.encode("utf-8")).hexdigest()
            cached_file = UTAH_CACHE_DIR / f"{url_hash}.js"

            if not cached_file.exists():
                print(f"[U.T.A.H. NETWORK] Caching dependency: {url}")
                urllib.request.urlretrieve(url, cached_file)

            local_path = str(cached_file).replace("\\", "/")
            updated_code = updated_code.replace(url, local_path)

        return updated_code

    def _prepare_execution_bundle(self, raw_code: str) -> str:
        """Applies semantic resolution, URL caching, and runtime shim injection."""
        has_utah_calls = bool(self.binder.register_services_in_code(raw_code))

        if has_utah_calls:
            print("[U.T.A.H. BINDER] Semantic Network Resolution active.")
            bridged, preresolved = self.binder.pre_resolve_calls(
                raw_code,
                self.api_key,
                dry_run=not bool(self.api_key),
            )
        else:
            bridged, preresolved = raw_code, {}

        secure_code = self._extract_and_cache_dependencies(bridged)
        shim = self.binder.build_runtime_shim(preresolved)
        # +1 accounts for the newline between shim and user code in the exec bundle
        self._shim_line_count = len(shim.splitlines()) + 1
        return shim + "\n" + secure_code

    def normalize_stack_trace(self, stderr: str) -> str:
        """Maps .utah_exec_* line numbers back to the user's source file."""
        if self._shim_line_count <= 0:
            return stderr

        def _adjust(match: re.Match[str]) -> str:
            line = max(1, int(match.group(2)) - self._shim_line_count)
            return f"{match.group(1)}:{line}:{match.group(3)}"

        return re.sub(
            r"(\.utah_exec_[^\s:]+):(\d+):(\d+)",
            _adjust,
            stderr,
        )

    def execute_with_sandbox(self) -> tuple[str, str, bool]:
        """
        Runs JavaScript in a restricted subprocess.
        Returns (stdout, stderr, success).
        """
        print(
            f"[U.T.A.H. ENGINE] Initializing secure execution for "
            f"{self.target_file.name}..."
        )

        with open(self.target_file, encoding="utf-8") as f:
            raw_code = f.read()

        exec_bundle = self._prepare_execution_bundle(raw_code)

        exec_file = self.target_file.parent / f".utah_exec_{self.target_file.name}"
        try:
            with open(exec_file, "w", encoding="utf-8") as f:
                f.write(exec_bundle)

            result = subprocess.run(
                ["node", "--no-warnings", str(exec_file)],
                capture_output=True,
                text=True,
                check=True,
            )
            print("[U.T.A.H. SUCCESS] Execution Complete.")
            return result.stdout, result.stderr, True

        except subprocess.CalledProcessError as e:
            print("[U.T.A.H. SYSTEM FAILURE] Fault detected in logic.")
            stderr = self.normalize_stack_trace(e.stderr or "")
            return e.stdout or "", stderr, False

        finally:
            if exec_file.exists():
                os.remove(exec_file)
