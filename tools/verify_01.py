#!/usr/bin/env python3
"""#01 푸아송 스팟 45분 모션 랩 검수 (Playwright).

- 390x740(모바일 터치) · 1024x768(태블릿 가로) · 1280x800(데스크톱)
- 11페이지 × 4모드 전수 레이아웃 감사(가로 넘침 · 글자 넘침 · 글자 겹침 · 콘솔 에러 0건)
- 상호작용: 4모드 스위치, 목차, 예상(3지선다 → 결과 확인), 실험실↔집 탭,
  시뮬레이션(슬라이더 · 파장 · 입자/파동 전환 · 캔버스 드래그), 회절 모션, 경로차 Δ 모션,
  확인 문제, 미니게임(점수·팝업·타이머), 서술·도전, 정리 3카드, 스와이프/가장자리 탭
- 스크린샷: downloads/lab-deck/01-poisson/   결과: downloads/lab-deck/01-poisson/verify_result.json
실행: LD_LIBRARY_PATH=/workspace/.libs/root/usr/lib/x86_64-linux-gnu PLAYWRIGHT_BROWSERS_PATH=/workspace/pw-browsers python3 work/lab-deck/tools/verify_01.py
"""
from __future__ import annotations

import json
import traceback
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path("/workspace")
OUT = ROOT / "downloads/lab-deck/01-poisson"
OUT.mkdir(parents=True, exist_ok=True)
PAGE = (ROOT / "work/lab-deck/labs/01-poisson-spot/index.html").as_uri()

VIEWPORTS = {
    "390": {"width": 390, "height": 740, "mobile": True},
    "1024": {"width": 1024, "height": 768, "mobile": False},
    "1280": {"width": 1280, "height": 800, "mobile": False},
}

AUDIT_JS = r"""
() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const slide = document.querySelector('.ld-slide.is-active');
  const bad = [], spilly = [];
  if (!slide) return {vw, vh, bad: [{noSlide: true}], badCount: 1, spilly: [], spillyCount: 0};
  const inXScroll = (el) => {
    for (let n = el.parentElement; n && n !== document.body; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.overflowX === 'auto' || s.overflowX === 'scroll') return true;
    }
    return false;
  };
  for (const el of slide.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    if (inXScroll(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    if (r.right > vw + 1.5 || r.left < -1.5) {
      bad.push({tag: el.tagName, cls: String(el.className || '').slice(0, 48), l: Math.round(r.left), r: Math.round(r.right)});
    }
    if (cs.display !== 'inline' && cs.overflowX === 'visible' && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2.5) {
      const txt = (el.textContent || '').trim();
      if (txt.length && !el.querySelector('canvas,svg') && !el.closest('svg')) spilly.push({tag: el.tagName, cls: String(el.className || '').slice(0, 48), cw: el.clientWidth, sw: el.scrollWidth});
    }
  }
  const overlap = [];
  for (const sel of ['.ld-cards .ld-card', '.pred-opt', '.q-opt', '.p7-btn', '.seg button', '.step4', '.item']) {
    const items = [...slide.querySelectorAll(sel)].map(e => ({e, r: e.getBoundingClientRect()})).filter(o => o.r.width > 0);
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const a = items[i].r, b = items[j].r;
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 1.5 && oy > 1.5) overlap.push({sel, i, j, ox: Math.round(ox), oy: Math.round(oy)});
    }
  }
  // 글자 겹침: 현재 슬라이드에서 직접 텍스트를 가진 요소끼리 bounding box 가 겹치는지
  const leaves = [];
  for (const el of slide.querySelectorAll('*')) {
    if (el.closest('svg')) continue;
    if (['CANVAS', 'SCRIPT', 'STYLE'].includes(el.tagName)) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    let hasText = false;
    for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim().length > 0) { hasText = true; break; }
    if (!hasText) continue;
    let rects = [];
    if (cs.display === 'inline') {
      for (const q of el.getClientRects()) if (q.width >= 2 && q.height >= 2) rects.push(q);
    } else {
      const r = el.getBoundingClientRect();
      if (r.width >= 2 && r.height >= 2) rects.push(r);
    }
    if (rects.length) leaves.push({el, rects});
  }
  const textOverlap = [];
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    const a = leaves[i], b = leaves[j];
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    let hit = null;
    for (const ra of a.rects) for (const rb of b.rects) {
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 2 && oy > 2) {
        const minArea = Math.min(ra.width * ra.height, rb.width * rb.height);
        if (ox * oy > 0.25 * minArea) hit = {ox: Math.round(ox), oy: Math.round(oy)};
      }
    }
    if (hit) textOverlap.push({
      a: String(a.el.className || a.el.tagName).slice(0, 40), b: String(b.el.className || b.el.tagName).slice(0, 40),
      ta: (a.el.textContent || '').trim().slice(0, 16), tb: (b.el.textContent || '').trim().slice(0, 16),
      ox: hit.ox, oy: hit.oy
    });
  }
  return {vw, vh, docScrollW: document.documentElement.scrollWidth,
    bad: bad.slice(0, 10), badCount: bad.length,
    spilly: spilly.slice(0, 10), spillyCount: spilly.length,
    overlap: overlap.slice(0, 10), overlapCount: overlap.length,
    textOverlap: textOverlap.slice(0, 8), textOverlapCount: textOverlap.length};
}
"""

