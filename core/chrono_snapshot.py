import copy
import pickle
import tempfile
from pathlib import Path
from typing import Any, Dict, Optional

SNAPSHOT_ROOT = Path(tempfile.gettempdir()) / "utah_snapshots"


class ChronoSnapshot:
    """
    State Preservation and Reversal Engine.
    Captures deep-memory snapshots prior to execution; rewinds on fault.
    """

    def __init__(self, session_id: str):
        self.session_id = session_id
        self.snapshot_dir = SNAPSHOT_ROOT
        self.snapshot_dir.mkdir(parents=True, exist_ok=True)
        self.snapshot_file = self.snapshot_dir / f"{self.session_id}.state"

    def capture_state(self, global_context: Dict[str, Any]) -> bool:
        """Takes a deep copy snapshot of the current execution context."""
        try:
            print(
                f"[U.T.A.H. CHRONO] Capturing memory state for session "
                f"{self.session_id}..."
            )
            isolated_state = copy.deepcopy(global_context)

            with open(self.snapshot_file, "wb") as f:
                pickle.dump(isolated_state, f, protocol=pickle.HIGHEST_PROTOCOL)

            return True
        except Exception as e:
            print(f"[U.T.A.H. CHRONO] Failed to serialize state: {e}")
            return False

    def rewind_state(self) -> Optional[Dict[str, Any]]:
        """Restores the exact data state from the last stable checkpoint."""
        if not self.snapshot_file.exists():
            print("[U.T.A.H. CHRONO] No snapshot found. Cannot rewind.")
            return None

        try:
            print(
                "[U.T.A.H. CHRONO] Reverting memory to previous stable checkpoint..."
            )
            with open(self.snapshot_file, "rb") as f:
                return pickle.load(f)
        except Exception as e:
            print(f"[U.T.A.H. CHRONO] State restoration failed: {e}")
            return None

    def clear_snapshot(self) -> None:
        """Removes the temporal marker after successful execution."""
        if self.snapshot_file.exists():
            self.snapshot_file.unlink()
