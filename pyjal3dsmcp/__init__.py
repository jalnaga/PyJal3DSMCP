"""PyJal3DSMCP: Max 명령 탐색, 비주얼 검토와 DLEL 관리 실행을 제공하는 MCP 서버.

- ``upstream``: 이관 패키지(``maxmcp``)의 브리지 및 서버 접점.
- ``server``: 진입점(``pyjal3dsmcp``). Code Mode와 직접 호출 DLEL 도구를 등록합니다.
- ``library_tools``: ``library_*`` 고정 Tool 12개, 에이전트 가이드 resource, 안내 prompt.
- ``installer``: 설치·업데이트·제거 wrapper(``pyjal3dsmcp-install``·``-update``·``-uninstall``).
- ``client_configs``: 앱 설정 파일(Claude Desktop·Cursor·OpenCode)의 ``pyjal3dsmcp`` 항목 처리.

이 패키지를 import하는 것만으로는 MCP 서버를 불러오지 않습니다.
"""
