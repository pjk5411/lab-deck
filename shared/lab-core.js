/*! 실험 덱 (Lab Deck) 공통 뼈대 JS — shared/lab-core.js
 *
 * 모든 11페이지 45분 차시 모듈(labs/01-.../index.html)이 함께 불러 쓰는 표준 조작:
 *   ① 상단 4모드 스위치  [🏫 수업] [🔭 영재] [👩‍🏫 교사연수] [🎤 대중강의]
 *   ② 좌/우 터치(스와이프·가장자리 탭) + 키보드(← → ↑ ↓ PageUp/Down Home/End Space) 페이지 넘김
 *   ③ 우하단 ☰ 목차 (키보드 T, Esc 닫기)
 *   ④ 정리 3카드 상호작용 표준 뼈대 (다음 카드 노란 깜박임 → 누르면 펼침 → 3장 뒤 '다음 시간 궁금증')
 *   ⑤ 결과 공개 도우미 [data-reveal]
 *
 * 페이지 약속:
 *   <section class="ld-slide" data-title="표지"> ... </section>  × 11장
 *   모드별 블록:  <div data-modes="training lecture"> ... </div>
 *   정리 3카드 :  <section class="ld-slide ld-end" data-title="정리 3카드">
 *                   <div data-endcards> <button class="ld-card" type="button"> … </button> × 3 </div>
 *                   <button class="ld-curious" type="button"> … </button>
 *                 </section>
 *   결과 공개  :  <button type="button" data-reveal="#ans1">결과 보기</button>
 *                 <div id="ans1" class="ld-reveal-box" hidden> … </div>
 *
 * 조작 API: window.LabCore = { index, total, mode, go(n), next(), prev(), setMode(key), openToc(), closeToc() }
 * 이벤트:   document 'lab:slide' {index,total,title,slide} · 'lab:mode' {mode} ·
 *           'lab:endcard' {step} · 'lab:ready' {total}
 */
