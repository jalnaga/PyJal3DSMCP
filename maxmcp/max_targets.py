"""PyJal 배포물이 브리지를 싣는 3ds Max 연도와 각 연도의 내장 Python 태그.

빌드 훅(pyjal3dsmcp/build_hook.py)과 공개 릴리스 도구는 이 파일을 경로로 읽는다. 그래서 표준 라이브러리 밖의
모듈을 import하지 않는다.

- ``MAX_TARGETS``: 연도별 ``_mx`` 확장 모듈의 Python 태그. 3ds Max 2025부터 SDK 호환성이 깨지므로 연도마다
  GUP과 ``_mx``를 따로 빌드한다.
- ``EMBEDDED_SITE_TAGS``: 서버 Python(3.13)과 다른 내장 Python의 태그. Max 안에서 도구 계층이 쓸 pydantic·
  Pillow를 이 태그별로 따로 싣는다. 3ds Max 2027은 서버와 같은 3.13이라 서버의 패키지를 그대로 쓴다.
"""

MAX_TARGETS = {2024: "cp310", 2025: "cp311", 2026: "cp311", 2027: "cp313"}
SERVER_TAG = "cp313"
EMBEDDED_SITE_TAGS = tuple(sorted({tag for tag in MAX_TARGETS.values() if tag != SERVER_TAG}))
PYTHON_VERSIONS = {"cp310": "3.10", "cp311": "3.11", "cp313": "3.13"}
# 내장 Python 패키지 폴더가 완전한지 볼 때 확인하는 파일(태그 자리에 실제 태그를 넣는다).
EMBEDDED_SITE_MARKERS = (
    "pydantic/__init__.py", "pydantic_core/_pydantic_core.{tag}-win_amd64.pyd", "PIL/_imaging.{tag}-win_amd64.pyd",
    "annotated_types/__init__.py", "typing_extensions.py", "typing_inspection/__init__.py",
)


def bridge_name(year: int) -> str:
    """wheel·Max 패키지 안에서 그 연도 브리지의 파일 이름."""
    return f"pyjal_mcp_bridge_{year}.gup"


def binding_name(year: int) -> str:
    """그 연도 ``_mx`` 확장 모듈의 파일 이름."""
    return f"_mx.{MAX_TARGETS[year]}-win_amd64.pyd"


def site_markers(tag: str) -> tuple[str, ...]:
    return tuple(marker.format(tag=tag) for marker in EMBEDDED_SITE_MARKERS)
