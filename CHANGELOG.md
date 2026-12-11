# PyJal3DSMCP 변경 이력

## v3.0.0

2026-12-11 (UTC)에 공개한 정식 릴리스입니다. [릴리스 v3.0.0](https://github.com/jalnaga/PyJal3DSMCP/releases/tag/v3.0.0) · [태그 대상 커밋 `dca3cf4`](https://github.com/jalnaga/PyJal3DSMCP/commit/dca3cf4e2962)

### 주요 변경

- Python MCP 서버와 3ds Max 2024용 네이티브 브리지를 하나의 오프라인 배포물로 제공합니다. 3dsmax-mcp를 별도 패키지로 설치하지 않고 이관한 소스를 함께 배포하며, 출처와 라이선스는 `THIRD_PARTY_NOTICES`에 기록했습니다.
- PyJal 브리지가 자체 플러그인 식별자와 PID별 파이프를 사용하므로 원래 3dsmax-mcp 브리지와 함께 설치할 수 있습니다.
- Code Mode로 Max 명령을 검색하고 시그니처를 확인합니다(`mx.find_tools`, `mx.help`, `mx.params`). 기존 팀 라이브러리 자동화는 `library_*` 직접 호출 12개를 그대로 사용할 수 있습니다.
- 선택한 객체를 여러 시점이나 프레임에서 촬영해 실제 MCP 이미지와 캡션으로 반환합니다. 프레임 묶음 촬영은 Max에서 평가한 시각을 `frame_ticks`로 기록하고 촬영 후 타임라인을 복원합니다. 색은 캡션의 `color_readiness`가 준비 상태일 때만 보고합니다.

### 호환성 변경

- 기본 도구 목록이 `run_python`, 인스턴스 라우팅 도구 4개, `library_*` 12개로 바뀌었습니다. `query_scene` 같은 이전 장면 도구는 `run_python` 안에서 `mx.tools.<이름>(...)`으로 호출합니다.
- 검증한 Max 버전은 3ds Max 2024입니다. 배포물의 브리지와 내장 Python 3.10 바인딩은 Max 2024용으로 빌드되었습니다.
- 설치는 Windows x64 · Python 3.13용 릴리스 ZIP으로 합니다. Git 소스에는 빌드된 브리지가 없으므로 v2.x의 Git 소스 설치 안내(`uvx --from git+...`)는 이 버전에 적용되지 않습니다.

### 설치 및 다운로드

- [PyJal3DSMCP-3.0.0-windows-x64-python3.13.zip](https://github.com/jalnaga/PyJal3DSMCP/releases/download/v3.0.0/PyJal3DSMCP-3.0.0-windows-x64-python3.13.zip)을 받고 SHA-256을 `b91a3b656b30b4c86b62ec716811f72c9f5993799beb5cf2946d19e992daf49b`와 대조한 뒤 [한국어 설치 안내](https://github.com/jalnaga/PyJal3DSMCP/blob/master/README.ko.md#windows-배포물-설치) · [English setup guide](https://github.com/jalnaga/PyJal3DSMCP/blob/master/README.md#install-a-windows-release)를 따르세요.
- 새로 설치한 Windows 11과 Max 2024.2에서 설치, 객체 편집, 실행 취소, 이미지 수신과 제거를 확인했습니다.

[v2.3.0에서 v3.0.0까지 비교](https://github.com/jalnaga/PyJal3DSMCP/compare/v2.3.0...v3.0.0)

## v2.3.0

[릴리스 v2.3.0](https://github.com/jalnaga/PyJal3DSMCP/releases/tag/v2.3.0)

- 읽기 전용 `library_diagnose_surfaces`로 3ds Max에 연결하거나 카탈로그를 변경하지 않고 팀 신뢰 루트의 발견 경로와 등록 경로를 비교할 수 있습니다. 같은 ID와 실제 원본 경로를 가진 기존 등록은 수동 승인 기록이 없을 때 새 표면 등록으로 전환되며, 첫 성공한 `library_attach`의 `auto_migrated`에 표시됩니다. [공개 커밋 `18adcfe`](https://github.com/jalnaga/PyJal3DSMCP/commit/18adcfe2227b)
- Upstream 3dsmax-mcp를 1.7.8로 갱신했습니다. [공개 커밋 `411269a`](https://github.com/jalnaga/PyJal3DSMCP/commit/411269a11809)
- 공개 설치 안내를 정리하고 이 변경 이력을 추가했습니다.

[v2.2.0에서 v2.3.0까지 비교](https://github.com/jalnaga/PyJal3DSMCP/compare/v2.2.0...v2.3.0)

Git 설치는 릴리스 노트에 명시된 전체 커밋 SHA를 사용합니다. Git 없이 설치하려면 Windows x64 · Python 3.13용 [PyJal3DSMCP-2.3.0-windows-x64-python3.13.zip](https://github.com/jalnaga/PyJal3DSMCP/releases/download/v2.3.0/PyJal3DSMCP-2.3.0-windows-x64-python3.13.zip)을 받고 릴리스 노트의 SHA-256과 대조하세요. [한국어 설치 안내](https://github.com/jalnaga/PyJal3DSMCP/blob/v2.3.0/README.ko.md#git으로-설치) · [English setup guide](https://github.com/jalnaga/PyJal3DSMCP/blob/v2.3.0/README.md#install-from-git)

## v2.2.0

2026-11-20 (UTC)에 공개한 Windows 프리릴리스입니다. [릴리스 v2.2.0](https://github.com/jalnaga/PyJal3DSMCP/releases/tag/v2.2.0) · [태그 대상 커밋 `1a970c0`](https://github.com/jalnaga/PyJal3DSMCP/commit/1a970c087efc)

### 주요 변경

- Windows에서 에이전트의 안내를 받아 데스크톱 클라이언트에 서버를 설치할 수 있습니다. 영어와 한국어 설치 안내를 제공합니다.
- 설치·업데이트·제거의 상태 조회, dry-run 및 JSON 출력을 지원합니다.
- 개인 프로필을 관리하고 팀이 관리하는 외부 프로필을 연결할 수 있습니다. 팀 배포용 작업 사본의 변경 계획과 검증을 지원하며, 배포본에 공개 예제 프로필을 포함했습니다.

### 설치 및 다운로드

- Git 설치는 위 릴리스 페이지에 명시된 전체 커밋 SHA를 사용합니다. [한국어 설치 안내](https://github.com/jalnaga/PyJal3DSMCP/blob/v2.2.0/README.ko.md#설치와-업데이트) · [English setup guide](https://github.com/jalnaga/PyJal3DSMCP/blob/v2.2.0/README.md#installation-and-updates)
- Git 없이 설치하려면 Windows x64 · Python 3.13용 [PyJal3DSMCP-2.2.0-windows-x64-python3.13.zip](https://github.com/jalnaga/PyJal3DSMCP/releases/download/v2.2.0/PyJal3DSMCP-2.2.0-windows-x64-python3.13.zip)을 받으세요. 다운로드한 ZIP의 SHA-256을 `0b6e9cd4fd8b668212961e1075a562ab1a36b4d424acb05188d3a9e3d018e554`와 대조한 뒤 [Git 없는 Windows 배포 절차](https://github.com/jalnaga/PyJal3DSMCP/blob/v2.2.0/README.ko.md#git-없는-windows-배포)를 따르세요.
- 배포 ZIP은 Python 3.13.2 격리 환경에서 검증했습니다. 실제 3ds Max, UAC 및 데스크톱 클라이언트에서의 인수 테스트가 남아 있습니다. [릴리스 검증 안내](https://github.com/jalnaga/PyJal3DSMCP/releases/tag/v2.2.0)

## 태그 이전 공개 기록

- [`cb10c35`](https://github.com/jalnaga/PyJal3DSMCP/commit/cb10c35e2350)는 패키지 버전 2.1.0의 첫 공개 스냅샷입니다.
- [`8933b6c`](https://github.com/jalnaga/PyJal3DSMCP/commit/8933b6c08efa)는 패키지 버전 2.1.0에서 에이전트 안내형 데스크톱 설치와 영어·한국어 설정 문서를 추가한 공개 스냅샷입니다.

[첫 공개 스냅샷에서 v2.2.0까지 비교](https://github.com/jalnaga/PyJal3DSMCP/compare/cb10c35e2350...v2.2.0)
