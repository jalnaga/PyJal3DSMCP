"""wheel 및 sdist에 빌드 시점의 Git 출처를 기록한다."""

import os
from pathlib import Path
import re
import subprocess
import tempfile

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class ProvenanceHook(BuildHookInterface):
    def initialize(self, version, build_data):
        root = Path(self.root)
        if self.target_name == "wheel":
            self.include_max_assets(root, build_data["force_include"])
        info = {"commit": None, "dirty": None}
        if (root / ".git").exists():
            def git(*args):
                return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
            commit = git("rev-parse", "HEAD")
            if re.fullmatch("[a-f0-9]{40}", commit):
                info.update(commit=commit, dirty=bool(git("status", "--porcelain")))
        if info["commit"] is None:
            return
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False) as stream:
            stream.write(f"COMMIT = {info['commit']!r}\nDIRTY = {info['dirty']!r}\n")
            self.generated = Path(stream.name)
        build_data["force_include"][str(self.generated)] = "pyjal3dsmcp/_build_info.py"

    def include_max_assets(self, root, files):
        """Max 전용 DLL을 외부 Python 확장으로 설치하지 않고 패키지 자원으로 포함합니다."""
        staging = Path(os.environ.get("PYJAL_NATIVE_BUILD", root / "build/max-2024/Release"))
        bridge = staging / "pyjal_mcp_bridge.gup"
        module = staging / "python/_mx.cp310-win_amd64.pyd"
        site = Path(os.environ.get("PYJAL_INMAX_SITE", root / "build/inmax/cp310"))
        release = os.environ.get("PYJAL_RELEASE_BUILD") == "1"
        if release or "PYJAL_NATIVE_BUILD" in os.environ or bridge.exists() or module.exists():
            for source, relative in (
                (bridge, "pyjal_mcp_bridge_2024.gup"),
                (module, "mx_2024/_mx.cp310-win_amd64.pyd"),
            ):
                if not source.is_file():
                    raise FileNotFoundError(f"Max 2024 빌드 자원이 없습니다: {source}")
                files[str(source)] = f"maxmcp/native/bin/{relative}"
        if release or "PYJAL_INMAX_SITE" in os.environ or site.exists():
            required = ("pydantic/__init__.py", "pydantic_core/_pydantic_core.cp310-win_amd64.pyd",
                        "PIL/_imaging.cp310-win_amd64.pyd", "annotated_types/__init__.py",
                        "typing_extensions.py", "typing_inspection/__init__.py")
            missing = [name for name in required if not (site / name).is_file()]
            if missing:
                raise FileNotFoundError(f"Max 2024 내장 Python 자원이 없습니다: {site} ({', '.join(missing)})")
        if site.is_dir():
            files[str(site)] = "maxmcp/inmax/site/cp310"

    def finalize(self, version, build_data, artifact_path):
        if hasattr(self, "generated"):
            self.generated.unlink(missing_ok=True)
