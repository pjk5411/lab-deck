#!/usr/bin/env python3
"""실험 덱 검수: 허브 런처 · 표준 11페이지 템플릿 · 피클 미니앱 단일 파일.

- 390x740(모바일 터치), 1024x768(태블릿 가로), 1280x800(데스크톱)
- 글자 넘침/겹침, 콘솔 에러, 상호작용(필터·검색·랜덤픽·모달·4모드·목차·정리 3카드·스와이프) 확인
- 스크린샷: downloads/lab-deck/   결과: downloads/lab-deck/verify_result.json
"""
from __future__ import annotations

import json
import traceback
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path("/workspace")
OUT = ROOT / "downloads/lab-deck"
OUT.mkdir(parents=True, exist_ok=True)

HUB = (ROOT / "work/lab-deck/index.html").as_uri()
TPL = (ROOT / "work/lab-deck/labs/_template/index.html").as_uri()
MINI = (ROOT / "mini-apps/lab-deck/index.html").as_uri()

VIEWPORTS = {
    "390": {"width": 390, "height": 740, "mobile": True},
    "1024": {"width": 1024, "height": 768, "mobile": False},
    "1280": {"width": 1280, "height": 800, "mobile": False},
}

AUDIT_JS = r"""
() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const bad = [], spilly = [];
  const inXScroll = (el) => {
    for (let n = el.parentElement; n && n !== document.body; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.overflowX === 'auto' || s.overflowX === 'scroll') return true;
    }
    return false;
  };
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    if (inXScroll(el)) continue;  // 가로 스크롤 줄 안의 칩은 화면 밖에 있는 게 정상
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    if (r.right > vw + 1.5 || r.left < -1.5) {
      bad.push({tag: el.tagName, cls: String(el.className || '').slice(0, 48), l: Math.round(r.left), r: Math.round(r.right)});
    }
    if (cs.display !== 'inline' && cs.overflowX === 'visible' && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2.5) {
      const txt = (el.textContent || '').trim();
      if (txt.length && !el.querySelector('canvas,svg')) spilly.push({tag: el.tagName, cls: String(el.className || '').slice(0, 48), cw: el.clientWidth, sw: el.scrollWidth});
    }
  }
  const overlap = [];
  for (const sel of ['#grid .ecard', '#cats .cat', '#targets .tchip', '.ld-cards .ld-card', '.ld-toc-list button', '.ld-modes .ld-mode']) {
    const items = [...document.querySelectorAll(sel)].map(e => e.getBoundingClientRect()).filter(r => r.width > 0);
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const a = items[i], b = items[j];
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 1.5 && oy > 1.5) overlap.push({sel, i, j, ox: Math.round(ox), oy: Math.round(oy)});
    }
  }
  const spills = [];
  document.querySelectorAll('#grid .ecard').forEach((c, i) => {
    const cr = c.getBoundingClientRect();
    c.querySelectorAll('.ec-no,.ec-cat,.ec-status,.ec-title,.ec-motion,.badge').forEach(t => {
      const tr = t.getBoundingClientRect();
      if (tr.width > 0 && (tr.right > cr.right + 1.5 || tr.left < cr.left - 1.5)) spills.push({i, cls: t.className, tr: Math.round(tr.right), cr: Math.round(cr.right)});
    });
  });
  return {vw, vh, docScrollW: document.documentElement.scrollWidth, bad: bad.slice(0, 12), badCount: bad.length,
          spilly: spilly.slice(0, 12), spillyCount: spilly.length, overlap: overlap.slice(0, 10), overlapCount: overlap.length,
          spills: spills.slice(0, 10), spillsCount: spills.length};
}
"""


