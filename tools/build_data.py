#!/usr/bin/env python3
"""노션 실험 목록표(마크다운 표) → data/experiments.js 생성기.

- 입력: downloads/노션-과학실험-HTML-제작-목록표.md (1~75번 표)
- 출력: work/lab-deck/data/experiments.js  (window.LAB_DECK = {...})
- slug / homeReady 는 아래 표에서 직접 관리한다. (목록표에 없는 판단 컬럼)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC_MD = ROOT / "downloads/노션-과학실험-HTML-제작-목록표.md"
OUT_JS = Path(__file__).resolve().parents[1] / "data/experiments.js"

# ── 분야 정의 (목록표의 1~4번 섹션 순서와 일치) ───────────────────────────
CATEGORIES = [
    {"key": "light",  "no": 1, "emoji": "🔴", "label": "빛·양자",      "full": "빛 · 레이저 · 파동 · 양자", "color": "#ff6b81", "soft": "rgba(255,107,129,.16)"},
    {"key": "force",  "no": 2, "emoji": "⚡", "label": "힘·유체",      "full": "힘 · 에너지 · 유체 · 공중부양", "color": "#35d0ff", "soft": "rgba(53,208,255,.16)"},
    {"key": "matter", "no": 3, "emoji": "🔥", "label": "전기·물질",    "full": "전기 · 자기 · 열 · 물질 · 화학", "color": "#ffb020", "soft": "rgba(255,176,32,.16)"},
    {"key": "bio",    "no": 4, "emoji": "🧬", "label": "생명·우주·융합", "full": "생명 · 지구 · 우주 · 융합/창의", "color": "#4ade80", "soft": "rgba(74,222,128,.16)"},
]

TARGET_WORD = {"수업": "class", "영재": "genius", "연수": "training", "강의": "lecture"}

# 4모드 스위치 · 대상 필터에서 쓰는 이름
MODES = [
    {"key": "class",    "emoji": "🏫", "label": "수업",     "chip": "수업", "point": "45분 정규 수업 — 도입·예상·실험·시뮬레이션·확인 문제·정리 3카드 흐름으로 차근차근"},
    {"key": "genius",   "emoji": "🔭", "label": "영재",     "chip": "영재", "point": "영재 심화 — 원리 ①·②와 서술·도전에서 탐구 질문을 더 깊게"},
    {"key": "training", "emoji": "👩‍🏫", "label": "교사연수", "chip": "연수", "point": "교사 연수 — 오개념 교정 포인트와 시연 팁, 집 대체 준비물을 크게 띄워 설명"},
    {"key": "lecture",  "emoji": "🎤", "label": "대중강의", "chip": "강의", "point": "대중 강의 — 표지 배경 모션과 시뮬레이션으로 첫 30초 시선을 잡기"},
]

# 11페이지 표준 뼈대 (모든 실험 공통)
STANDARD_PAGES = [
    {"no": 1,  "key": "cover",      "title": "표지",       "hint": "배경 모션 + 실험 제목"},
    {"no": 2,  "key": "intro",      "title": "도입",       "hint": "오늘 풀 질문 던지기"},
    {"no": 3,  "key": "predict",    "title": "예상",       "hint": "결과 예측 + 이유 쓰기"},
    {"no": 4,  "key": "experiment", "title": "실제 실험",   "hint": "실험실 ↔ 집 대체 준비물"},
    {"no": 5,  "key": "sim",        "title": "시뮬레이션", "hint": "직접 조작해 보기"},
    {"no": 6,  "key": "principle1", "title": "원리 ①",     "hint": "왜 그럴까"},
    {"no": 7,  "key": "principle2", "title": "원리 ②",     "hint": "한 겹 더 깊이"},
    {"no": 8,  "key": "check",      "title": "확인 문제",   "hint": "누른 뒤 정답 공개"},
    {"no": 9,  "key": "game",       "title": "미니게임",    "hint": "놀이로 굳히기"},
    {"no": 10, "key": "challenge",  "title": "서술·도전",   "hint": "내 말로 정리 + 심화 미션"},
    {"no": 11, "key": "end",        "title": "정리 3카드",  "hint": "오늘 배운 것 3장 + 다음 궁금증"},
]

# ── 75종 slug(파일 경로용) + homeReady(집에서 5분 가능: 가정용 대체 준비물 가능) ──
SLUGS = {
    1: "poisson-spot", 2: "laser-hair-single-slit", 3: "pencil-lead-double-slit", 4: "bend-light-with-fingers",
    5: "wine-glass-quantum", 6: "hologram-pyramid", 7: "retroreflection", 8: "glass-water-total-reflection",
    9: "crystal-ball-rainbow", 10: "secondary-rainbow-alexander", 11: "milk-scattering-sunset", 12: "uv-ir-spectrum",
    13: "lens-image-eye", 14: "mirror-sideview", 15: "plane-mirror-rgb", 16: "moving-cat-illusion",
    17: "sound-wave-doremi", 18: "light-genius-course", 19: "samgwangsa-dispersion",
    20: "laminar-balloon", 21: "coanda-vs-bernoulli", 22: "lighter-flame-levitation", 23: "levitation-air-water-sound",
    24: "mystery-tube-x-string", 25: "air-pressure-newspaper", 26: "mechanical-energy-basketball", 27: "mechanical-energy-snack",
    28: "stick-bomb", 29: "rubber-band-cup-stack", 30: "ruler-drop-1newton", 31: "floating-paper-balance",
    32: "buoyancy", 33: "friction-book-stack", 34: "balloon-tape-two-balloons", 35: "surface-tension-6",
    36: "peeing-doll", 37: "tumblewing-paper-plane", 38: "gravitrax", 39: "mousetrap-genius",
    40: "dropper-milk-ring-vortex", 41: "gravity-photo",
    42: "static-induction", 43: "magnets-rubber-magnet", 44: "electricity-magnetism-genius", 45: "multimeter-led",
    46: "permittivity-capacitor", 47: "flame-color-test", 48: "shampoo-bar", 49: "density-tower",
    50: "metal-ball-bimetal", 51: "specific-heat-equilibrium", 52: "gas-diffusion-state-change", 53: "precipitate-ions",
    54: "hydrogen-pop", 55: "coffee-mix-separation", 56: "molecule-candy-escape", 57: "paper-fish-cellulose",
    58: "agar-cell-size", 59: "photosynthesis-leaf", 60: "nutrient-test", 61: "dna-escape-room",
    62: "mendel-spin-rr", 63: "origin-of-mass", 64: "survive-on-moon", 65: "voyager-golden-record",
    66: "pangea-wegener", 67: "earth-interior-structure", 68: "rocks-minerals", 69: "tea-leaf-paradox",
    70: "diurnal-motion", 71: "creativity-champion-snack", 72: "scientific-consensus-xavier", 73: "reaction-time-money",
    74: "euler-formula", 75: "ai-quickdraw-light",
}

HOME_TRUE = {
    2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 14, 15, 16, 17,
    20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 37, 40, 41,
    42, 43, 49, 51, 52, 55, 57,
    62, 64, 65, 66, 67, 69, 71, 73,
}

# 완성된 실험 번호 → status 'ready' (#01 푸아송 스팟 45분 모션 랩 완성)
READY: set[int] = {1}


def parse_rows() -> list[dict]:
    text = SRC_MD.read_text(encoding="utf-8")
    cat_no, rows = 0, {}
    for line in text.splitlines():
        h = re.match(r"^##\s+(\d)\.", line)
        if h:
            cat_no = int(h.group(1))
            continue
        m = re.match(r"^\|\s*(\d+)\s*\|(.+)\|\s*$", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        num = int(cells[0])
        rows[num] = {"no": num, "cat_no": cat_no, "cells": cells}
    return [rows[i] for i in sorted(rows)]


def build() -> dict:
    rows = parse_rows()
    assert [r["no"] for r in rows] == list(range(1, 76)), "75개 번호가 빠짐없이 1~75여야 합니다"
    cat_by_no = {c["no"]: c for c in CATEGORIES}
    exps = []
    for r in rows:
        n = r["no"]
        _, title, source, target_txt, motion, _check = r["cells"]
        targets = []
        for word in [w.strip() for w in re.split(r"[·,]", target_txt)]:
            k = TARGET_WORD.get(word)
            if k and k not in targets:
                targets.append(k)
        assert targets, f"#{n} 추천 대상 파싱 실패: {target_txt}"
        cat = cat_by_no[r["cat_no"]]
        slug = SLUGS[n]
        exps.append({
            "id": f"{n:02d}",
            "number": n,
            "title": title,
            "category": cat["key"],
            "source": source,
            "targets": targets,
            "homeReady": n in HOME_TRUE,
            "motionPoint": motion,
            "status": "ready" if n in READY else "pending",
            "url": f"labs/{n:02d}-{slug}/index.html",
        })
    return {"experiments": exps}


def counts(exps, key):
    out = {}
    for e in exps:
        out[e[key]] = out.get(e[key], 0) + 1
    return out


def main():
    data = build()
    exps = data["experiments"]
    cat_counts = counts(exps, "category")
    tgt_counts = {}
    for e in exps:
        for t in e["targets"]:
            tgt_counts[t] = tgt_counts.get(t, 0) + 1

    assert cat_counts == {"light": 19, "force": 22, "matter": 16, "bio": 18}, cat_counts
    slugs = [e["url"] for e in exps]
    assert len(set(slugs)) == 75

    payload = {
        "meta": {
            "title": "재국 님 실험 덱 (Lab Deck)",
            "short": "실험 덱",
            "tagline": "노션에 쌓인 75종 과학 실험을 수업·영재·연수·강의, 4개 무대에서 바로 꺼내 쓰는 런처",
            "total": 75,
            "copyright": "© 2026 P·J/K 과학 박재국 · All rights reserved.",
            "updated": "2026-12-20",
            "sourceList": "downloads/노션-과학실험-HTML-제작-목록표.md",
        },
        "categories": CATEGORIES,
        "modes": MODES,
        "standardPages": STANDARD_PAGES,
        "counts": {
            "categories": cat_counts,
            "targets": tgt_counts,
            "homeReady": sum(1 for e in exps if e["homeReady"]),
            "pending": sum(1 for e in exps if e["status"] == "pending"),
            "ready": sum(1 for e in exps if e["status"] == "ready"),
        },
        "experiments": exps,
    }
    body = json.dumps(payload, ensure_ascii=False, indent=2)
    js = (
        "/*! 재국 님 실험 덱 (Lab Deck) — 75종 메타데이터\n"
        " *  생성: tools/build_data.py ← downloads/노션-과학실험-HTML-제작-목록표.md\n"
        " *  실험을 완성하면 해당 항목의 status 를 'ready' 로 바꾼다.\n"
        " */\n"
        "window.LAB_DECK = " + body + ";\n"
    )
    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    OUT_JS.write_text(js, encoding="utf-8")
    print(f"wrote {OUT_JS} ({len(js):,} bytes)")
    print("categories:", cat_counts)
    print("targets:", tgt_counts)
    print("homeReady:", payload["counts"]["homeReady"])


if __name__ == "__main__":
    main()