CANVAS_JS = r"""
(sel) => {
  const c = document.querySelector(sel); if (!c) return {exists: false};
  if (!c.width || !c.height) return {exists: true, w: 0, h: 0, avg: 0};
  const ctx = c.getContext('2d');
  const d = ctx.getImageData(0, 0, c.width, c.height).data;
  let sum = 0, n = 0, alpha = 0;
  const sx = Math.max(1, Math.floor(c.width / 48)), sy = Math.max(1, Math.floor(c.height / 48));
  for (let y = 0; y < c.height; y += sy) for (let x = 0; x < c.width; x += sx) {
    const i = (y * c.width + x) * 4;
    sum += d[i] + d[i + 1] + d[i + 2]; if (d[i + 3] > 0) alpha++; n++;
  }
  return {exists: true, w: c.width, h: c.height, avg: Math.round(sum / (3 * n)), sampled: n, alpha};
}
"""


def set_range(page, sel, value):
    page.evaluate(
        """({sel, value}) => {
            const el = document.querySelector(sel);
            el.value = String(value);
            el.dispatchEvent(new Event('input', {bubbles: true}));
            el.dispatchEvent(new Event('change', {bubbles: true}));
        }""",
        {"sel": sel, "value": value},
    )
    page.wait_for_timeout(120)


def audit(page):
    return page.evaluate(AUDIT_JS)


def safe_click(page, sel):
    page.evaluate("(sel) => { const el = document.querySelector(sel); if (el) el.scrollIntoView({block: 'center', inline: 'nearest'}); }", sel)
    page.wait_for_timeout(140)
    page.locator(sel).click()


