# PyJal3DSMCP

[English](README.md) · [릴리스](https://github.com/jalnaga/PyJal3DSMCP/releases) · [변경 이력](CHANGELOG.md)

3ds Max 명령 검색, 전용 뷰포트 촬영, 팀 라이브러리 관리 실행을 제공하는 MCP 서버입니다. Windows x64용 배포물에는 3ds Max 2024·2025·2026·2027 브리지와 각 연도의 내장 Python 바인딩(2024는 3.10, 2025·2026은 3.11, 2027은 3.13)이 들어 있습니다. 실제 Max에서 확인한 버전은 2024입니다. 외부 서버는 Python 3.13과 MCP SDK 1.x를 사용합니다.

## Windows 배포물 설치

[v3.1.0 릴리스](https://github.com/jalnaga/PyJal3DSMCP/releases/tag/v3.1.0)에서 `PyJal3DSMCP-3.1.0-windows-x64-python3.13.zip`을 받습니다. SHA-256을 릴리스 노트의 값과 대조한 뒤 새 폴더에 압축을 풉니다. 압축을 푼 `SHA256SUMS`에는 배포물 내부 파일의 체크섬이 있습니다.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\PyJal3DSMCP-3.1.0-windows-x64-python3.13.zip
```

작업을 저장하고 Max를 닫은 뒤 풀어 놓은 폴더에서 PowerShell을 실행합니다.

```powershell
$wheel = (Get-Item .\pyjal3dsmcp-*-py3-none-any.whl).FullName
uv tool install --python 3.13 --offline --no-index --find-links . $wheel
pyjal3dsmcp-install --client codex --dry-run --json
pyjal3dsmcp-install --client codex --yes
```

설치 상태는 `pyjal3dsmcp-install --status --json`으로 확인합니다. 제거 계획은 `pyjal3dsmcp-uninstall --dry-run --json`을 사용합니다. 팀 프로필은 `pyjal3dsmcp-team set <경로>`로 연결합니다.

## 이전 버전에서 올리기

작업을 저장하고 Max와 MCP 클라이언트(Codex, Claude 등)를 모두 닫습니다. 새 배포물을 푼 폴더에서 PowerShell을 열고 다음을 실행합니다. 설치된 `pyjal3dsmcp-update`는 자기 실행 환경을 교체하지 않으므로 이 명령으로 올립니다.

```powershell
$wheel = (Get-Item .\pyjal3dsmcp-*-py3-none-any.whl).FullName
uv tool install --python 3.13 --offline --no-index --find-links . --reinstall $wheel
pyjal3dsmcp-install --client codex --yes
```

설치기는 v2.x가 남긴 Max 패키지 `ApplicationPlugins\3dsmax-mcp`, 이전 skill `3dsmax-mcp-dev`, PyJal을 가리키는 `3dsmax-mcp` 등록을 지웁니다. 사용자 설정(`mcp_config.ini`), 팀 프로필 연결, `%LOCALAPPDATA%\3dsmax-mcp`의 렌더 프리셋·캐시는 남깁니다. 원래 3dsmax-mcp 서버를 따로 쓰고 있으면 그 서버의 파일은 지우지 않고 경고만 출력합니다. 올린 뒤 Max와 MCP 클라이언트를 다시 시작합니다.

## 명령 검색과 장면 검토

`list_max_instances`, `select_max_instance`로 대상 Max를 고르고 쓰기에는 `expected_pid`를 전달합니다. 기본 목록에는 `run_python`, 인스턴스 라우팅 도구 4개, `library_*` 직접 호출 12개가 있습니다. 기존 `query_scene`은 `run_python` 안에서 `mx.tools.query_scene(action="overview")`로 실행합니다. `mx.find_tools`, `mx.help`로 명령을 찾고 `mx.params`, `mx.tools.find_max_reference`로 속성과 버전별 도움말을 확인합니다.

`mx.tools.agent_viewport(action="open")`으로 촬영 창을 열고 `mx.tools.capture_multi_view`의 결과를 `mx.show`로 첨부합니다. 긴 변 768px에서 시작합니다. 캡션에서 대상·프레임·시점을 확인합니다. 이미지가 없거나 클라이언트가 읽을 수 없으면 시각 판정을 보류합니다. 변형된 표면의 화면 좌표 편집은 첫 배포에서 보류합니다.

시계열을 촬영하려면 `frames=[0, 18]`처럼 정수 프레임을 지정합니다. 필요하면 Max에서 애니메이션 구간을 임시로 늘리고 촬영 후 원래 구간과 시각을 복원합니다. 각 타일의 실제 시각은 `frame_ticks`에 담깁니다. 요청 시각에 도달할 수 없으면 이미지 없이 오류를 반환합니다.

색을 확인하려면 AGENT VIEWPORT에서 `shading="smooth"` 또는 `"flat"`을 지정해 스틸을 촬영합니다. Max는 뷰포트 업데이트를 처리하고 같은 시점에서 다시 촬영합니다. 이미지가 첨부되고 `image_evidence`의 캡션에 `color_readiness.status == "ready"`가 있을 때 화면에 보이는 색을 보고합니다. 미확인이면 뷰포트 맵 표시와 텍스처 파일을 확인한 뒤 같은 뷰를 다시 촬영합니다. 로딩이 끝났다는 근거가 없으면 색 판정을 계속 보류합니다.

[팀 라이브러리 가이드](docs/pyjal/DLEL-AGENT-GUIDE.md)를 참고하세요. 이관 출처와 라이선스는 `THIRD_PARTY_NOTICES`에 있습니다.
