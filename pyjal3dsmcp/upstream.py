"""이관한 Max 브리지의 서버·설치·관리 실행 계약."""

from __future__ import annotations

import json
from types import ModuleType
from typing import Any

CODE_TOOL_PROFILE = "code"


def load_server() -> ModuleType:
    """PyJal에 포함된 MCP 서버를 불러옵니다."""
    from maxmcp import server

    return server


def process_start_time(pid: int) -> int | None:
    """프로세스 생성 시각을 Windows FILETIME 정수로 반환합니다."""
    from maxmcp.core.process_health import process_start_time as started

    return started(pid)


def run_python_in_max(code: str, expected_pid: int) -> Any:
    """DLEL 실행을 지정한 Max에 한 번 전송하고 Python 응답을 읽습니다."""
    from maxmcp.core.max_client import expect_pid
    from maxmcp.tools.system.execute import execute_python
    with expect_pid(expected_pid):
        raw = execute_python(code)
    if isinstance(raw, str):
        try:
            return json.loads(raw)
        except ValueError:
            return raw
    return raw


def load_installer() -> ModuleType:
    """프로세스 환경에 맞는 PyJal 설치 경로와 단계를 불러옵니다."""
    from maxmcp import installer

    return installer