def test_viewport(browser, key, res, errors_all):
    vp = VIEWPORTS[key]
    errs = {"console": [], "page": [], "requestfailed": []}
    errors_all[f"v{key}"] = errs
    ctx = browser.new_context(
        viewport={"width": vp["width"], "height": vp["height"]},
        device_scale_factor=2 if vp["mobile"] else 1,
        is_mobile=vp["mobile"], has_touch=vp["mobile"],
    )
    page = ctx.new_page()
    page.on("console", lambda m: errs["console"].append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs["page"].append(str(e)))
    page.on("requestfailed", lambda r: errs["requestfailed"].append(r.url))
    page.goto(PAGE, wait_until="load")
    page.wait_for_timeout(650)

    r = {}
    r["title"] = page.title()
    r["total"] = page.evaluate("() => window.LabCore.total")
    r["modes"] = page.locator(".ld-mode").count()
    r["modeLabels"] = page.locator(".ld-mode").all_inner_texts()
    r["tocItems"] = page.locator(".ld-toc-list button").count()
    r["slideTitles"] = page.evaluate("() => [...document.querySelectorAll('.ld-slide')].map(s => s.getAttribute('data-title'))")
    r["hasSchoolName"] = "주례중" in page.evaluate("() => document.body.innerText")
    r["dollarInText"] = page.evaluate("() => /\\$/.test(document.body.innerText)")

    def shot(i, name, wait=420):
        page.evaluate("(i) => window.LabCore.go(i)", i)
        page.wait_for_timeout(wait)
        path = OUT / f"v{key}-{name}.png"
        page.screenshot(path=str(path))
        return str(path.relative_to(ROOT))

    # ── 01 표지 ──────────────────────────────────────────────
    r["shot_cover"] = shot(0, "01-cover", 700)
    r["coverCanvas"] = page.evaluate(CANVAS_JS, "#coverCanvas")
    r["coverAudit"] = audit(page)

    # ── 02 도입 ──────────────────────────────────────────────
    r["shot_intro"] = shot(1, "02-intro")
    r["storyCards"] = page.locator(".story").count()
    r["storySvgs"] = page.locator(".story-art svg").count()
    r["introAudit"] = audit(page)
    page.click('.ld-mode[data-mode="genius"]'); page.wait_for_timeout(150)
    r["intro_genius_visible"] = page.locator('.ld-slide.is-active [data-modes="genius"]').first.is_visible()
    r["intro_genius_class_hidden"] = page.locator('.ld-slide.is-active [data-modes="class"]').first.is_hidden()
    r["introModeAudit"] = audit(page)
    page.click('.ld-mode[data-mode="class"]'); page.wait_for_timeout(120)

    # ── 03 예상 ──────────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(2)"); page.wait_for_timeout(380)
    r["predict_hidden_before"] = page.locator("#predAns").is_hidden()
    r["predict_canvas_hidden"] = page.locator("#predCanvas").is_hidden()
    page.click("#predRevealBtn"); page.wait_for_timeout(180)
    r["predict_blocked_without_choice"] = page.locator("#predAns").is_hidden()
    r["predict_hint_shown"] = page.locator("#predHint").evaluate("el => el.classList.contains('show')")
    page.click('.pred-opt[data-pred="3"]'); page.wait_for_timeout(120)
    r["predict_opt_pressed"] = page.locator('.pred-opt[data-pred="3"]').get_attribute("aria-pressed")
    page.click("#predRevealBtn"); page.wait_for_timeout(900)
    r["predict_revealed"] = page.locator("#predAns").is_visible()
    r["predict_fb"] = page.locator("#predFb").inner_text()
    r["predict_canvas"] = page.evaluate(CANVAS_JS, "#predCanvas")
    r["shot_predict"] = OUT.joinpath(f"v{key}-03-predict-revealed.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-03-predict-revealed.png"))
    page.evaluate("() => { const s=document.querySelector('.ld-slide.is-active'); s.scrollTop = s.scrollHeight; }")
    page.wait_for_timeout(200)
    r["predictAudit_bottom"] = audit(page)
    page.evaluate("() => { const s=document.querySelector('.ld-slide.is-active'); s.scrollTop = 0; }")

    # ── 04 실제 실험 ─────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(3)"); page.wait_for_timeout(420)
    r["exp_lab_visible"] = page.locator("#paneLab").is_visible()
    r["exp_svg_texts"] = page.locator("#paneLab svg text").count()
    r["shot_exp_lab"] = OUT.joinpath(f"v{key}-04-experiment-lab.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-04-experiment-lab.png"))
    r["expAudit_top"] = audit(page)
    page.click('[data-exp-tab="home"]'); page.wait_for_timeout(320)
    r["exp_home_visible"] = page.locator("#paneHome").is_visible()
    r["exp_lab_hidden"] = page.locator("#paneLab").is_hidden()
    r["exp_home_items"] = page.locator("#paneHome .item").count()
    r["shot_exp_home"] = OUT.joinpath(f"v{key}-04-experiment-home.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-04-experiment-home.png"))
    r["expAudit_home"] = audit(page)
    page.evaluate("() => { const s=document.querySelector('.ld-slide.is-active'); s.scrollTop = s.scrollHeight; }")
    page.wait_for_timeout(200)
    r["expAudit_home_bottom"] = audit(page)
    page.evaluate("() => { const s=document.querySelector('.ld-slide.is-active'); s.scrollTop = 0; }")
    page.click('[data-exp-tab="lab"]'); page.wait_for_timeout(200)

    # ── 05 시뮬레이션 ────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(4)"); page.wait_for_timeout(600)
    r["sim_initial"] = {
        "spot": page.locator("#roSpot").inner_text(), "shadow": page.locator("#roShadow").inner_text(),
        "verdict": page.locator("#simVerdict").inner_text(), "formula": page.locator("#simFormula").inner_text(),
    }
    r["sim_bench_px"] = page.evaluate(CANVAS_JS, "#simBench")
    r["sim_face_px"] = page.evaluate(CANVAS_JS, "#simFace")
    r["shot_sim_wave"] = OUT.joinpath(f"v{key}-05-sim-wave.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-05-sim-wave.png"))
    r["simAudit_wave"] = audit(page)

    # 입자설 ↔ 파동 전환
    page.click("#simModeBtn"); page.wait_for_timeout(400)
    r["sim_particle_verdict"] = page.locator("#simVerdict").inner_text()
    r["sim_particle_spot"] = page.locator("#roSpot").inner_text()
    r["sim_particle_chip"] = page.locator("#simFaceChip").inner_text()
    r["sim_face_particle_px"] = page.evaluate(CANVAS_JS, "#simFace")
    r["shot_sim_particle"] = OUT.joinpath(f"v{key}-05-sim-particle.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-05-sim-particle.png"))
    page.click("#simModeBtn"); page.wait_for_timeout(300)
    r["sim_back_wave"] = "파동 실제" in page.locator("#simVerdict").inner_text()

    # 파장 · 슬라이더
    page.click('[data-lam="532"]'); page.wait_for_timeout(200)
    r["sim_green_val"] = page.locator("#vLam").inner_text()
    set_range(page, "#rBall", 2)
    set_range(page, "#rL", 5)
    set_range(page, "#rBeam", 6)
    r["sim_after_sliders"] = {
        "ball": page.locator("#vBall").inner_text(), "L": page.locator("#vL").inner_text(),
        "beam": page.locator("#vBeam").inner_text(), "spot": page.locator("#roSpot").inner_text(),
    }
    r["shot_sim_green"] = OUT.joinpath(f"v{key}-05-sim-green.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-05-sim-green.png"))
    r["sim_face_green_px"] = page.evaluate(CANVAS_JS, "#simFace")

    # 캔버스 드래그: 스크린(거리) · 구슬(크기)
    set_range(page, "#rBall", 4)
    set_range(page, "#rL", 4)
    set_range(page, "#rBeam", 8)
    page.wait_for_timeout(250)
    box = page.locator("#simBench").bounding_box()
    if box:
        axis_y = box["y"] + box["height"] * 0.42
        scr_x = box["x"] + box["width"] * (0.56 + (4 - 2) / 3 * 0.35)
        page.mouse.move(scr_x, axis_y)
        page.mouse.down()
        page.mouse.move(scr_x - box["width"] * 0.12, axis_y, steps=5)
        page.mouse.up()
        page.wait_for_timeout(250)
        r["sim_drag_screen_L"] = page.locator("#vL").inner_text()
        ball_x = box["x"] + box["width"] * 0.44
        before_b = page.locator("#vBall").inner_text()
        page.mouse.move(ball_x + 6, axis_y)
        page.mouse.down()
        page.mouse.move(ball_x, axis_y - box["height"] * 0.16, steps=6)
        page.mouse.up()
        page.wait_for_timeout(250)
        r["sim_drag_ball"] = {"before": before_b, "after": page.locator("#vBall").inner_text()}

    # ── 06 원리 ① 회절 ───────────────────────────────────────
    r["shot_diff"] = shot(5, "06-principle1-diffraction", 650)
    r["diffCanvas"] = page.evaluate(CANVAS_JS, "#diffCanvas")
    r["diff_term"] = page.locator(".term .word").inner_text()
    r["diffAudit"] = audit(page)

    # ── 07 원리 ② 경로차 Δ ──────────────────────────────────
    page.evaluate("() => window.LabCore.go(6)"); page.wait_for_timeout(2300)
    r["p7_center"] = {"delta": page.locator("#p7Delta").inner_text(), "bright": page.locator("#p7Bright").inner_text(), "verdict": page.locator("#p7Verdict").inner_text()}
    r["p7_canvas_center_px"] = page.evaluate(CANVAS_JS, "#pathCanvas")
    r["shot_p7_center"] = OUT.joinpath(f"v{key}-07-principle2-center.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-07-principle2-center.png"))
    r["p7Audit"] = audit(page)
    page.click('.p7-btn[data-target="off"]'); page.wait_for_timeout(2300)
    r["p7_off"] = {"delta": page.locator("#p7Delta").inner_text(), "bright": page.locator("#p7Bright").inner_text(), "verdict": page.locator("#p7Verdict").inner_text()}
    r["p7_canvas_off_px"] = page.evaluate(CANVAS_JS, "#pathCanvas")
    r["shot_p7_off"] = OUT.joinpath(f"v{key}-07-principle2-off.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-07-principle2-off.png"))
    page.click('.p7-btn[data-target="center"]'); page.wait_for_timeout(300)

    # ── 08 확인 문제 ─────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(7)"); page.wait_for_timeout(420)
    r["shot_check_closed"] = OUT.joinpath(f"v{key}-08-check-closed.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-08-check-closed.png"))
    safe_click(page, "#q8RevealBtn"); page.wait_for_timeout(180)
    r["check_blocked_without_choice"] = page.locator("#checkAns").is_hidden()
    page.click('.q-opt[data-q8="2"]'); page.wait_for_timeout(100)
    page.click("#q8RevealBtn"); page.wait_for_timeout(500)
    r["check_revealed"] = page.locator("#checkAns").is_visible()
    r["check_fb"] = page.locator("#q8Fb").inner_text()
    r["check_answer"] = page.locator("#checkAns .big").inner_text()
    r["shot_check"] = OUT.joinpath(f"v{key}-08-check-revealed.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-08-check-revealed.png"))
    r["checkAudit"] = audit(page)

    # ── 09 미니게임 ──────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(8)"); page.wait_for_timeout(550)
    r["game_initial"] = {"score": page.locator("#gScore").inner_text(), "grade": page.locator("#gGrade").inner_text(), "time": page.locator("#gTime").inner_text()}
    r["game_bench_px"] = page.evaluate(CANVAS_JS, "#gameBench")
    r["game_face_px"] = page.evaluate(CANVAS_JS, "#gameFace")
    r["shot_game_initial"] = OUT.joinpath(f"v{key}-09-game-initial.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-09-game-initial.png"))

    # 팝업 확인: 구슬을 바꾸며 팝업이 뜨는지
    set_range(page, "#gBall", 2.0)
    r["game_pop_count"] = page.locator("#gamePops .gpop").count()
    # 최적 조합: 532nm · 빔 3.0mm · 구슬 1.5mm · 거리 3.5m → 이론상 100점
    page.click('[data-glam="532"]'); page.wait_for_timeout(150)
    set_range(page, "#gBeam", 3.0)
    set_range(page, "#gBall", 1.5)
    set_range(page, "#gL", 3.5)
    r["game_optimal"] = {
        "score": page.locator("#gScore").inner_text(), "grade": page.locator("#gGrade").inner_text(),
        "cov": page.locator("#gValCov").inner_text(), "size": page.locator("#gValSize").inner_text(), "bright": page.locator("#gValBright").inner_text(),
        "formula": page.locator("#gFormula").inner_text(),
    }
    r["shot_game_optimal"] = OUT.joinpath(f"v{key}-09-game-optimal.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-09-game-optimal.png"))

    # 시작 → 타이머
    page.click("#gStartBtn"); page.wait_for_timeout(1150)
    r["game_started"] = {
        "time": page.locator("#gTime").inner_text(), "btnDisabled": page.locator("#gStartBtn").is_disabled(),
        "btnText": page.locator("#gStartBtn").inner_text(),
        "barWidth": page.locator("#gBar").evaluate("el => el.style.width"),
    }
    r["gameAudit"] = audit(page)
    page.evaluate("() => { const s=document.querySelector('.ld-slide.is-active'); s.scrollTop = s.scrollHeight; }")
    page.wait_for_timeout(180)
    r["gameAudit_bottom"] = audit(page)
    page.evaluate("() => { const s=document.querySelector('.ld-slide.is-active'); s.scrollTop = 0; }")

    # ── 10 서술·도전 ─────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(9)"); page.wait_for_timeout(450)
    r["write_visible"] = page.locator("#writeBox").is_visible()
    page.fill("#writeBox", "빛은 파동이라 가장자리에서 휘고, 정중앙에서 경로차가 0이라 보강간섭한다.")
    page.wait_for_timeout(120)
    r["write_saved"] = page.evaluate("() => localStorage.getItem('lab01.write')")
    safe_click(page, '[data-reveal="#ans10a"]'); page.wait_for_timeout(300)
    r["challenge_revealed"] = page.locator("#ans10a").is_visible()
    r["challengeAudit"] = audit(page)
    r["shot_challenge"] = OUT.joinpath(f"v{key}-10-challenge.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-10-challenge.png"))
    page.click('.ld-mode[data-mode="genius"]'); page.wait_for_timeout(200)
    r["challenge_genius_visible"] = page.locator('.ld-slide.is-active [data-modes="genius"]').first.is_visible()
    r["challenge_genius_audit"] = audit(page)
    r["shot_challenge_genius"] = OUT.joinpath(f"v{key}-10-challenge-genius.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-10-challenge-genius.png"))
    page.click('.ld-mode[data-mode="training"]'); page.wait_for_timeout(200)
    r["challenge_training_audit"] = audit(page)
    page.click('.ld-mode[data-mode="lecture"]'); page.wait_for_timeout(200)
    r["challenge_lecture_audit"] = audit(page)
    page.click('.ld-mode[data-mode="class"]'); page.wait_for_timeout(150)

    # ── 11 정리 3카드 ────────────────────────────────────────
    page.evaluate("() => window.LabCore.go(10)"); page.wait_for_timeout(450)
    r["end_state0"] = page.evaluate("""() => ({
        cards: [...document.querySelectorAll('.ld-card')].map(c => c.className.replace('ld-card','').trim()),
        curious: document.querySelector('.ld-curious').className.replace('ld-curious','').trim()
    })""")
    r["shot_end_closed"] = OUT.joinpath(f"v{key}-11-end-closed.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-11-end-closed.png"))
    seq = []
    for i in range(4):
        page.keyboard.press("ArrowRight"); page.wait_for_timeout(220)
        seq.append(page.evaluate("""() => ({
            opened: document.querySelectorAll('.ld-card.is-open').length,
            curiousOpen: document.querySelector('.ld-curious').classList.contains('is-open'),
            curiousNext: document.querySelector('.ld-curious').classList.contains('is-next'),
            nextDisabled: document.querySelector('.ld-next').disabled
        })"""))
    r["end_seq"] = seq
    r["end_next_disabled"] = page.locator(".ld-next").is_disabled()
    r["end_foot"] = page.locator(".end-foot").inner_text()
    r["shot_end_open"] = OUT.joinpath(f"v{key}-11-end-open.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-11-end-open.png"))
    r["endAudit"] = audit(page)
    r["end_nextline"] = page.locator(".ld-curious-body").inner_text()

    # ── 목차 ─────────────────────────────────────────────────
    page.click(".ld-tocbtn"); page.wait_for_timeout(320)
    r["toc_open"] = page.evaluate("() => document.querySelector('.ld-toc').classList.contains('open')")
    r["shot_toc"] = OUT.joinpath(f"v{key}-toc.png").relative_to(ROOT).as_posix()
    page.screenshot(path=str(OUT / f"v{key}-toc.png"))
    page.click('.ld-toc-list button[data-go="4"]'); page.wait_for_timeout(350)
    r["toc_jump_index"] = page.evaluate("() => window.LabCore.index")
    r["toc_closed"] = page.evaluate("() => !document.querySelector('.ld-toc').classList.contains('open')")

    # ── 11페이지 × 4모드 전수 감사 ──────────────────────────
    audits = []
    for mode in ["class", "genius", "training", "lecture"]:
        page.click(f'.ld-mode[data-mode="{mode}"]'); page.wait_for_timeout(120)
        for i in range(11):
            page.evaluate("(i) => window.LabCore.go(i)", i); page.wait_for_timeout(90)
            a = audit(page)
            mode_blocks = page.evaluate("""() => {
                const s = document.querySelector('.ld-slide.is-active');
                const all = [...s.querySelectorAll('[data-modes]')];
                const vis = all.filter(e => { const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden'; });
                return {all: all.length, visible: vis.length};
            }""")
            audits.append({
                "mode": mode, "i": i, "bad": a["badCount"], "spilly": a["spillyCount"], "overlap": a["overlapCount"],
                "textOverlap": a["textOverlapCount"], "docW": a.get("docScrollW", 0), "vw": a.get("vw", 0),
                "badItems": a["bad"][:3], "spillyItems": a["spilly"][:2], "textOverlapItems": a["textOverlap"][:2],
                "modeBlocks": mode_blocks,
            })
    r["mode_audits"] = audits
    r["mode_audits_clean"] = all(
        a["bad"] == 0 and a["spilly"] == 0 and a["overlap"] == 0 and a["textOverlap"] == 0 and a["docW"] <= a["vw"] + 1
        for a in audits
    )
    r["mode_blocks_ok"] = all(a["modeBlocks"]["all"] == 0 or a["modeBlocks"]["visible"] >= 1 for a in audits)

    # ── 모바일 스와이프 · 가장자리 탭 ────────────────────────
    if vp["mobile"]:
        page.click('.ld-mode[data-mode="class"]'); page.wait_for_timeout(100)
        page.evaluate("() => window.LabCore.go(0)"); page.wait_for_timeout(200)
        cdp = ctx.new_cdp_session(page)

        def swipe(x1, x2, y=420):
            cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x1, "y": y}]})
            for k in range(1, 6):
                x = x1 + (x2 - x1) * k / 5
                cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y}]})
                page.wait_for_timeout(12)
            cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            page.wait_for_timeout(220)

        swipe(330, 60)
        r["swipe_next"] = page.evaluate("() => window.LabCore.index")
        swipe(60, 330)
        r["swipe_prev"] = page.evaluate("() => window.LabCore.index")
        page.evaluate("() => window.LabCore.go(0)"); page.wait_for_timeout(120)
        page.touchscreen.tap(372, 420); page.wait_for_timeout(240)
        r["edge_tap_right"] = page.evaluate("() => window.LabCore.index")
    ctx.close()
    res[f"v{key}"] = r


