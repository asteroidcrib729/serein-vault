"""Explicit installer probe using only disposable synthetic data."""

import json
import platform
import tempfile
from pathlib import Path

from . import __version__
from .gui import COLORS, VaultApp
from .service import VaultService


def _require(condition: bool, message: str):
    if not condition:
        raise AssertionError(message)


def run_smoke(report: Path):
    with tempfile.TemporaryDirectory(prefix="serein-smoke-") as directory:
        root = Path(directory)
        password = "Synthetic installer test only"  # noqa: S105
        service, _ = VaultService.signup(root / "test.svdb", "installer.test", password)
        app = None
        try:
            token = service.encrypt_message("Installer roundtrip ✓", "Smoke label")
            _require(
                service.decrypt_message(token) == "Installer roundtrip ✓",
                "Message roundtrip mismatch.",
            )
            source = root / "original.txt"
            source.write_bytes(b"synthetic file\n" * 100)
            service.encrypt_file(source, root / "encrypted.svault")
            service.decrypt_file(root / "encrypted.svault", root / "recovered.txt")
            _require(
                source.read_bytes() == (root / "recovered.txt").read_bytes(),
                "File roundtrip mismatch.",
            )
            _require(service.health()["integrity"] == "ok", "Vault health check failed.")
            service.backup(root / "backup.svdb")
            app = VaultApp()
            app.service = service
            app.vault_path.set(str(service.vault.path))
            app._show_workspace()
            app.update()
            _require(app.copy_output_button.winfo_ismapped(), "Copy button is not mapped.")
            _require(
                app._scrolling.precise
                or not str(app.tk.call("info", "patchlevel")).startswith("9"),
                "Tk 9 precision scrolling is not active.",
            )
            result = {
                "ok": True,
                "version": __version__,
                "python": platform.python_version(),
                "tk": str(app.tk.call("info", "patchlevel")),
                "theme": "dark",
                "surface": COLORS["surface"],
                "message_roundtrip": True,
                "file_roundtrip": True,
                "health": True,
                "backup": True,
                "real_tk_workspace": True,
                "synthetic_data_only": True,
            }
        finally:
            if app is not None:
                app.close()
            else:
                service.close()
        restored = VaultService.login(root / "backup.svdb", "installer.test", password)
        try:
            _require(
                restored.decrypt_message(token) == "Installer roundtrip ✓",
                "Backup restore message mismatch.",
            )
            result["backup_restore"] = True
        finally:
            restored.close()
    report.parent.mkdir(parents=True, exist_ok=True)
    with report.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