def new_page(browser, key, errors):
    vp = VIEWPORTS[key]
    ctx = browser.new_context(
        viewport={"width": vp["width"], "height": vp["height"]},
        device_scale_factor=2 if vp["mobile"] else 1,
        is_mobile=vp["mobile"],
        has_touch=vp["mobile"],
    )
    page = ctx.new_page()
    page.on("console", lambda m: errors["console"].append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors["page"].append(str(e)))
    page.on("requestfailed", lambda r: errors["requestfailed"].append(r.url))
    return ctx, page


def expect_count(exps, cat=None, target=None, home=False, q=""):
    total = 0
    q = q.strip().lower()
    labels = {"light": "빛·양자", "force": "힘·유체", "matter": "전기·물질", "bio": "생명·우주·융합"}
    for e in exps:
        if cat and cat != "all" and e["category"] != cat:
            continue
        if target and target != "all" and target not in e["targets"]:
            continue
        if home and not e["homeReady"]:
            continue
        if q:
            hay = " ".join([e["id"], str(e["number"]), e["title"], e["motionPoint"], e["source"], labels[e["category"]]]).lower()
            if q not in hay:
                continue
        total += 1
    return total


def test_hub(browser, key, res, errors_all):
    errs = {"console": [], "page": [], "requestfailed": []}
    errors_all[f"hub-{key}"] = errs
    ctx, page = new_page(browser, key, errs)
    page.goto(HUB, wait_until="load")
    page.wait_for_timeout(450)
    r = {}
    D = page.evaluate("() => window.LAB_DECK")
    exps = D["experiments"]

    r["title"] = page.title()
    r["cards"] = page.locator("#grid .ecard").count()
    r["pendingBadges"] = page.locator("#grid .ec-status.pending").count()
    r["audit_initial"] = page.evaluate(AUDIT_JS)
    r["footer"] = page.locator("#copyLine").inner_text()
    r["hasSchoolName"] = "주례중" in page.evaluate("() => document.body.innerText")
    r["first_card_visible_px"] = page.evaluate("() => { const c = document.querySelector('#grid .ecard'); if(!c) return 0; const r = c.getBoundingClientRect(); return Math.round(window.innerHeight - r.top); }")
    page.screenshot(path=str(OUT / f"hub-{key}.png"))

    # category tabs labels
    r["catTabs"] = page.locator("#cats .cat").all_inner_texts()
    r["targetChips"] = page.locator("#targets .tchip").all_inner_texts()

    # helper for UI count
    def ui_count():
        return page.locator("#grid .ecard").count()

    seq = []
    page.click('#cats .cat[data-cat="light"]'); seq.append(("cat=light", ui_count(), expect_count(exps, cat="light")))
    page.click('#targets .tchip[data-target="genius"]'); seq.append(("light+genius", ui_count(), expect_count(exps, cat="light", target="genius")))
    page.click("#homeToggle"); seq.append(("+home", ui_count(), expect_count(exps, cat="light", target="genius", home=True)))
    page.fill("#q", "레이저"); page.wait_for_timeout(120); seq.append(("+q=레이저", ui_count(), expect_count(exps, cat="light", target="genius", home=True, q="레이저")))
    if key == "1280":
        page.screenshot(path=str(OUT / f"hub-{key}-filtered.png"))
    page.click("#resetBtn"); seq.append(("reset", ui_count(), 75))
    page.fill("#q", "zzz없는키워드"); page.wait_for_timeout(120); seq.append(("empty", ui_count(), 0))
    r["emptyVisible"] = page.locator("#empty").is_visible()
    if key == "390":
        page.screenshot(path=str(OUT / f"hub-{key}-empty.png"))
    page.click("#emptyReset"); seq.append(("empty reset", ui_count(), 75))
    page.fill("#q", ""); page.wait_for_timeout(80)
    r["filter_seq"] = [{"step": s, "ui": u, "expect": e, "ok": u == e} for s, u, e in seq]
    r["filter_ok"] = all(x["ok"] for x in r["filter_seq"])

    # search sanity: '레이저' must not drag in every light experiment
    page.fill("#q", "레이저"); page.wait_for_timeout(120)
    r["search_레이저"] = {"count": ui_count(), "expect": expect_count(exps, q="레이저")}
    page.fill("#q", ""); page.wait_for_timeout(80)

    # ── random pick within filter ──
    page.click('#cats .cat[data-cat="force"]')
    page.wait_for_timeout(120)
    force_titles = {e["title"] for e in exps if e["category"] == "force"}
    page.click("#randomTop"); page.wait_for_timeout(320)
    r["pick_modal_visible"] = page.locator("#modal").is_visible()
    t1 = page.locator("#mTitle").inner_text()
    r["pick_in_filter"] = t1 in force_titles
    r["pick_kicker"] = page.locator(".mkicker").inner_text()
    r["pick_reroll_exists"] = page.locator("#rerollBtn").count() == 1
    r["pick_audit"] = page.evaluate(AUDIT_JS)
    page.screenshot(path=str(OUT / f"pick-{key}.png"))
    seen = {t1}
    for _ in range(3):
        page.click("#rerollBtn"); page.wait_for_timeout(200)
        seen.add(page.locator("#mTitle").inner_text())
    r["pick_reroll_titles_in_filter"] = all(t in force_titles for t in seen)
    page.keyboard.press("Escape"); page.wait_for_timeout(200)
    r["esc_closes_modal"] = not page.locator("#modal").is_visible()

    # ── card detail modal ──
    page.click("#resetBtn"); page.wait_for_timeout(120)
    r["ready_card"] = page.evaluate("""() => { const c = document.querySelector('#grid .ecard[data-id="01"]'); return c ? {tag: c.tagName, href: c.getAttribute('href'), hasRun: (c.textContent || '').includes('실행')} : null; }""")
    page.click('#grid .ecard[data-id="02"]'); page.wait_for_timeout(320)
    r["detail_visible"] = page.locator("#modal").is_visible()
    r["detail_steps"] = page.locator("#mBody .steps li").count()
    r["detail_modes"] = page.locator("#mBody .mmode").count()
    r["detail_modes_on"] = page.locator("#mBody .mmode.is-on").count()
    body_text = page.locator("#mBody").inner_text()
    r["detail_has_source"] = "교사 연수" in body_text
    r["detail_has_path"] = "labs/02-laser-hair-single-slit/index.html" in body_text
    r["detail_has_cta"] = page.locator("#copyReq").count() == 1
    r["detail_no_placeholder"] = ("__MINI_PROMPT__" not in body_text) and ("MINI_PROMPT" not in body_text) and page.locator('#mBody a[href^="prompt:"]').count() == 0
    r["req_text"] = page.locator("#reqText").inner_text() if page.locator("#reqText").count() else ""
    r["req_text_selectable"] = page.evaluate("() => { const el = document.querySelector('#reqText'); return el ? getComputedStyle(el).userSelect : null; }")
    r["detail_sheet_rect"] = page.evaluate("""() => { const r = document.querySelector('#sheet').getBoundingClientRect(); return {t: Math.round(r.top), b: Math.round(r.bottom), h: Math.round(r.height), vh: window.innerHeight}; }""")
    r["detail_audit_top"] = page.evaluate(AUDIT_JS)
    page.screenshot(path=str(OUT / f"modal-{key}-top.png"))
    page.evaluate("document.querySelector('#mBody').scrollTop = 99999")
    page.wait_for_timeout(200)
    r["detail_audit_bottom"] = page.evaluate(AUDIT_JS)
    page.screenshot(path=str(OUT / f"modal-{key}-bottom.png"))
    page.click("#copyReq"); page.wait_for_timeout(350)
    r["copy_toast"] = page.locator("#toast").inner_text()
    r["copy_toast_shown"] = page.locator("#toast").evaluate("el => el.classList.contains('show')")
    page.click("#mClose"); page.wait_for_timeout(220)
    r["close_btn_works"] = not page.locator("#modal").is_visible()

    # data spot checks
    r["data_ok"] = (
        len(exps) == 75
        and [e["number"] for e in exps] == list(range(1, 76))
        and all(e.get("title") and e.get("motionPoint") and e.get("source") and e.get("url") and e.get("targets") and e.get("status") in ("pending", "ready") for e in exps)
        and D["counts"]["ready"] == 1 and D["counts"]["pending"] == 74
        and next(e for e in exps if e["id"] == "01")["status"] == "ready"
        and D["counts"]["categories"] == {"light": 19, "force": 22, "matter": 16, "bio": 18}
    )
    r["data_hash"] = page.evaluate("() => JSON.stringify(window.LAB_DECK)")
    res[f"hub-{key}"] = r
    ctx.close()