def test_game_end_clock(browser, res, errors_all):
    """별도 페이지에서 시계를 앞당겨 1분 종료 오버레이 · 최고 기록 저장까지 확인."""
    errs = {"console": [], "page": []}
    errors_all["clock"] = errs
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    page.on("console", lambda m: errs["console"].append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs["page"].append(str(e)))
    page.clock.install()
    page.goto(PAGE, wait_until="load")
    page.wait_for_timeout(650)
    page.evaluate("() => window.LabCore.go(8)")
    page.wait_for_timeout(450)
    page.click('[data-glam="532"]'); page.wait_for_timeout(120)
    set_range(page, "#gBeam", 3.0)
    set_range(page, "#gBall", 1.5)
    set_range(page, "#gL", 3.5)
    page.click("#gStartBtn"); page.wait_for_timeout(200)
    r = {"score_before_end": page.locator("#gScore").inner_text()}
    page.clock.fast_forward(61000)
    page.clock.run_for(600)
    page.wait_for_timeout(250)
    r["overlay_visible"] = page.locator("#gOver").is_visible()
    r["ov_score"] = page.locator("#gOvScore").inner_text() if r["overlay_visible"] else None
    r["ov_grade"] = page.locator("#gOvGrade").inner_text() if r["overlay_visible"] else None
    r["ov_note"] = page.locator("#gOvNote").inner_text() if r["overlay_visible"] else None
    r["best_text"] = page.locator("#gBest").inner_text()
    r["localStorage_best"] = page.evaluate("() => localStorage.getItem('lab01.best')")
    r["time_text"] = page.locator("#gTime").inner_text()
    path = OUT / "v1280-09-game-finished.png"
    if r["overlay_visible"]:
        page.screenshot(path=str(path))
        r["shot"] = str(path.relative_to(ROOT))
    res["clock"] = r
    ctx.close()