(function () {
  'use strict';

  var MODES = [
    { key: 'class',    emoji: '🏫', label: '수업' },
    { key: 'genius',   emoji: '🔭', label: '영재' },
    { key: 'training', emoji: '👩‍🏫', label: '교사연수' },
    { key: 'lecture',  emoji: '🎤', label: '대중강의' }
  ];
  var MODE_KEYS = MODES.map(function (m) { return m.key; });

  var state = { slides: [], titles: [], cur: 0, mode: 'class', inited: false };
  var el = {};

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function clamp(n, a, b) { return Math.max(a, Math.min(b, n)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]; }); }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }

  function slideTitle(s, i) {
    var t = (s.getAttribute('data-title') || '').trim();
    if (!t) {
      var h = s.querySelector('h1, h2, .ld-h2');
      t = h ? (h.textContent || '').trim() : '';
    }
    return t || ('페이지 ' + (i + 1));
  }

  /* ───────────────────────── 정리 3카드 ───────────────────────── */
  function hasEnd(s) { return !!(s && s.querySelector('[data-endcards], .ld-curious')); }
  function allCardsOpen(s) { var ec = s && s.__ec; return !!ec && ec.cards.length > 0 && ec.cards.every(function (c) { return c.classList.contains('is-open'); }); }
  function endDone(s) { var ec = s && s.__ec; if (!ec) return true; return allCardsOpen(s) && (!ec.curious || ec.curious.classList.contains('is-open')); }

  function refreshEnd(s) {
    var ec = s.__ec; if (!ec) return;
    var nextIdx = -1;
    ec.cards.forEach(function (c, i) { if (nextIdx < 0 && !c.classList.contains('is-open')) nextIdx = i; });
    ec.cards.forEach(function (c, i) {
      c.classList.toggle('is-next', i === nextIdx);
      c.classList.toggle('is-later', nextIdx >= 0 && i > nextIdx);
    });
    if (ec.curious) {
      var all = nextIdx < 0;
      var copen = ec.curious.classList.contains('is-open');
      ec.curious.classList.toggle('is-locked', !all && !copen);
      ec.curious.classList.toggle('is-next', all && !copen);
      ec.curious.setAttribute('aria-disabled', String(!all && !copen));
    }
  }

  function ensureEndcards(s) {
    if (!s || s.__ecInit) return;
    var wrap = s.querySelector('[data-endcards]');
    var cards = wrap ? $$('.ld-card', wrap) : [];
    var curious = s.querySelector('.ld-curious');
    if (!cards.length && !curious) return;
    s.__ecInit = true;
    s.__ec = { cards: cards, curious: curious };
    cards.forEach(function (c) {
      c.setAttribute('aria-expanded', 'false');
      c.addEventListener('click', function () {
        if (c.classList.contains('is-open')) return;
        c.classList.add('is-open');
        c.setAttribute('aria-expanded', 'true');
        refreshEnd(s); updateChrome();
        document.dispatchEvent(new CustomEvent('lab:endcard', { detail: { step: openCardCount(s), slide: s } }));
      });
    });
    if (curious) {
      curious.setAttribute('aria-expanded', 'false');
      curious.addEventListener('click', function () {
        if (curious.classList.contains('is-open')) return;
        if (!allCardsOpen(s)) return; // 아직 3장이 다 열리지 않음
        curious.classList.add('is-open');
        curious.setAttribute('aria-expanded', 'true');
        refreshEnd(s); updateChrome();
        document.dispatchEvent(new CustomEvent('lab:endcard', { detail: { step: 4, slide: s } }));
      });
    }
    refreshEnd(s);
  }

  function openCardCount(s) {
    var ec = s && s.__ec; if (!ec) return 0;
    return ec.cards.filter(function (c) { return c.classList.contains('is-open'); }).length;
  }

  function endNext(s) {
    ensureEndcards(s);
    var ec = s.__ec; if (!ec) return false;
    for (var i = 0; i < ec.cards.length; i++) {
      if (!ec.cards[i].classList.contains('is-open')) { ec.cards[i].click(); return true; }
    }
    if (ec.curious && !ec.curious.classList.contains('is-open')) { ec.curious.click(); return true; }
    return false;
  }

  /* ───────────────────────── 모드 · 페이지 ───────────────────────── */
  function setMode(key) {
    if (MODE_KEYS.indexOf(key) < 0) key = 'class';
    state.mode = key;
    document.body.setAttribute('data-mode', key);
    if (el.top) $$('.ld-mode', el.top).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-mode') === key)); });
    try { localStorage.setItem('labcore.mode', key); } catch (e) {}
    document.dispatchEvent(new CustomEvent('lab:mode', { detail: { mode: key } }));
  }

  function updateChrome() {
    var n = state.cur, total = state.slides.length, s = state.slides[n];
    if (el.pos) el.pos.innerHTML = '<b>' + (n + 1) + '</b> / ' + total;
    if (el.topPos) el.topPos.textContent = (n + 1) + ' / ' + total;
    if (el.progBar && el.progBar.parentNode) el.progBar.style.width = ((n + 1) / total * 100) + '%';
    if (el.prev) el.prev.disabled = n === 0;
    if (el.next) el.next.disabled = (n === total - 1) && (!hasEnd(s) || endDone(s));
    if (el.tocList) $$('button[data-go]', el.tocList).forEach(function (b) { b.classList.toggle('cur', Number(b.getAttribute('data-go')) === n); });
  }

  function go(n) {
    if (!state.slides.length) return;
    n = clamp(n, 0, state.slides.length - 1);
    var prevSlide = state.slides[state.cur];
    if (prevSlide) prevSlide.classList.remove('is-active');
    state.cur = n;
    var s = state.slides[n];
    s.classList.add('is-active');
    s.scrollTop = 0;
    state.slides.forEach(function (x, i) { x.setAttribute('aria-hidden', i === n ? 'false' : 'true'); });
    ensureEndcards(s);
    updateChrome();
    try { history.replaceState(null, '', '#p' + (n + 1)); } catch (e) {}
    if (state.inited) {
      document.dispatchEvent(new CustomEvent('lab:slide', { detail: { index: n, total: state.slides.length, title: state.titles[n], slide: s } }));
    }
  }

  function next() {
    var s = state.slides[state.cur];
    if (s && hasEnd(s) && !endDone(s)) { endNext(s); return; }
    if (state.cur < state.slides.length - 1) go(state.cur + 1);
  }

  function prev() {
    if (state.cur > 0) go(state.cur - 1);
  }

  /* ───────────────────────── 목차 ───────────────────────── */
  function openToc() {
    if (!el.toc) return;
    el.toc.classList.add('open');
    el.toc.setAttribute('aria-hidden', 'false');
    el.backdrop.classList.add('show');
    el.tocBtn.setAttribute('aria-expanded', 'true');
    var curBtn = el.tocList.querySelector('button.cur');
    if (curBtn && curBtn.scrollIntoView) { try { curBtn.scrollIntoView({ block: 'center' }); } catch (e) {} }
    setTimeout(function () { try { el.tocClose.focus(); } catch (e) {} }, 30);
  }

  function closeToc() {
    if (!el.toc || !el.toc.classList.contains('open')) return;
    el.toc.classList.remove('open');
    el.toc.setAttribute('aria-hidden', 'true');
    el.backdrop.classList.remove('show');
    el.tocBtn.setAttribute('aria-expanded', 'false');
    try { el.tocBtn.focus(); } catch (e) {}
  }

  /* ───────────────────────── 입력: 터치 · 키보드 ───────────────────────── */
  function isInteractive(t) {
    return !!(t && t.closest && t.closest('a,button,input,textarea,select,label,summary,details,[role="button"],[contenteditable="true"],[data-no-nav],.ld-nonav'));
  }
  function inHScroll(t) {
    for (var n = t; n && n !== document.body; n = n.parentElement) {
      if (n.classList && n.classList.contains('ld-hscroll')) return true;
    }
    return false;
  }

  function bindDeckInput() {
    var sx = 0, sy = 0, st = 0, tracking = false;

    el.deck.addEventListener('touchstart', function (ev) {
      if (ev.touches.length !== 1) { tracking = false; return; }
      if (isInteractive(ev.target) || inHScroll(ev.target)) { tracking = false; return; }
      tracking = true; sx = ev.touches[0].clientX; sy = ev.touches[0].clientY; st = Date.now();
    }, { passive: true });

    el.deck.addEventListener('touchend', function (ev) {
      if (!tracking) return;
      tracking = false;
      if (!ev.changedTouches || !ev.changedTouches.length) return;
      var t = ev.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy, dt = Date.now() - st;
      if (dt > 900) return;
      if (Math.abs(dx) >= 48 && Math.abs(dx) > Math.abs(dy) * 1.6) { if (dx < 0) next(); else prev(); }
    }, { passive: true });

    // 화면 좌·우 가장자리 탭 (터치·펜만, 마우스 제외)
    var px = 0, py = 0, pt = 0;
    el.deck.addEventListener('pointerdown', function (ev) {
      if (ev.pointerType === 'mouse') return;
      px = ev.clientX; py = ev.clientY; pt = Date.now();
    });
    el.deck.addEventListener('pointerup', function (ev) {
      if (ev.pointerType === 'mouse') return;
      if (Date.now() - pt > 600) return;
      if (Math.hypot(ev.clientX - px, ev.clientY - py) > 12) return;
      if (isInteractive(ev.target) || inHScroll(ev.target)) return;
      var w = window.innerWidth;
      if (ev.clientX <= w * 0.20) prev();
      else if (ev.clientX >= w * 0.80) next();
    });
  }

  function bindKeys() {
    document.addEventListener('keydown', function (ev) {
      if (ev.defaultPrevented || ev.ctrlKey || ev.metaKey || ev.altKey) return;
      var t = ev.target || document.activeElement;
      var editing = t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName || ''));

      if (el.toc && el.toc.classList.contains('open')) {
        if (ev.key === 'Escape') { ev.preventDefault(); closeToc(); }
        return;
      }
      if (editing) return;

      var onControl = t && t.closest && t.closest('button,a,summary,input,[role="button"]');
      var k = ev.key;
      if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || (k === ' ' && !ev.shiftKey && !onControl)) {
        ev.preventDefault(); next(); return;
      }
      if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || (k === ' ' && ev.shiftKey && !onControl)) {
        ev.preventDefault(); prev(); return;
      }
      if (k === 'Home') { ev.preventDefault(); go(0); return; }
      if (k === 'End') { ev.preventDefault(); go(state.slides.length - 1); return; }
      if (k === 't' || k === 'T') { ev.preventDefault(); openToc(); }
    });
  }

  function bindReveal() {
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('[data-reveal]');
      if (!b) return;
      var sel = b.getAttribute('data-reveal');
      var box = sel ? document.querySelector(sel) : null;
      if (!box) {
        var scope = b.closest('.ld-panel, .ld-rq, section, div') || document;
        box = scope.querySelector('.ld-reveal-box');
      }
      if (!box) return;
      var willOpen = box.hasAttribute('hidden');
      if (willOpen) { box.removeAttribute('hidden'); box.classList.add('is-open'); }
      else { box.setAttribute('hidden', ''); box.classList.remove('is-open'); }
      b.setAttribute('aria-expanded', String(willOpen));
      b.classList.toggle('is-open', willOpen);
    });
  }

  /* ───────────────────────── 시작 ───────────────────────── */
  function init() {
    if (state.inited) return;
    var body = document.body;
    var slides = $$('.ld-slide');
    if (!slides.length) { console.warn('[lab-core] .ld-slide 슬라이드가 없습니다.'); return; }
    body.classList.add('ld');

    var docEl = document.documentElement;
    var expLabel = docEl.getAttribute('data-exp') || document.title || '';
    var homeHref = docEl.getAttribute('data-home') || '../../index.html';
    var homeLabel = docEl.getAttribute('data-home-label') || '🧪 실험 덱';

    // 슬라이드를 .ld-deck 판으로 묶는다
    var deck = $('.ld-deck');
    if (!deck) {
      deck = document.createElement('div');
      deck.className = 'ld-deck';
      slides[0].parentNode.insertBefore(deck, slides[0]);
      slides.forEach(function (s) { deck.appendChild(s); });
    }

    // 상단 바 + 진행 막대
    var top = document.createElement('header');
    top.className = 'ld-top';
    var home = document.createElement('a');
    home.className = 'ld-home';
    home.setAttribute('href', homeHref);
    home.textContent = homeLabel;
    var exp = document.createElement('div');
    exp.className = 'ld-exp';
    exp.textContent = expLabel;
    var modes = document.createElement('div');
    modes.className = 'ld-modes';
    modes.setAttribute('role', 'group');
    modes.setAttribute('aria-label', '활용 모드');
    modes.innerHTML = MODES.map(function (m) {
      return '<button class="ld-mode" type="button" data-mode="' + m.key + '" aria-pressed="false">' + m.emoji + ' ' + m.label + '</button>';
    }).join('');
    var topPos = document.createElement('div');
    topPos.className = 'ld-top-pos';
    topPos.setAttribute('aria-hidden', 'true');
    top.appendChild(home); top.appendChild(exp); top.appendChild(modes); top.appendChild(topPos);

    var prog = document.createElement('div');
    prog.className = 'ld-progress';
    var progBar = document.createElement('i');
    prog.appendChild(progBar);

    body.insertBefore(prog, body.firstChild);
    body.insertBefore(top, prog);

    // 하단 페이지 넘김 + ☰ 목차 + 서랍 + 배경
    var nav = document.createElement('nav');
    nav.className = 'ld-nav';
    nav.setAttribute('aria-label', '페이지 넘김');
    nav.innerHTML = '<button class="ld-prev" type="button" aria-label="이전 페이지">‹</button>' +
      '<span class="ld-pos" aria-live="polite"></span>' +
      '<button class="ld-next" type="button" aria-label="다음 페이지">›</button>';

    var tocBtn = document.createElement('button');
    tocBtn.className = 'ld-tocbtn';
    tocBtn.type = 'button';
    tocBtn.setAttribute('aria-label', '목차 열기');
    tocBtn.setAttribute('aria-expanded', 'false');
    tocBtn.setAttribute('aria-controls', 'ldToc');
    tocBtn.textContent = '☰ 목차';

    var backdrop = document.createElement('div');
    backdrop.className = 'ld-backdrop';

    var toc = document.createElement('aside');
    toc.className = 'ld-toc';
    toc.id = 'ldToc';
    toc.setAttribute('aria-label', '목차');
    toc.setAttribute('aria-hidden', 'true');
    toc.innerHTML = '<div class="ld-toc-head"><b>☰ 목차</b><button class="ld-tocclose" type="button" aria-label="목차 닫기">✕</button></div><ol class="ld-toc-list"></ol>';

    body.appendChild(nav); body.appendChild(tocBtn); body.appendChild(backdrop); body.appendChild(toc);

    el = {
      deck: deck, top: top, topPos: topPos, progBar: progBar, nav: nav,
      pos: $('.ld-pos', nav), prev: $('.ld-prev', nav), next: $('.ld-next', nav),
      tocBtn: tocBtn, backdrop: backdrop, toc: toc, tocList: $('.ld-toc-list', toc), tocClose: $('.ld-tocclose', toc)
    };

    state.slides = slides;
    state.titles = slides.map(slideTitle);

    // 목차 목록
    el.tocList.innerHTML = state.titles.map(function (t, i) {
      return '<li><button type="button" data-go="' + i + '"><span class="n">' + pad2(i + 1) + '</span><span class="tt">' + esc(t) + '</span></button></li>';
    }).join('');
    el.tocList.addEventListener('click', function (ev) {
      var b = ev.target.closest('button[data-go]');
      if (!b) return;
      go(Number(b.getAttribute('data-go')));
      closeToc();
    });

    // 이벤트 연결
    $$('.ld-mode', top).forEach(function (b) {
      b.addEventListener('click', function () { setMode(b.getAttribute('data-mode')); });
    });
    el.prev.addEventListener('click', prev);
    el.next.addEventListener('click', next);
    el.tocBtn.addEventListener('click', function () { el.toc.classList.contains('open') ? closeToc() : openToc(); });
    el.tocClose.addEventListener('click', closeToc);
    el.backdrop.addEventListener('click', closeToc);
    bindDeckInput(); bindKeys(); bindReveal();

    // 시작 모드: 저장값 → data-default-mode → data-mode → class
    var savedMode = null;
    try { savedMode = localStorage.getItem('labcore.mode'); } catch (e) {}
    var initMode = (savedMode && MODE_KEYS.indexOf(savedMode) >= 0) ? savedMode : (body.getAttribute('data-default-mode') || docEl.getAttribute('data-mode') || 'class');
    if (MODE_KEYS.indexOf(initMode) < 0) initMode = 'class';
    setMode(initMode);

    // 시작 쪽: #p3 해시가 있으면 그 쪽
    var m = /[#&]p(\d+)/.exec(location.hash || '');
    var start = m ? clamp(parseInt(m[1], 10) - 1, 0, slides.length - 1) : 0;

    state.inited = true;
    go(start);
    var readyDetail = { total: slides.length };
    window.dispatchEvent(new CustomEvent('lab:ready', { detail: readyDetail }));
    document.dispatchEvent(new CustomEvent('lab:ready', { detail: readyDetail }));
  }

  window.LabCore = {
    get index() { return state.cur; },
    get total() { return state.slides.length; },
    get mode() { return state.mode; },
    get slides() { return state.slides; },
    go: go,
    next: next,
    prev: prev,
    setMode: setMode,
    openToc: openToc,
    closeToc: closeToc
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
