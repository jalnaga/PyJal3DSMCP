"""wheel 및 sdist에 빌드 시점의 Git 출처를 기록한다."""

import importlib.util
import os
from pathlib import Path
import re
import subprocess
import tempfile

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


def _load_targets(root):
    """빌드 환경에 프로젝트 패키지가 없으므로 연도 표(maxmcp/max_targets.py)를 경로로 읽는다."""
    spec = importlib.util.spec_from_file_location("_pyjal_max_targets", Path(root) / "maxmcp/max_targets.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
        """연도별 Max 전용 DLL을 외부 Python 확장으로 설치하지 않고 패키지 자원으로 포함합니다.

        ``PYJAL_NATIVE_BUILD``는 ``max-<연도>/Release`` 폴더들을 담은 빌드 루트, ``PYJAL_INMAX_SITE``는
        ``cp310``·``cp311`` 같은 태그별 내장 Python 패키지 폴더를 담은 루트입니다. 정식 빌드
        (``PYJAL_RELEASE_BUILD=1``)는 모든 연도의 자원을 요구하고, 개발 빌드는 빌드된 연도만 싣습니다.
        """
        targets = _load_targets(root)
        native = Path(os.environ.get("PYJAL_NATIVE_BUILD", root / "build"))
        sites = Path(os.environ.get("PYJAL_INMAX_SITE", root / "build/inmax"))
        release = os.environ.get("PYJAL_RELEASE_BUILD") == "1"
        for year in targets.MAX_TARGETS:
            staging = native / f"max-{year}/Release"
            pairs = ((staging / "pyjal_mcp_bridge.gup", targets.bridge_name(year)),
                     (staging / "python" / targets.binding_name(year), f"mx_{year}/{targets.binding_name(year)}"))
            if not release and not any(source.exists() for source, _ in pairs):
                continue
            for source, relative in pairs:
                if not source.is_file():
                    raise FileNotFoundError(f"Max {year} 빌드 자원이 없습니다: {source}")
                files[str(source)] = f"maxmcp/native/bin/{relative}"
        for tag in targets.EMBEDDED_SITE_TAGS:
            site = sites / tag
            if not release and not site.exists():
                continue
            missing = [name for name in targets.site_markers(tag) if not (site / name).is_file()]
            if missing:
                raise FileNotFoundError(f"{tag} 내장 Python 자원이 없습니다: {site} ({', '.join(missing)})")
            files[str(site)] = f"maxmcp/inmax/site/{tag}"

    def finalize(self, version, build_data, artifact_path):
        if hasattr(self, "generated"):
            self.generated.unlink(missing_ok=True)
