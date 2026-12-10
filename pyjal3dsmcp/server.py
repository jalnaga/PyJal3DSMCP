"""이관 서버의 Code Mode와 DLEL 등록을 연결하는 PyJal3DSMCP 진입점."""

from __future__ import annotations

from . import upstream

from . import library_tools  # noqa: F401


def main() -> None:
    """PyJal 서버를 stdio에서 실행합니다."""
    upstream.load_server().main()


if __name__ == "__main__":
    main()
