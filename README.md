# 🧪 재국 님 실험 덱 (Lab Deck)

노션에 쌓인 **75종 과학 실험**을 `수업 · 영재 · 연수 · 강의` 네 무대에서 바로 꺼내 쓰는 허브 런처와,
모든 실험이 함께 쓰는 **표준 11페이지(45분 차시) 공통 뼈대**다.

> `© 2026 P·J/K 과학 박재국 · All rights reserved.` — 공개 화면·문서 어디에도 학교 이름은 쓰지 않는다.

---

## 1. 폴더 구조

```text
lab-deck/
├── index.html                 허브 런처 (75종 카드 · 필터 · 검색 · 🎲 랜덤 픽 · 설계 미리보기 모달)
├── data/
│   └── experiments.js         75종 전체 메타데이터 (window.LAB_DECK = {...})
├── shared/
│   ├── lab-core.css           모든 차시 모듈 공통 뼈대 스타일 (코스믹 글래스)
│   └── lab-core.js            4모드 스위치 · 터치/키보드 넘김 · ☰ 목차 · 정리 3카드 · 결과 공개
├── labs/
│   ├── _template/index.html   11페이지 표준 템플릿 (이 파일을 복사해 새 실험을 만든다)
│   └── 01-poisson-spot/index.html   ① 완성 차시 — #01 푸아송 스팟 (아라고 스팟) 45분 모션 랩 (11페이지)
│   └── …                      실험별 차시 모듈 (완성되면 data/experiments.js 의 status → 'ready')
├── tools/
│   ├── build_data.py          목록표(마크다운) → data/experiments.js 생성
│   ├── build_miniapp.py       index.html → 피클 미니앱 단일 파일(mini-apps/lab-deck/index.html) 빌드
│   ├── verify.py              허브·템플릿·미니앱 Playwright 검수 (390×740 · 1024×768 · 1280×800)
│   └── verify_01.py           #01 차시 전용 Playwright 검수 (11페이지 × 4모드 전수 + 상호작용)
├── .nojekyll                  GitHub Pages 에서 labs/_template 까지 그대로 서빙
└── README.md
```

피클 미니앱용 단일 파일은 `mini-apps/lab-deck/index.html` 로, **이 폴더의 `index.html` + `data/experiments.js` 를 그대로 인라인**해 만든다
(`tools/build_miniapp.py`). 두 형태는 같은 원본에서 나오므로 내용이 항상 같다.

```bash
python3 work/lab-deck/tools/build_data.py        # 목록표가 바뀌었을 때 데이터 재생성
python3 work/lab-deck/tools/build_miniapp.py     # 미니앱 단일 파일 빌드
mini-app create mini-apps/lab-deck/index.html --icon 🧪
```

GitHub Pages(활성): 저장소 `pjk5411/lab-deck` 의 `main` 루트가 그대로 배포된다.

- 라이브 URL: https://pjk5411.github.io/lab-deck/
- 11페이지 템플릿: https://pjk5411.github.io/lab-deck/labs/_template/index.html
- GitHub Pages 설정: Source `Deploy from a branch` → `main` → `/ (root)` (`.nojekyll` 포함)
- 새 내용을 올릴 때: 이 폴더 내용을 `pjk5411/lab-deck` `main` 에 푸시하면 1분 안에 반영된다.

---

## 2. 허브 런처 (`index.html`)

