#!/usr/bin/env python3
"""허브 런처 → 피클 미니앱 단일 파일 빌드 (work/lab-deck/index.html → mini-apps/lab-deck/index.html).

- data/experiments.js 를 인라인해 오프라인·CDN 없는 단일 HTML 로 만든다.
- index.html 의 `var MINI_PROMPT = false;` 를 true 로 바꿔,
  모달 안에 피클에게 보내는 prompt: 링크(💬 피클에게 1호 제작 요청)가 붙게 한다.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC_HTML = Path(__file__).resolve().parents[1] / "index.html"
SRC_DATA = Path(__file__).resolve().parents[1] / "data/experiments.js"
OUT_DIR = ROOT / "mini-apps/lab-deck"
OUT_HTML = OUT_DIR / "index.html"

DATA_TAG = '<script src="data/experiments.js"></script>'
MINI_FLAG_OFF = "var MINI_PROMPT = false;"
MINI_FLAG_ON = "var MINI_PROMPT = true;"


def main() -> None:
    html = SRC_HTML.read_text(encoding="utf-8")
    data = SRC_DATA.read_text(encoding="utf-8")

    assert DATA_TAG in html, "index.html 에 data/experiments.js script 태그가 없습니다"
    assert MINI_FLAG_OFF in html, "index.html 에 MINI_PROMPT 플래그가 없습니다"
    assert "</script" not in data.lower(), "experiments.js 안에 </script> 문자열이 있습니다"

    mini = html.replace(DATA_TAG, "<script>\n" + data + "\n</script>", 1)
    mini = mini.replace(MINI_FLAG_OFF, MINI_FLAG_ON, 1)
    # 피클 미니앱 화면에는 클립보드 API가 없다 → 웹 전용 복사 기능 블록을 통째로 뺴는다
    mini, n_stripped = re.subn(r"\n?[ \t]*/\* \[WEB_ONLY_START\][^\n]*\*/.*?/\* \[WEB_ONLY_END\] \*/[ \t]*\n?", "\n", mini, flags=re.S)
    assert n_stripped >= 1, "WEB_ONLY 블록을 찾지 못했습니다"

    # 인앱에서는 외부로 나가는 요청이 하나도 없어야 한다
    ext = [u for u in re.findall(r"https?://[^\s\"'<>]+", mini) if "www.w3.org" not in u]
    assert not ext, f"외부 URL 이 남아 있습니다: {ext[:5]}"
    assert 'src="data/experiments.js"' not in mini, "외부 data 스크립트 참조가 남아 있습니다"
    assert MINI_FLAG_ON in mini
    assert "navigator.clipboard" not in mini, "미니앱 빌드에 클립보드 API 코드가 남아 있습니다"
    assert "location.href" not in mini, "미니앱 빌드에 location.href 이동 코드가 남아 있습니다"
    assert "WEB_ONLY" not in mini, "WEB_ONLY 블록이 남아 있습니다"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(mini, encoding="utf-8")
    print(f"wrote {OUT_HTML} ({len(mini):,} chars / {OUT_HTML.stat().st_size:,} bytes)")
    print("MINI_PROMPT flag on:", MINI_FLAG_ON in mini, "| web-only blocks stripped:", n_stripped)
    print("inline experiments:", mini.count('"id": "'), "id fields")


if __name__ == "__main__":
    main()