def main():
    res = {}
    errors_all = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for key in ["390", "1024", "1280"]:
            try:
                test_viewport(browser, key, res, errors_all)
            except Exception:
                res[f"v{key}"] = {"error": traceback.format_exc()[-2000:]}
        try:
            test_game_end_clock(browser, res, errors_all)
        except Exception:
            res["clock"] = {"error": traceback.format_exc()[-2000:]}
        browser.close()

    res["errors"] = errors_all
    res["errors_clean"] = all(not e.get("console") and not e.get("page") and not e.get("requestfailed") for e in errors_all.values())

    checks = {}

    def add(name, ok):
        checks[name] = bool(ok)

    for key in ["390", "1024", "1280"]:
        r = res.get(f"v{key}", {})
        if "error" in r:
            checks[f"v{key}"] = "EXCEPTION"
            continue
        add(f"v{key}: 11 slides · 4 modes · 11 toc", r.get("total") == 11 and r.get("modes") == 4 and r.get("tocItems") == 11)
        add(f"v{key}: titles", r.get("slideTitles") == ["표지", "도입", "예상", "실제 실험", "시뮬레이션", "원리 ①", "원리 ②", "확인 문제", "미니게임", "서술·도전", "정리 3카드"])
        add(f"v{key}: no school name · no $", not r.get("hasSchoolName") and not r.get("dollarInText"))
        add(f"v{key}: cover canvas drawn", r.get("coverCanvas", {}).get("exists") and r.get("coverCanvas", {}).get("avg", 0) > 5)
        add(f"v{key}: intro 3 stories + svg + mode", r.get("storyCards") == 3 and r.get("storySvgs") == 3 and r.get("intro_genius_visible") and r.get("intro_genius_class_hidden"))
        add(f"v{key}: predict hidden→blocked→revealed", r.get("predict_hidden_before") and r.get("predict_blocked_without_choice") and r.get("predict_hint_shown") and r.get("predict_revealed") and "정답" in (r.get("predict_fb") or "") and r.get("predict_canvas", {}).get("avg", 0) > 15)
        add(f"v{key}: experiment tabs", r.get("exp_lab_visible") and r.get("exp_home_visible") and r.get("exp_lab_hidden") and r.get("exp_svg_texts", 0) >= 7 and r.get("exp_home_items", 0) >= 6)
        add(f"v{key}: sim initial/particle/wave", "파동 실제" in (r.get("sim_initial", {}).get("verdict") or "") and "입자설" in (r.get("sim_particle_verdict") or "") and r.get("sim_particle_spot") == "없음" and r.get("sim_back_wave") and r.get("sim_bench_px", {}).get("avg", 0) > 5 and r.get("sim_face_px", {}).get("avg", 0) > 10)
        add(f"v{key}: sim sliders + λ + drag", r.get("sim_green_val") == "532 nm 초록" and r.get("sim_after_sliders", {}).get("spot", "").startswith("3.") and r.get("sim_drag_screen_L") not in (None, "4.0 m") and r.get("sim_drag_ball", {}).get("after") != r.get("sim_drag_ball", {}).get("before") and r.get("sim_face_green_px", {}).get("avg", 0) > 10)
        add(f"v{key}: principle1 diffraction canvas", r.get("diffCanvas", {}).get("avg", 0) > 5 and r.get("diff_term") == "회절")
        add(f"v{key}: principle2 center vs off", "0" in (r.get("p7_center", {}).get("delta") or "") and "λ" in (r.get("p7_off", {}).get("delta") or "") and "상쇄" in (r.get("p7_off", {}).get("verdict") or "") and int((r.get("p7_center", {}).get("bright") or "0").replace("%", "")) > int((r.get("p7_off", {}).get("bright") or "0").replace("%", "")) and r.get("p7_canvas_center_px", {}).get("avg", 0) > 5)
        add(f"v{key}: check question blocked→revealed", r.get("check_blocked_without_choice") and r.get("check_revealed") and "사라" in (r.get("check_answer") or "") and "정답" in (r.get("check_fb") or ""))
        add(f"v{key}: game pops·optimal 100·timer", r.get("game_pop_count", 0) >= 1 and r.get("game_optimal", {}).get("score") == "100" and "완벽" in (r.get("game_optimal", {}).get("grade") or "") and r.get("game_started", {}).get("btnDisabled") and float(r.get("game_started", {}).get("time", "60")) < 60 and r.get("game_bench_px", {}).get("avg", 0) > 5 and r.get("game_face_px", {}).get("avg", 0) > 10)
        add(f"v{key}: challenge text + reveal + modes", r.get("write_saved", "").startswith("빛은 파동이라") and r.get("challenge_revealed") and r.get("challenge_genius_visible"))
        seq = r.get("end_seq", [])
        add(f"v{key}: endcards 1→2→3→curious + copyright", len(seq) == 4 and seq[0]["opened"] == 1 and seq[1]["opened"] == 2 and seq[2]["opened"] == 3 and seq[3]["curiousOpen"] and r.get("end_next_disabled") and "P·J/K 과학 박재국" in (r.get("end_foot") or "") and "#02" in (r.get("end_nextline") or ""))
        add(f"v{key}: toc open/jump", r.get("toc_open") and r.get("toc_jump_index") == 4 and r.get("toc_closed"))
        add(f"v{key}: 11×4 layout audits clean", r.get("mode_audits_clean"))
        add(f"v{key}: every page has mode blocks", r.get("mode_blocks_ok"))
        for k in ["coverAudit", "introAudit", "predictAudit_bottom", "expAudit_top", "expAudit_home", "expAudit_home_bottom", "simAudit_wave", "diffAudit", "p7Audit", "checkAudit", "gameAudit", "gameAudit_bottom", "challengeAudit", "endAudit"]:
            a = r.get(k, {})
            add(f"v{key}: audit {k}", a.get("badCount") == 0 and a.get("spillyCount") == 0 and a.get("overlapCount") == 0 and a.get("textOverlapCount") == 0)
        if key == "390":
            add(f"v{key}: touch swipe + edge tap", r.get("swipe_next") == 1 and r.get("swipe_prev") == 0 and r.get("edge_tap_right") == 1)
    c = res.get("clock", {})
    add("clock: game end overlay + best saved", c.get("overlay_visible") and c.get("ov_score") == "100점" and "완벽" in (c.get("ov_grade") or "") and c.get("localStorage_best") == "100")

    res["summary"] = {"errors_clean": res["errors_clean"], "checks": checks}
    (OUT / "verify_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    failed = [k for k, v in checks.items() if v is not True]
    print(json.dumps({"errors_clean": res["errors_clean"], "passed": sum(1 for v in checks.values() if v is True), "failed": len(failed)}, ensure_ascii=False))
    if failed:
        print("FAILED:", json.dumps(failed, ensure_ascii=False, indent=1))
    for k, v in res.items():
        if isinstance(v, dict) and "error" in v:
            print("EXC", k, v["error"][:800])
    damp = {k: v for k, v in res["errors"].items() if any(v.values())}
    print("errors:", json.dumps(damp, ensure_ascii=False)[:1500])
    return 0 if not failed and res["errors_clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