def test_template(browser, key, res, errors_all):
    errs = {"console": [], "page": [], "requestfailed": []}
    errors_all[f"tpl-{key}"] = errs
    ctx, page = new_page(browser, key, errs)
    page.goto(TPL, wait_until="load")
    page.wait_for_timeout(400)
    r = {}
    r["total"] = page.evaluate("() => window.LabCore.total")
    r["index0"] = page.evaluate("() => window.LabCore.index")
    r["modes"] = page.locator(".ld-mode").count()
    r["modeLabels"] = page.locator(".ld-mode").all_inner_texts()
    r["tocItems"] = page.locator(".ld-toc-list button").count()
    r["pos0"] = page.locator(".ld-pos").inner_text()
    r["audit_cover"] = page.evaluate(AUDIT_JS)
    page.screenshot(path=str(OUT / f"tpl-cover-{key}.png"))

    # mode switch
    page.click('.ld-mode[data-mode="training"]'); page.wait_for_timeout(120)
    r["mode_after_click"] = page.evaluate("() => document.body.dataset.mode")
    r["mode_training_visible"] = page.evaluate("""() => {
        const vis = s => [...document.querySelectorAll(s)].filter(e => getComputedStyle(e).display !== 'none').length;
        return {trainingBlockOnSlide2: vis('[data-modes~="training"]'), classOnlyBlocks: vis('[data-modes="class"]')};
    }""")
    page.click('.ld-mode[data-mode="class"]'); page.wait_for_timeout(100)

    # next via keyboard and button
    page.keyboard.press("ArrowRight"); page.wait_for_timeout(180)
    r["after_ArrowRight"] = page.evaluate("() => window.LabCore.index")
    page.click(".ld-next"); page.wait_for_timeout(180)
    r["after_nextBtn"] = page.evaluate("() => window.LabCore.index")
    r["slide2_title"] = page.locator('.ld-toc-list button.cur .tt').inner_text()

    # reveal helper on slide 03 (index 2)
    page.click('[data-reveal="#predictAns"]'); page.wait_for_timeout(150)
    r["reveal_visible"] = page.locator("#predictAns").is_visible()
    r["reveal_text"] = page.locator("#predictAns").inner_text()[:30]

    # TOC
    page.click(".ld-tocbtn"); page.wait_for_timeout(320)
    r["toc_open"] = page.evaluate("() => document.querySelector('.ld-toc').classList.contains('open')")
    page.screenshot(path=str(OUT / f"tpl-toc-{key}.png"))
    page.click('.ld-toc-list button[data-go="10"]'); page.wait_for_timeout(320)
    r["toc_jump_index"] = page.evaluate("() => window.LabCore.index")
    r["toc_closed_after_jump"] = page.evaluate("() => !document.querySelector('.ld-toc').classList.contains('open')")
    r["end_state0"] = page.evaluate("""() => ({
        cards: [...document.querySelectorAll('.ld-card')].map(c => c.className.replace('ld-card','').trim()),
        curious: document.querySelector('.ld-curious').className.replace('ld-curious','').trim()
    })""")
    page.screenshot(path=str(OUT / f"tpl-end-closed-{key}.png"))

    # endcards sequence via next (keyboard)
    seq = []
    for i in range(4):
        page.keyboard.press("ArrowRight"); page.wait_for_timeout(180)
        seq.append(page.evaluate("""() => ({
            opened: document.querySelectorAll('.ld-card.is-open').length,
            curiousOpen: document.querySelector('.ld-curious').classList.contains('is-open'),
            curiousNext: document.querySelector('.ld-curious').classList.contains('is-next'),
            nextDisabled: document.querySelector('.ld-next').disabled,
            index: window.LabCore.index
        })"""))
        if i == 2:
            page.screenshot(path=str(OUT / f"tpl-end-three-{key}.png"))
    r["end_seq"] = seq
    page.screenshot(path=str(OUT / f"tpl-end-open-{key}.png"))
    r["audit_end"] = page.evaluate(AUDIT_JS)

    # prev
    page.keyboard.press("ArrowLeft"); page.wait_for_timeout(150)
    r["after_ArrowLeft"] = page.evaluate("() => window.LabCore.index")

    # audit every slide (horizontal overflow)
    audits = []
    for i in range(11):
        page.evaluate("(i) => window.LabCore.go(i)", i)
        page.wait_for_timeout(60)
        a = page.evaluate(AUDIT_JS)
        audits.append({"i": i, "bad": a["badCount"], "spilly": a["spillyCount"], "overlap": a["overlapCount"]})
    r["slide_audits"] = audits
    r["slide_audits_all_zero"] = all(a["bad"] == 0 and a["spilly"] == 0 and a["overlap"] == 0 for a in audits)

    # touch swipe + edge tap on mobile
    if VIEWPORTS[key]["mobile"]:
        page.evaluate("() => window.LabCore.go(0)"); page.wait_for_timeout(150)
        cdp = ctx.new_cdp_session(page)
        def swipe(x1, x2, y=380):
            cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x1, "y": y}]})
            for k in range(1, 6):
                x = x1 + (x2 - x1) * k / 5
                cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y}]})
                page.wait_for_timeout(12)
            cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            page.wait_for_timeout(180)
        swipe(330, 60)
        r["swipe_next"] = page.evaluate("() => window.LabCore.index")
        swipe(60, 330)
        r["swipe_prev"] = page.evaluate("() => window.LabCore.index")
        page.touchscreen.tap(20, 420); page.wait_for_timeout(220)
        r["swipe_after_left_tap_at0"] = page.evaluate("() => window.LabCore.index")
        page.evaluate("() => window.LabCore.go(0)"); page.wait_for_timeout(120)
        page.touchscreen.tap(372, 420); page.wait_for_timeout(220)
        r["edge_tap_right"] = page.evaluate("() => window.LabCore.index")

    # save theme state cleaned
    res[f"tpl-{key}"] = r
    ctx.close()