**코스믹 글래스** 테마 — 짙은 네이비 바탕(#050915) + 성운 글로우 + 글래스 카드, 분야별 신호색
(🔴 빛·양자 `#ff6b81` · ⚡ 힘·유체 `#35d0ff` · 🔥 전기·물질 `#ffb020` · 🧬 생명·우주·융합 `#4ade80`).

| 요소 | 내용 |
| --- | --- |
| 분야 탭 | `전체(75)` · `🔴 빛·양자(19)` · `⚡ 힘·유체(22)` · `🔥 전기·물질(16)` · `🧬 생명·우주·융합(18)` |
| 대상 칩 | `전체` · `🏫 수업` · `🔭 영재` · `👩‍🏫 연수` · `🎤 강의` (단일 선택) |
| 토글 | `🏠 집에서 5분 가능` — 가정용 대체 준비물로 할 수 있는 실험만 (현재 46종) |
| 검색 | 제목 · 모션 포인트 · 출처 · 분야 · 번호 키워드 (예: `레이저`, `무지개`, `정전기`) |
| 🎲 오늘의 랜덤 픽 | **지금 선택된 필터 조건 안에서** 실험 1개를 뽑아 하이라이트 모달로 띄움. 모달 안 `다른 실험 다시 뽑기` 로 연속 추첨 |
| 카드 | 번호 `#01` · 분야 칩 · 상태(`📋 제작 대기` / `▶ 실행`) · 제목 · 모션 포인트 1~2줄 · 추천 대상 배지 · `🏠 집 5분` |
| 카드 클릭 | 미제작(`pending`) → **표준 11페이지 제작 설계 미리보기 모달** / 완성(`ready`) → `url` 로 바로 이동 |
| 모달 내용 | 노션 출처 · 추천 대상 · 모션 포인트 · 향후 경로(`labs/01-poisson-spot/index.html`) · 표준 11페이지 · 4모드 활용 포인트 · **1호로 제작 요청하기**(요청 문구 복사 버튼) |

- 필터 상태는 탭을 닫기 전까지 `sessionStorage`(`labdeck.filters`)에 유지된다.
- 모달을 열면 마지막으로 본 실험 번호가 `localStorage` `lastPick` 에 저장된다.
  (피클 미니앱에서는 `mini-app state get <id> lastPick` 으로 읽어 “1호 제작 요청” 메시지와 연결할 수 있다.)
- 미니앱 빌드에는 모달 안에 `💬 피클에게 1호 제작 요청`(`prompt:` 링크) 버튼이 하나 더 붙는다.
- 저작권 문구: `© 2026 P·J/K 과학 박재국 · All rights reserved.` (학교 이름 표기 금지)

### 데이터 (`data/experiments.js`)

```js
window.LAB_DECK = {
  meta: { title, tagline, total: 75, copyright, updated, sourceList },
  categories: [{ key:'light', emoji:'🔴', label:'빛·양자', full, color, soft }, …],
  modes:      [{ key:'class', emoji:'🏫', label:'수업', chip:'수업', point }, …],
  standardPages: [{ no:1, key:'cover', title:'표지', hint:'배경 모션 + 실험 제목' }, … ×11],
  counts: { categories, targets, homeReady: 46, pending: 74, ready: 1 },
  experiments: [
    {
      id: "01", number: 1, title: "푸아송 스팟 (아라고 스팟)",
      category: "light", source: "시도해볼 실험",
      targets: ["genius", "training", "lecture"],
      homeReady: false, motionPoint: "원형 장애물 뒤 정중앙 밝은 점 회절·보강간섭 시뮬",
      status: "ready", url: "labs/01-poisson-spot/index.html"   // #01 완성 — 허브에서 ▶ 실행으로 바로 이동
    }, … ×75
  ]
}
```

- `category` 키: `light` | `force` | `matter` | `bio`
- `targets` 키: `class`(수업) · `genius`(영재) · `training`(연수) · `lecture`(강의)
- `status`: `pending`(📋 제작 대기) | `ready`(▶ 실행) — 실험을 완성하면 해당 항목을 `ready` 로 바꾼다.
  (`tools/build_data.py` 로 데이터를 다시 만들 때는 `READY` 집합에 번호를 추가 — 현재 `READY = {1}`: #01 완성 · 대기 74종)
- 원본 출처: `downloads/노션-과학실험-HTML-제작-목록표.md` (노션 `👍과학 수업 활동지, 실험 사진 및 영상` 49건 · `♡시도해볼 실험` 24건 · `중학교과학 교사 전문성신장 연수` · `자료 보관소` 발췌)
- 75종 분포: 빛·양자 19 / 힘·유체 22 / 전기·물질 16 / 생명·우주·융합 18 · 대상별 수업 56 · 영재 29 · 연수 22 · 강의 28

---

## 3. 표준 11페이지 규격 (45분 차시 모듈)

모든 실험 `labs/NN-slug/index.html` 은 같은 11장 순서와 같은 조작을 쓴다. `labs/_template/index.html` 이 그대로 쓸 수 있는 뼈대다.

| 쪽 | `data-title` | key | 하는 일 |
| --- | --- | --- | --- |
| 01 | 표지 | `cover` | 배경 모션 + 실험 제목 · 오늘의 질문 |
| 02 | 도입 | `intro` | 오늘 풀 질문을 던지고 예상하게 하기 |
| 03 | 예상 | `predict` | 결과 예측 + 이유 쓰기 |
| 04 | 실제 실험 | `experiment` | 실험실 준비물 ↔ 집 대체 준비물 |
| 05 | 시뮬레이션 | `sim` | 직접 조작해 보는 인터랙티브 캔버스/SVG |
| 06 | 원리 ① | `principle1` | 왜 그럴까 — 핵심 원리 하나 |
| 07 | 원리 ② | `principle2` | 한 겹 더 깊이 — 두 번째 원리·오개념 교정 |
| 08 | 확인 문제 | `check` | 누른 뒤 정답 공개 (`data-reveal`) |
| 09 | 미니게임 | `game` | 놀이로 굳히기 |
| 10 | 서술·도전 | `challenge` | 내 말로 정리 + 심화 미션 |
| 11 | 정리 3카드 | `end` | 오늘 배운 것 3장 + 다음 시간 궁금증 |

**그림·설명 공통 원칙**
- 단순 도형 금지 — 수업자료급 정밀 SVG/Canvas.
- **결과는 누른 뒤 공개** — 버튼 `data-reveal="#id"` + `<div id="id" class="ld-reveal-box" hidden>`.
- **가정용 대체 준비물 필수** — 4쪽에 실험실 준비물과 집 대체 준비물을 나란히.
- 3쪽·8쪽·11쪽의 답·정리도 먼저 열어 보이지 않는다.
- 문장은 `word-break: keep-all`, 한 화면에 들어가게 다듬고, 좁은 화면(390px)에서는 슬라이드가 세로로 스크롤된다.

### 새 실험 만들기

1. `labs/_template/index.html` 을 `labs/NN-slug/index.html` 로 복사한다. (slug 는 `data/experiments.js` 의 `url` 과 같게)
2. `<html data-exp="#01 푸아송 스팟" data-home="../../index.html">` 와 `<body data-cat="light">` 만 바꾼다.
3. 11개 `<section class="ld-slide" data-title="…">` 안의 내용을 채운다. 상단 바·하단 넘김·목차·정리 3카드 동작은 `lab-core.js` 가 맡는다.
4. `data/experiments.js` 의 해당 실험 `status` 를 `"ready"` 로 바꾸면 허브 카드가 `▶ 실행` 으로 바뀌고 클릭 시 이 페이지로 간다.

### 4모드 스위치

모든 차시 상단에 자동으로 붙는다. `[🏫 수업] [🔭 영재] [👩‍🏫 교사연수] [🎤 대중강의]`

- 누르면 `<body data-mode="class|genius|training|lecture">` 가 바뀐다. (마지막 선택은 `localStorage.labcore.mode` 에 기억)
- 모드별로만 보여야 하는 블록은 `data-modes` 로 표시한다.
  ```html
  <div class="ld-panel" data-modes="training">연수에서만 보이는 오개념 포인트</div>
  <div class="ld-panel" data-modes="class genius">수업·영재에서 보이는 블록</div>
  ```
- 모드가 바뀌면 `document` 에 `lab:mode` 이벤트(`detail.mode`)가 뜬다. 시뮬레이션·모션을 모드에 맞춰 바꿀 때 쓴다.

### 공통 조작 (`shared/lab-core.js`)

| 조작 | 방법 |
| --- | --- |
| 페이지 넘김 | 화면 좌우 스와이프 · 터치 가장자리(왼 20% ← / 오른 20% →) 탭 · 하단 `‹ ›` 버튼 · 키보드 `← → ↑ ↓ PageUp PageDown Space Home End` |
| 목차 | 우하단 `☰ 목차` 버튼(또는 키보드 `T`) → 11장 목록 서랍, 항목 클릭으로 이동, `Esc` 닫기 |
| 모드 | 상단 4모드 버튼 |
| 결과 공개 | `data-reveal` 버튼 (`aria-expanded` 자동) |
| 정리 3카드 | 마지막 장에서 `→`/`›`/카드 탭으로 ① → ② → ③ → 궁금증 순서로 열림 |

공개 API — `window.LabCore = { index, total, mode, go(n), next(), prev(), setMode(key), openToc(), closeToc() }`
이벤트 — `lab:slide {index,total,title,slide}` · `lab:mode {mode}` · `lab:endcard {step}` · `lab:ready {total}`

### 정리 3카드 표준 마크업 (11쪽)

```html
<section class="ld-slide ld-end" data-title="정리 3카드">
  <div class="ld-inner top">
    <header class="ld-shead">…</header>
    <div class="ld-cards" data-endcards>
      <button class="ld-card" type="button">
        <span class="ld-card-head"><span class="ld-card-no">①</span><span class="ld-card-title">제목</span><span class="ld-card-plus">+</span></span>
        <span class="ld-card-body">펼쳐질 큰 글자 설명 (원하면 맨앞에 <span class="ld-card-vis"><canvas class="endc"></canvas></span>)</span>
      </button>
      … × 3장
    </div>
    <button class="ld-curious" type="button" aria-expanded="false">
      <span class="ld-card-plus">+</span>
      <span class="ld-curious-title">다음 시간 궁금증</span>
      <span class="ld-curious-body">다음 시간에 이어질 질문</span>
    </button>
  </div>
</section>
```

동작(과학 수업 `science` 저장소의 정리 3카드와 같은 규칙):
1. 들어오면 닫힌 카드 3장만 보이고, **다음에 누를 카드가 노란 테두리로 깜박**이며 그 뒤 카드는 흐리게 보인다.
2. 카드(또는 키보드 `→`)를 누르면 모션그래픽·큰 글자 설명이 펼쳐진다.
3. 3장을 다 연 뒤 한 번 더 `→`/카드를 누르면 **다음 시간 궁금증**이 열리고, 그다음부터 `→` 는 다음 장으로 넘어간다.
4. 연 상태는 다시 들어와도 유지된다.

### 슬라이드 기본 조각

```html
<section class="ld-slide" data-title="도입">
  <div class="ld-inner top">
    <header class="ld-shead">
      <span class="ld-kicker"><span class="ld-dot"></span>02 · 도입</span>
      <h2 class="ld-h2">제목</h2>
      <p class="ld-lead">한 줄 안내</p>
    </header>
    <div class="ld-panel">…</div>
    <span class="ld-chip">칩</span>
    <button class="ld-btn" type="button">버튼</button>
  </div>
  <canvas class="ld-bg"></canvas>   <!-- 표지 배경 모션 자리 -->
</section>
```

- `<html>` 의 `data-exp`(상단 바 제목) · `data-home`(기본 `../../index.html`) · `<body data-cat="light|force|matter|bio">` 로 색이 정해진다.
- 넘김 동작을 막아야 하는 조작 요소에는 `data-no-nav` 또는 `.ld-nonav` 클래스를 준다.
  (버튼·링크·입력창은 자동으로 넘김에서 제외된다.)
- 가로 스크롤 목록은 `.ld-hscroll` 을 주면 스와이프 넘김에서 빠진다.

---

## 4. 완성 차시 — #01 푸아송 스팟 (아라고 스팟)

`labs/01-poisson-spot/index.html` — 45분 11페이지 모션 랩. 허브 카드 `#01` 이 `▶ 실행` 으로 열린다.
라이브: https://pjk5411.github.io/lab-deck/labs/01-poisson-spot/

| 쪽 | 내용 |
| --- | --- |
| 01 표지 | 암실 모션그래픽(레이저·원형 장애물·스크린 그림자, 패럴랙스) + 생각 열기 질문 (스팟 단서 없음) |
| 02 도입 | 1818년 파리 과학아카데미 내기 — 푸아송의 반박 → 아라고의 실험 반전 (SVG 3컷) |
| 03 예상 | 3지선다 → `[결과 확인]` 을 눌러야만 스팟 결과 공개 |
| 04 실제 실험 | `🔬 실험실 정석 ↔ 🏠 집에서 5분 대체품` 스위치 · 광학 배치도 SVG Draw-on · 동전이 안 되는 이유 · 4단계 · 꿀팁 · 안전 수칙 |
| 05 시뮬레이션 | 캔버스 암실 광학 벤치 — 빔 넓이/구슬/스크린 거리 슬라이더 + 캔버스 드래그 + 650/532 nm · `입자설 예측 ↔ 파동 실제` · 스크린 정면 회절무늬(Airy) 실시간 |
| 06 원리 ① | 회절 정의 + 물결·빛 회절 비교 모션 캔버스 |
| 07 원리 ② | 가장자리 7점 → 정중앙 Draw-on 광선 · Focus Dimming · Δ = 0 보강간섭 vs 벗어난 점 Δ ≈ 0.6λ 상쇄 (실시간 밝기 %) |
| 08 확인 문제 | 찌그러진 사각형 판 → 정답은 누른 뒤 공개 |
| 09 미니게임 | 암실 스팟 세팅 챌린지 — 1분 타이머 · 4변인 조절 · Spring 팝업 · 최고 기록(localStorage) |
| 10 서술·도전 | 4모드별 맞춤 질문·활동(서술형·어림 계산 3미션·연수 활동 설계·청중 활동) |
| 11 정리 3카드 | ①②③ 순차 열기(노란 깜박임) + `#02 레이저 머리카락 단일슬릿` 궁금증 연결 + 저작권 |

- 4모드마다 각 페이지의 설명·발문·깊이가 `data-modes` 블록으로 바뀐다. 수식 기호 `$` 는 쓰지 않고 `Δ`, `λ` 등 유니코드만 사용. 화면·문서에 학교 이름 없음.

## 5. 검수 기록

- `downloads/lab-deck/` — `390×740` · `1024×768` · `1280×800` 스크린샷과 `verify_result.json` (허브 · 모달 · 랜덤 픽 · 템플릿 · 미니앱)
- `downloads/lab-deck/01-poisson/` — #01 차시 스크린샷(`v390-*` · `v1024-*` · `v1280-*`)과 `verify_result.json` (11페이지 × 4모드 전수 레이아웃 감사 · 상호작용 98개 체크 통과)
- #01 검수: `python3 work/lab-deck/tools/verify_01.py` — 390·1024·1280에서 콘솔 에러 0, 가로 넘침·글자 넘침·글자 겹침 0, 시뮬레이션·드래그·게임 100점·타이머 종료·정리 3카드 동작 확인
- `live_check.json` · `live-*.png` — 라이브 GitHub Pages URL 스모크 검수 결과
- 검수 스크립트: `work/lab-deck/tools/verify.py` (Playwright Chromium. 이 환경에서는 `LD_LIBRARY_PATH=/workspace/.libs/root/usr/lib/x86_64-linux-gnu` 를 붙여 실행)
- 피클 미니앱: `mini-apps/lab-deck/index.html` — `mini-app create` 등록 완료(id `a91cd432-c094-4338-87fd-323108c8ed02`, 아이콘 🧪).
  미니앱 빌드에서는 클립보드 API가 없으므로 복사 버튼 대신 **길게 눌러 복사할 수 있는 요청 문구(`#reqText`) + `prompt:` 요청 링크**가 들어간다.
