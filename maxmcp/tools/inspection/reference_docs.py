"""Max 버전과 플러그인 범위에 맞는 번들 레퍼런스를 검색합니다."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from ...server import mcp


_SKILLS = Path(__file__).resolve().parents[2] / "skills" / "3dsmax-mcp-dev"
_MAX_YEAR = 2024
_BUILTIN_NAMES = {"maxscript", "pymxs", "3ds max", "3dsmax", "builtin"}
_AUTODESK_HELP = "https://help.autodesk.com/cloudhelp/2024/ENU/MAXScript-Help/"
_INMAX_PYTHON_HELP = "https://help.autodesk.com/cloudhelp/2024/ENU/MAXDEV-Python/"


@mcp.tool()
def find_max_reference(max_year: int, keyword: str, plugin: str = "MAXScript",
                       plugin_version: str | None = None) -> dict[str, Any]:
    """버전별 도움말의 출처, 검색 일치 항목, 확인할 수 없는 정보를 반환합니다.

    3ds Max 2024 기본 MAXScript·pymxs 레퍼런스를 검색합니다. 외부 플러그인의
    다른 버전 설명을 대입하지 않습니다. 속성의 단위와 enum은 실제 인스턴스에서
    mx.params로 확인하고, 이 결과의 문서 버전을 함께 대조합니다.
    """
    if not keyword.strip():
        raise ValueError("keyword에 도구명 또는 속성을 입력하세요.")
    result: dict[str, Any] = {
        "max_year": max_year, "plugin": plugin, "plugin_version": plugin_version,
        "matches": [], "sources": [], "missing": [],
    }
    if max_year != _MAX_YEAR or plugin.strip().casefold() not in _BUILTIN_NAMES:
        result["missing"] = ["해당 Max 연도와 플러그인 버전에 대응하는 번들 문서가 없습니다.",
                             "대상 Max에서 설치 여부, 버전 및 mx.params 결과를 확인하세요."]
        return result
    if plugin_version and not re.fullmatch(r"2024(?:\.\d+)*", plugin_version.strip()):
        result["missing"] = ["요청한 플러그인 버전과 3ds Max 2024 기본 API 버전이 일치하지 않습니다."]
        return result
    result["sources"] = [
        {"kind": "bundled", "version": "v2.0.1", "path": "maxmcp/skills/3dsmax-mcp-dev"},
        {"kind": "autodesk_help", "version": "2024", "url": _AUTODESK_HELP},
        {"kind": "autodesk_help", "version": "2024", "url": _INMAX_PYTHON_HELP},
    ]
    terms = re.findall(r"\w+", keyword.casefold())
    if not terms:
        raise ValueError("keyword에 검색 가능한 글자나 숫자를 입력하세요.")
    for path in sorted(_SKILLS.glob("maxscript-*.md")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if all(term in line.casefold() for term in terms):
                result["matches"].append({"source": path.name, "line": number, "text": line.strip()[:360]})
                if len(result["matches"]) == 12:
                    return result
    if not result["matches"]:
        result["missing"] = ["번들 도움말에 일치 항목이 없습니다. Autodesk 2024 도움말과 mx.params를 확인하세요."]
    return result
