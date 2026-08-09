from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path
import time

from rik_ai.domain import RikAIError


@contextmanager
def vault_write_lock(vault_dir: Path, timeout_seconds: float = 10.0, poll_interval_seconds: float = 0.1):
    vault_dir.mkdir(parents=True, exist_ok=True)
    lock_dir = vault_dir / ".rik_ai.lock"
    deadline = time.monotonic() + timeout_seconds

    while True:
        try:
            lock_dir.mkdir()
            break
        except FileExistsError:
            if time.monotonic() >= deadline:
                raise RikAIError(f"別の書き込み処理が進行中です。少し待ってから再実行してください: {lock_dir}")
            time.sleep(poll_interval_seconds)

    try:
        yield
    finally:
        try:
            lock_dir.rmdir()
        except FileNotFoundError:
            pass