def test_mini(browser, hub_hash, res, errors_all):
    errs = {"console": [], "page": [], "requestfailed": [], "requests": []}
    errors_all["mini-390"] = errs
    ctx = browser.new_context(viewport={"width": 390, "height": 740}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.on("console", lambda m: errs["console"].append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs["page"].append(str(e)))
    page.on("requestfailed", lambda r: errs["requestfailed"].append(r.url))
    page.on("request", lambda r: errs["requests"].append(r.url))
    page.goto(MINI, wait_until="load")
    page.wait_for_timeout(450)
    r = {}
    r["title"] = page.title()
    r["cards"] = page.locator("#grid .ecard").count()
    r["audit_initial"] = page.evaluate(AUDIT_JS)
    r["same_data_as_web"] = page.evaluate("() => JSON.stringify(window.LAB_DECK)") == hub_hash
    r["external_requests"] = [u for u in errs["requests"] if not u.startswith("file:")]
    r["has_http_text"] = page.evaluate("() => /https?:\\/\\//.test(document.documentElement.outerHTML)")
    page.screenshot(path=str(OUT / "mini-hub-390.png"))

    page.click('#grid .ecard[data-id="07"]'); page.wait_for_timeout(320)
    r["modal_visible"] = page.locator("#modal").is_visible()
    anchors = page.locator('#mBody a[href^="prompt:"]')
    r["prompt_links"] = anchors.count()
    r["prompt_href"] = anchors.first.get_attribute("href") if anchors.count() else None
    r["prompt_link_text"] = anchors.first.inner_text() if anchors.count() else None
    r["copy_btn"] = page.locator("#copyReq").count()
    r["req_text"] = page.locator("#reqText").inner_text() if page.locator("#reqText").count() else ""
    r["req_text_selectable"] = page.evaluate("() => { const el = document.querySelector('#reqText'); return el ? getComputedStyle(el).userSelect : null; }")
    r["modal_steps"] = page.locator("#mBody .steps li").count()
    page.screenshot(path=str(OUT / "mini-modal-390.png"))
    page.evaluate("document.querySelector('#mBody').scrollTop = 99999"); page.wait_for_timeout(200)
    page.screenshot(path=str(OUT / "mini-modal-390-bottom.png"))
    ctx.close()
    res["mini-390"] = r

    # wide view (view-only link on desktop)
    errs2 = {"console": [], "page": [], "requestfailed": [], "requests": []}
    errors_all["mini-1280"] = errs2
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    page.on("console", lambda m: errs2["console"].append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs2["page"].append(str(e)))
    page.on("requestfailed", lambda rl: errs2["requestfailed"].append(rl.url))
    page.goto(MINI, wait_until="load"); page.wait_for_timeout(400)
    r2 = {"cards": page.locator("#grid .ecard").count(), "audit": page.evaluate(AUDIT_JS)}
    page.screenshot(path=str(OUT / "mini-hub-1280.png"))
    ctx.close()
    res["mini-1280"] = r2


def main():
    res = {"viewports": list(VIEWPORTS.keys())}
    errors_all = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for key in ["390", "1024", "1280"]:
            try:
                test_hub(browser, key, res, errors_all)
            except Exception:
                res[f"hub-{key}"] = {"error": traceback.format_exc()[-1500:]}
        hub_hash = res.get("hub-1280", {}).get("data_hash")
        for key in ["390", "1024", "1280"]:
            try:
                test_template(browser, key, res, errors_all)
            except Exception:
                res[f"tpl-{key}"] = {"error": traceback.format_exc()[-1500:]}
        try:
            test_mini(browser, hub_hash, res, errors_all)
        except Exception:
            res["mini-390"] = {"error": traceback.format_exc()[-1500:]}
        browser.close()

    res["errors"] = {k: {kk: vv for kk, vv in v.items() if kk != "requests"} for k, v in errors_all.items()}
    res["requests_mini"] = errors_all.get("mini-390", {}).get("requests", [])
    res["errors_clean"] = all(not e["console"] and not e["page"] and not e["requestfailed"] for e in res["errors"].values())

    # compact summary
    summary = {"errors_clean": res["errors_clean"], "checks": {}}
    def add(name, ok):
        summary["checks"][name] = bool(ok)
    for key in VIEWPORTS:
        h = res.get(f"hub-{key}", {})
        if "error" in h:
            summary["checks"][f"hub-{key}"] = "EXCEPTION"
            continue
        a = h.get("audit_initial", {})
        add(f"hub-{key}: 75 cards", h.get("cards") == 75)
        add(f"hub-{key}: filters", h.get("filter_ok"))
        add(f"hub-{key}: random in filter", h.get("pick_in_filter") and h.get("pick_reroll_titles_in_filter"))
        add(f"hub-{key}: modal", h.get("detail_steps") == 11 and h.get("detail_modes") == 4 and h.get("detail_has_source") and h.get("detail_has_path") and h.get("detail_has_cta") and h.get("detail_no_placeholder") and (h.get("req_text") or "").startswith("실험 덱 #02") and h.get("req_text_selectable") == "text")
        add(f"hub-{key}: audit initial clean", a.get("badCount") == 0 and a.get("spillyCount") == 0 and a.get("overlapCount") == 0 and a.get("spillsCount") == 0 and a.get("docScrollW", 9999) <= a.get("vw", 1) + 1)
        add(f"hub-{key}: audit modal clean", h.get("pick_audit", {}).get("badCount") == 0 and h.get("detail_audit_bottom", {}).get("badCount") == 0)
        add(f"hub-{key}: copyright & no school", "P·J/K 과학 박재국" in (h.get("footer") or "") and not h.get("hasSchoolName"))
        rc = h.get("ready_card") or {}
        add(f"hub-{key}: #01 ready card is link", rc.get("tag") == "A" and rc.get("href") == "labs/01-poisson-spot/index.html" and rc.get("hasRun"))
        t = res.get(f"tpl-{key}", {})
        if "error" in t:
            summary["checks"][f"tpl-{key}"] = "EXCEPTION"
            continue
        add(f"tpl-{key}: 11 slides/modes/toc", t.get("total") == 11 and t.get("modes") == 4 and t.get("tocItems") == 11)
        add(f"tpl-{key}: mode switch", t.get("mode_after_click") == "training" and t.get("mode_training_visible", {}).get("classOnlyBlocks") == 0 and t.get("mode_training_visible", {}).get("trainingBlockOnSlide2", 0) >= 1)
        add(f"tpl-{key}: nav+reveal+toc jump", t.get("after_ArrowRight") == 1 and t.get("after_nextBtn") == 2 and t.get("reveal_visible") and t.get("toc_open") and t.get("toc_jump_index") == 10)
        seq = t.get("end_seq", [])
        add(f"tpl-{key}: endcards 1→2→3→curious", len(seq) == 4 and seq[0]["opened"] == 1 and seq[1]["opened"] == 2 and seq[2]["opened"] == 3 and seq[2]["curiousNext"] and seq[3]["curiousOpen"] and seq[3]["nextDisabled"])
        add(f"tpl-{key}: slide audits", t.get("slide_audits_all_zero"))
        if key == "390":
            add(f"tpl-{key}: swipe/edge tap", t.get("swipe_next") == 1 and t.get("swipe_prev") == 0 and t.get("edge_tap_right") == 1)
    m = res.get("mini-390", {})
    if "error" not in m:
        add("mini-390: 75 cards + same data + offline", m.get("cards") == 75 and m.get("same_data_as_web") and not m.get("external_requests") and not m.get("has_http_text"))
        add("mini-390: modal prompt link", m.get("modal_visible") and m.get("prompt_links") == 1 and (m.get("prompt_href") or "").startswith("prompt:") and "07" in (m.get("prompt_href") or "") and (m.get("req_text") or "").startswith("실험 덱 #07") and m.get("req_text_selectable") == "text" and m.get("copy_btn") == 0)
        add("mini-390: audit clean", m.get("audit_initial", {}).get("badCount") == 0 and m.get("audit_initial", {}).get("spillyCount") == 0 and m.get("audit_initial", {}).get("overlapCount") == 0 and m.get("audit_initial", {}).get("spillsCount") == 0)
    else:
        summary["checks"]["mini-390"] = "EXCEPTION"
    m2 = res.get("mini-1280", {})
    if "error" not in m2:
        add("mini-1280: audit clean", m2.get("cards") == 75 and m2.get("audit", {}).get("badCount") == 0 and m2.get("audit", {}).get("spillyCount") == 0)
    res["summary"] = summary
    (OUT / "verify_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    failed = [k for k, v in summary["checks"].items() if v is not True]
    print("FAILED:", failed if failed else "none")
    print("errors:", json.dumps({k: v for k, v in res["errors"].items() if any(v.values())}, ensure_ascii=False)[:1500])
    return 0 if not failed and res["errors_clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
