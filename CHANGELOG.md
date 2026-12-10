# PyJal3DSMCP 변경 이력

## Unreleased

- 3ds Max 2024 브리지와 서버를 단일 배포물로 제공합니다.
- Code Mode 명령 검색, DLEL 관리 실행, 비주얼 증거와 촬영 캡션을 연결했습니다.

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
