/*! 재국 님 실험 덱 (Lab Deck) — 75종 메타데이터
 *  생성: tools/build_data.py ← downloads/노션-과학실험-HTML-제작-목록표.md
 *  실험을 완성하면 해당 항목의 status 를 'ready' 로 바꾼다.
 */
window.LAB_DECK = {
  "meta": {
    "title": "재국 님 실험 덱 (Lab Deck)",
    "short": "실험 덱",
    "tagline": "노션에 쌓인 75종 과학 실험을 수업·영재·연수·강의, 4개 무대에서 바로 꺼내 쓰는 런처",
    "total": 75,
    "copyright": "© 2026 P·J/K 과학 박재국 · All rights reserved.",
    "updated": "2026-12-20",
    "sourceList": "downloads/노션-과학실험-HTML-제작-목록표.md"
  },
  "categories": [
    {
      "key": "light",
      "no": 1,
      "emoji": "🔴",
      "label": "빛·양자",
      "full": "빛 · 레이저 · 파동 · 양자",
      "color": "#ff6b81",
      "soft": "rgba(255,107,129,.16)"
    },
    {
      "key": "force",
      "no": 2,
      "emoji": "⚡",
      "label": "힘·유체",
      "full": "힘 · 에너지 · 유체 · 공중부양",
      "color": "#35d0ff",
      "soft": "rgba(53,208,255,.16)"
    },
    {
      "key": "matter",
      "no": 3,
      "emoji": "🔥",
      "label": "전기·물질",
      "full": "전기 · 자기 · 열 · 물질 · 화학",
      "color": "#ffb020",
      "soft": "rgba(255,176,32,.16)"
    },
    {
      "key": "bio",
      "no": 4,
      "emoji": "🧬",
      "label": "생명·우주·융합",
      "full": "생명 · 지구 · 우주 · 융합/창의",
      "color": "#4ade80",
      "soft": "rgba(74,222,128,.16)"
    }
  ],
  "modes": [
    {
      "key": "class",
      "emoji": "🏫",
      "label": "수업",
      "chip": "수업",
      "point": "45분 정규 수업 — 도입·예상·실험·시뮬레이션·확인 문제·정리 3카드 흐름으로 차근차근"
    },
    {
      "key": "genius",
      "emoji": "🔭",
      "label": "영재",
      "chip": "영재",
      "point": "영재 심화 — 원리 ①·②와 서술·도전에서 탐구 질문을 더 깊게"
    },
    {
      "key": "training",
      "emoji": "👩‍🏫",
      "label": "교사연수",
      "chip": "연수",
      "point": "교사 연수 — 오개념 교정 포인트와 시연 팁, 집 대체 준비물을 크게 띄워 설명"
    },
    {
      "key": "lecture",
      "emoji": "🎤",
      "label": "대중강의",
      "chip": "강의",
      "point": "대중 강의 — 표지 배경 모션과 시뮬레이션으로 첫 30초 시선을 잡기"
    }
  ],
  "standardPages": [
    {
      "no": 1,
      "key": "cover",
      "title": "표지",
      "hint": "배경 모션 + 실험 제목"
    },
    {
      "no": 2,
      "key": "intro",
      "title": "도입",
      "hint": "오늘 풀 질문 던지기"
    },
    {
      "no": 3,
      "key": "predict",
      "title": "예상",
      "hint": "결과 예측 + 이유 쓰기"
    },
    {
      "no": 4,
      "key": "experiment",
      "title": "실제 실험",
      "hint": "실험실 ↔ 집 대체 준비물"
    },
    {
      "no": 5,
      "key": "sim",
      "title": "시뮬레이션",
      "hint": "직접 조작해 보기"
    },
    {
      "no": 6,
      "key": "principle1",
      "title": "원리 ①",
      "hint": "왜 그럴까"
    },
    {
      "no": 7,
      "key": "principle2",
      "title": "원리 ②",
      "hint": "한 겹 더 깊이"
    },
    {
      "no": 8,
      "key": "check",
      "title": "확인 문제",
      "hint": "누른 뒤 정답 공개"
    },
    {
      "no": 9,
      "key": "game",
      "title": "미니게임",
      "hint": "놀이로 굳히기"
    },
    {
      "no": 10,
      "key": "challenge",
      "title": "서술·도전",
      "hint": "내 말로 정리 + 심화 미션"
    },
    {
      "no": 11,
      "key": "end",
      "title": "정리 3카드",
      "hint": "오늘 배운 것 3장 + 다음 궁금증"
    }
  ],
  "counts": {
    "categories": {
      "light": 19,
      "force": 22,
      "matter": 16,
      "bio": 18
    },
    "targets": {
      "genius": 29,
      "training": 22,
      "lecture": 28,
      "class": 56
    },
    "homeReady": 46,
    "pending": 75,
    "ready": 0
  },
  "experiments": [
    {
      "id": "01",
      "number": 1,
      "title": "푸아송 스팟 (아라고 스팟)",
      "category": "light",
      "source": "시도해볼 실험",
      "targets": [
        "genius",
        "training",
        "lecture"
      ],
      "homeReady": false,
      "motionPoint": "원형 장애물 뒤 정중앙 밝은 점 회절·보강간섭 시뮬",
      "status": "pending",
      "url": "labs/01-poisson-spot/index.html"
    },
    {
      "id": "02",
      "number": 2,
      "title": "레이저 머리카락 단일슬릿",
      "category": "light",
      "source": "교사 연수",
      "targets": [
        "class",
        "training",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "머리카락 굵기별 벽면 회절무늬 간격 변화",
      "status": "pending",
      "url": "labs/02-laser-hair-single-slit/index.html"
    },
    {
      "id": "03",
      "number": 3,
      "title": "샤프심 3개 이중슬릿",
      "category": "light",
      "source": "교사 연수·자료 보관소",
      "targets": [
        "class",
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "샤프심 틈 통과 빛의 보강·상쇄 간섭 패턴",
      "status": "pending",
      "url": "labs/03-pencil-lead-double-slit/index.html"
    },
    {
      "id": "04",
      "number": 4,
      "title": "손가락으로 빛을 휘게 하는 법",
      "category": "light",
      "source": "시도해볼 실험",
      "targets": [
        "genius",
        "training",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "망막 앞 초점·반쪽 가림에 의한 배경 휘어짐 원리",
      "status": "pending",
      "url": "labs/04-bend-light-with-fingers/index.html"
    },
    {
      "id": "05",
      "number": 5,
      "title": "와인잔으로 배우는 양자역학",
      "category": "light",
      "source": "자료 보관소",
      "targets": [
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "정상파·공명과 양자화(불연속 에너지) 연결 모션",
      "status": "pending",
      "url": "labs/05-wine-glass-quantum/index.html"
    },
    {
      "id": "06",
      "number": 6,
      "title": "홀로그램 제작 및 시청",
      "category": "light",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "4면 피라미드 반사·가상 입체상 형성 원리",
      "status": "pending",
      "url": "labs/06-hologram-pyramid/index.html"
    },
    {
      "id": "07",
      "number": 7,
      "title": "재귀반사 실험",
      "category": "light",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "들어온 방향으로 되돌아가는 광선 경로 & 생활 적용",
      "status": "pending",
      "url": "labs/07-retroreflection/index.html"
    },
    {
      "id": "08",
      "number": 8,
      "title": "유리컵 물 굴절·전반사 레이저",
      "category": "light",
      "source": "시도해볼 실험·연수",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "입사각 조절에 따른 임계각·전반사 경로 변화",
      "status": "pending",
      "url": "labs/08-glass-water-total-reflection/index.html"
    },
    {
      "id": "09",
      "number": 9,
      "title": "수정 유리구슬 빛 분산·원형 무지개",
      "category": "light",
      "source": "시도해볼 실험·연수",
      "targets": [
        "genius",
        "training"
      ],
      "homeReady": false,
      "motionPoint": "구슬 내부 1·2차 굴절·반사 및 360° 원형 무지개",
      "status": "pending",
      "url": "labs/09-crystal-ball-rainbow/index.html"
    },
    {
      "id": "10",
      "number": 10,
      "title": "2차 무지개(51°)·알렉산더 어두운 띠·코스틱",
      "category": "light",
      "source": "시도해볼 실험",
      "targets": [
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "42°·51° 물방울 광선 집중(코스틱)과 어두운 띠",
      "status": "pending",
      "url": "labs/10-secondary-rainbow-alexander/index.html"
    },
    {
      "id": "11",
      "number": 11,
      "title": "투명 유리컵 물+우유 산란 (노을 원리)",
      "category": "light",
      "source": "시도해볼 실험",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "우유 방울 농도별 파란 산란광 vs 붉은 투과광",
      "status": "pending",
      "url": "labs/11-milk-scattering-sunset/index.html"
    },
    {
      "id": "12",
      "number": 12,
      "title": "자외선 손전등·허셜 적외선·리터 자외선",
      "category": "light",
      "source": "시도해볼 실험",
      "targets": [
        "class",
        "genius"
      ],
      "homeReady": false,
      "motionPoint": "가시광선 바깥 전자기파(열선·형광) 스펙트럼 탐험",
      "status": "pending",
      "url": "labs/12-uv-ir-spectrum/index.html"
    },
    {
      "id": "13",
      "number": 13,
      "title": "볼록·오목렌즈 상 만들기 & 눈 초점",
      "category": "light",
      "source": "수업 활동지·연수",
      "targets": [
        "class",
        "genius"
      ],
      "homeReady": true,
      "motionPoint": "거리별 정립·도립상 작도 및 수정체 두께 조절",
      "status": "pending",
      "url": "labs/13-lens-image-eye/index.html"
    },
    {
      "id": "14",
      "number": 14,
      "title": "볼록·오목거울 & 자동차 사이드미러",
      "category": "light",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "사각지대 비교 & 광선 반사 시야각 체험",
      "status": "pending",
      "url": "labs/14-mirror-sideview/index.html"
    },
    {
      "id": "15",
      "number": 15,
      "title": "평면거울 반사·얼굴 조합·빛의 삼원색",
      "category": "light",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "두 사람 얼굴 합성 거울 원리 & RGB 합성",
      "status": "pending",
      "url": "labs/15-plane-mirror-rgb/index.html"
    },
    {
      "id": "16",
      "number": 16,
      "title": "보는 방향에 따라 움직이는 입체 고양이",
      "category": "light",
      "source": "자료 보관소",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "시점 이동에 따른 착시(오목 가면 원리)",
      "status": "pending",
      "url": "labs/16-moving-cat-illusion/index.html"
    },
    {
      "id": "17",
      "number": 17,
      "title": "파동 소리 (틱톡 도레미 챌린지)",
      "category": "light",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "진동수(높낮이)·진폭(크기)·파형(음색) 실시간 파동",
      "status": "pending",
      "url": "labs/17-sound-wave-doremi/index.html"
    },
    {
      "id": "18",
      "number": 18,
      "title": "빛의 성질 (북부영재과학)",
      "category": "light",
      "source": "자료 보관소",
      "targets": [
        "genius"
      ],
      "homeReady": false,
      "motionPoint": "영재반 심화 빛 종합 탐구 모듈",
      "status": "pending",
      "url": "labs/18-light-genius-course/index.html"
    },
    {
      "id": "19",
      "number": 19,
      "title": "삼광사 팔면구층 대보탑 빛 분산",
      "category": "light",
      "source": "inbox",
      "targets": [
        "lecture"
      ],
      "homeReady": false,
      "motionPoint": "실생활 건축·조명 속 빛 분산 관찰 사례",
      "status": "pending",
      "url": "labs/19-samgwangsa-dispersion/index.html"
    },
    {
      "id": "20",
      "number": 20,
      "title": "층류 풍선 실험",
      "category": "force",
      "source": "교사 연수",
      "targets": [
        "class",
        "training",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "난류 vs 층류(얼어붙은 물줄기) 유선·점성 비교",
      "status": "pending",
      "url": "labs/20-laminar-balloon/index.html"
    },
    {
      "id": "21",
      "number": 21,
      "title": "코안다 효과 vs 베르누이 (손바닥 호 불기)",
      "category": "force",
      "source": "교사 연수",
      "targets": [
        "genius",
        "training",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "“단열팽창 X, 주변 공기 유입 O” 오개념 교정 모션",
      "status": "pending",
      "url": "labs/21-coanda-vs-bernoulli/index.html"
    },
    {
      "id": "22",
      "number": 22,
      "title": "라이터 불꽃 공중부양",
      "category": "force",
      "source": "시도해볼 실험",
      "targets": [
        "genius",
        "training",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "연소·기체 흐름·양력/압력차 시각화",
      "status": "pending",
      "url": "labs/22-lighter-flame-levitation/index.html"
    },
    {
      "id": "23",
      "number": 23,
      "title": "공중부양 (공기·물·음파)",
      "category": "force",
      "source": "교사 연수",
      "targets": [
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "유체·정상파로 중력을 이기는 3가지 부양 원리",
      "status": "pending",
      "url": "labs/23-levitation-air-water-sound/index.html"
    },
    {
      "id": "24",
      "number": 24,
      "title": "미스터리 튜브 (Decoding the X-string)",
      "category": "force",
      "source": "시도해볼·교사 연수",
      "targets": [
        "class",
        "genius",
        "training"
      ],
      "homeReady": false,
      "motionPoint": "검은 튜브 속 끈 연결 가설 세우기·검증 인터랙티브",
      "status": "pending",
      "url": "labs/24-mystery-tube-x-string/index.html"
    },
    {
      "id": "25",
      "number": 25,
      "title": "기압 실험 (신문지·나무젓가락)",
      "category": "force",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "넓은 면적 대기압 합력 vs 빠른 타격 관성",
      "status": "pending",
      "url": "labs/25-air-pressure-newspaper/index.html"
    },
    {
      "id": "26",
      "number": 26,
      "title": "역학적 에너지 (농구공 매달아)",
      "category": "force",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "코앞에서 놓아도 되돌아와 부딪히지 않는 에너지 보존",
      "status": "pending",
      "url": "labs/26-mechanical-energy-basketball/index.html"
    },
    {
      "id": "27",
      "number": 27,
      "title": "역학적 에너지 과자 미션",
      "category": "force",
      "source": "수업 활동지·연수",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "위치·운동에너지 전환 트랙 설계 시뮬",
      "status": "pending",
      "url": "labs/27-mechanical-energy-snack/index.html"
    },
    {
      "id": "28",
      "number": 28,
      "title": "스틱밤 (탄성력 연쇄 폭발)",
      "category": "force",
      "source": "수업 활동지·연수",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": false,
      "motionPoint": "나무막대 휨(탄성에너지 저장) → 연쇄 방출 모션",
      "status": "pending",
      "url": "labs/28-stick-bomb/index.html"
    },
    {
      "id": "29",
      "number": 29,
      "title": "고무줄 협력 컵 쌓기 (탄성력)",
      "category": "force",
      "source": "수업 활동지·연수",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "장력 합력 방향에 따른 컵 이동 제어",
      "status": "pending",
      "url": "labs/29-rubber-band-cup-stack/index.html"
    },
    {
      "id": "30",
      "number": 30,
      "title": "30cm 자 · 종이잡기 · 1N 맞춰라",
      "category": "force",
      "source": "수업 활동지·연수",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "1N(약 102g) 힘 감각 & 낙하·반응속도 체험",
      "status": "pending",
      "url": "labs/30-ruler-drop-1newton/index.html"
    },
    {
      "id": "31",
      "number": 31,
      "title": "떠오르는 색종이 무게중심",
      "category": "force",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "genius"
      ],
      "homeReady": true,
      "motionPoint": "무게중심·지지면·복원력 균형 시각화",
      "status": "pending",
      "url": "labs/31-floating-paper-balance/index.html"
    },
    {
      "id": "32",
      "number": 32,
      "title": "부력 실험",
      "category": "force",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "잠긴 부피·유체 밀도에 따른 부력 크기 실시간 계산",
      "status": "pending",
      "url": "labs/32-buoyancy/index.html"
    },
    {
      "id": "33",
      "number": 33,
      "title": "마찰력 대박 실험 (책 겹치기 등)",
      "category": "force",
      "source": "수업 활동지·시도",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "접촉면 수직항력 증가에 따른 마찰력 급증 원리",
      "status": "pending",
      "url": "labs/33-friction-book-stack/index.html"
    },
    {
      "id": "34",
      "number": 34,
      "title": "풍선 안 터짐 & 풍선 2개 연결",
      "category": "force",
      "source": "시도해볼·교사 연수",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "테이프(응력 분산) & 작은 풍선→큰 풍선 공기 이동(압력차)",
      "status": "pending",
      "url": "labs/34-balloon-tape-two-balloons/index.html"
    },
    {
      "id": "35",
      "number": 35,
      "title": "표면장력 6종 (물+에탄올·클립·물개비)",
      "category": "force",
      "source": "시도해볼·교사 연수",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "분자 인력 깨짐(에탄올)·후춧가루 퍼짐 모션",
      "status": "pending",
      "url": "labs/35-surface-tension-6/index.html"
    },
    {
      "id": "36",
      "number": 36,
      "title": "오줌싸개 인형",
      "category": "force",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "열팽창·기압차에 의한 물 분출 원리",
      "status": "pending",
      "url": "labs/36-peeing-doll/index.html"
    },
    {
      "id": "37",
      "number": 37,
      "title": "텀블윙 & 무선조종 종이비행기",
      "category": "force",
      "source": "교사 연수·자료 보관소",
      "targets": [
        "class",
        "genius"
      ],
      "homeReady": true,
      "motionPoint": "양력·받음각·종이비행기 체공 궤적 시뮬",
      "status": "pending",
      "url": "labs/37-tumblewing-paper-plane/index.html"
    },
    {
      "id": "38",
      "number": 38,
      "title": "그래비트랙스",
      "category": "force",
      "source": "수업 활동지·연수",
      "targets": [
        "class",
        "genius"
      ],
      "homeReady": false,
      "motionPoint": "트랙 경사·충돌에 따른 운동량·에너지 전환",
      "status": "pending",
      "url": "labs/38-gravitrax/index.html"
    },
    {
      "id": "39",
      "number": 39,
      "title": "마우스트랩 영재수업 연수",
      "category": "force",
      "source": "자료 보관소",
      "targets": [
        "genius",
        "training"
      ],
      "homeReady": false,
      "motionPoint": "지레·탄성·연쇄반응 영재 탐구 프로젝트",
      "status": "pending",
      "url": "labs/39-mousetrap-genius/index.html"
    },
    {
      "id": "40",
      "number": 40,
      "title": "일회용 스포이트 물 표면·우유 도넛·드라이아이스",
      "category": "force",
      "source": "시도해볼 실험",
      "targets": [
        "genius",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "유체 경계면·와류(소용돌이 고리) 시각화",
      "status": "pending",
      "url": "labs/40-dropper-milk-ring-vortex/index.html"
    },
    {
      "id": "41",
      "number": 41,
      "title": "중력사진전 예시",
      "category": "force",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "착시·중력 방향을 활용한 창의 과학 사진 가이드",
      "status": "pending",
      "url": "labs/41-gravity-photo/index.html"
    },
    {
      "id": "42",
      "number": 42,
      "title": "정전기 유도 (물·빨대 인력, 스테이플러심 척력)",
      "category": "matter",
      "source": "시도해볼 실험",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "전하 이동에 따른 인력·척력 실시간 시각화",
      "status": "pending",
      "url": "labs/42-static-induction/index.html"
    },
    {
      "id": "43",
      "number": 43,
      "title": "자석 · 고무자석 내부 · 네오디뮴 극 찾기",
      "category": "matter",
      "source": "교사 연수",
      "targets": [
        "class",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "자기력선·할바흐 배열(고무자석 한쪽만 붙는 이유)",
      "status": "pending",
      "url": "labs/43-magnets-rubber-magnet/index.html"
    },
    {
      "id": "44",
      "number": 44,
      "title": "전기와 자기 과학자되기 (북부영재과학)",
      "category": "matter",
      "source": "수업 활동지·보관소",
      "targets": [
        "genius"
      ],
      "homeReady": false,
      "motionPoint": "전류·자기장·전자기 유도 심화 탐구",
      "status": "pending",
      "url": "labs/44-electricity-magnetism-genius/index.html"
    },
    {
      "id": "45",
      "number": 45,
      "title": "멀티미터 전압·내부저항·LED·도통테스트",
      "category": "matter",
      "source": "교사 연수",
      "targets": [
        "class",
        "genius",
        "training"
      ],
      "homeReady": false,
      "motionPoint": "가상 멀티미터로 회로 찍어보며 전압·저항 읽기",
      "status": "pending",
      "url": "labs/45-multimeter-led/index.html"
    },
    {
      "id": "46",
      "number": 46,
      "title": "유전율 · 비유전율 · 콘덴서 전기용량",
      "category": "matter",
      "source": "시도해볼 실험",
      "targets": [
        "genius"
      ],
      "homeReady": false,
      "motionPoint": "유전체 유무에 따른 전하 저장량 비교",
      "status": "pending",
      "url": "labs/46-permittivity-capacitor/index.html"
    },
    {
      "id": "47",
      "number": 47,
      "title": "불꽃 반응 실험",
      "category": "matter",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "금속 원소별 전자 에너지 준위 이동 & 고유 불꽃색",
      "status": "pending",
      "url": "labs/47-flame-color-test/index.html"
    },
    {
      "id": "48",
      "number": 48,
      "title": "샴푸바 만들기",
      "category": "matter",
      "source": "자료 보관소",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "계면활성제(친수성·소수성) 기름때 제거 모션",
      "status": "pending",
      "url": "labs/48-shampoo-bar/index.html"
    },
    {
      "id": "49",
      "number": 49,
      "title": "물질의 성질 밀도탑 만들기",
      "category": "matter",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "층별 밀도(g/cm³) 계산 & 물체 가라앉기 시뮬",
      "status": "pending",
      "url": "labs/49-density-tower/index.html"
    },
    {
      "id": "50",
      "number": 50,
      "title": "금속구 · 바이메탈",
      "category": "matter",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "열팽창률 차이에 의한 휨 방향 실시간 확인",
      "status": "pending",
      "url": "labs/50-metal-ball-bimetal/index.html"
    },
    {
      "id": "51",
      "number": 51,
      "title": "비열 & 열평형",
      "category": "matter",
      "source": "수업 활동지·보관소",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "물 vs 모래 온도 변화 & 입자 운동에너지 평형",
      "status": "pending",
      "url": "labs/51-specific-heat-equilibrium/index.html"
    },
    {
      "id": "52",
      "number": 52,
      "title": "기체의 확산 & 운동장 수업 물질의 상태 변화",
      "category": "matter",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "온도별 분자 확산 속도 & 상태 변화 입자 배열",
      "status": "pending",
      "url": "labs/52-gas-diffusion-state-change/index.html"
    },
    {
      "id": "53",
      "number": 53,
      "title": "이온의 확인 — 앙금 생성 실험",
      "category": "matter",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "양이온·음이온 조합별 앙금 색·반응식 테스트",
      "status": "pending",
      "url": "labs/53-precipitate-ions/index.html"
    },
    {
      "id": "54",
      "number": 54,
      "title": "수소 기체 확인 (퍽 소리)",
      "category": "matter",
      "source": "inbox",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "연소 반응 & 기체 포집 확인 실험 가이드",
      "status": "pending",
      "url": "labs/54-hydrogen-pop/index.html"
    },
    {
      "id": "55",
      "number": 55,
      "title": "커피믹스 분리 (혼합물 분리)",
      "category": "matter",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "용해도·거름·추출에 의한 성분 분리",
      "status": "pending",
      "url": "labs/55-coffee-mix-separation/index.html"
    },
    {
      "id": "56",
      "number": 56,
      "title": "원자·분자 모형 앵두콘 & 물질의 구성 방탈출",
      "category": "matter",
      "source": "수업 활동지·보관소",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "원소 조합 분자 조립 & 방탈출 퍼즐",
      "status": "pending",
      "url": "labs/56-molecule-candy-escape/index.html"
    },
    {
      "id": "57",
      "number": 57,
      "title": "셀룰로오스 종이 살아 움직이는 물고기",
      "category": "matter",
      "source": "시도해볼 실험",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "모세관 현상·팽윤에 의한 종이 굽힘 원리",
      "status": "pending",
      "url": "labs/57-paper-fish-cellulose/index.html"
    },
    {
      "id": "58",
      "number": 58,
      "title": "한천 조각 실험 (세포 크기와 물질 교환)",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "한천 크기별 표면적/부피 비 & 염색약 침투 속도",
      "status": "pending",
      "url": "labs/58-agar-cell-size/index.html"
    },
    {
      "id": "59",
      "number": 59,
      "title": "식물과 에너지 — 광합성 잎 실험",
      "category": "bio",
      "source": "수업 활동지·보관소",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "빛 세기·CO₂ 농도별 기포 발생 & 녹말 검출",
      "status": "pending",
      "url": "labs/59-photosynthesis-leaf/index.html"
    },
    {
      "id": "60",
      "number": 60,
      "title": "영양소 검출",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "시약(아이오딘·베네딕트 등) 색 변화 가상 실험실",
      "status": "pending",
      "url": "labs/60-nutrient-test/index.html"
    },
    {
      "id": "61",
      "number": 61,
      "title": "지니얼리 호러 방탈출 (염색체·DNA·유전자)",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "DNA 추출·염색체·체세포/생식세포 분열 비교",
      "status": "pending",
      "url": "labs/61-dna-escape-room/index.html"
    },
    {
      "id": "62",
      "number": 62,
      "title": "분리의 법칙 · 생식세포 · 스핀 Rr",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "멘델 유전 확률 룰렛 & 자손 표현형 비율",
      "status": "pending",
      "url": "labs/62-mendel-spin-rr/index.html"
    },
    {
      "id": "63",
      "number": 63,
      "title": "질량의 기원",
      "category": "bio",
      "source": "inbox",
      "targets": [
        "genius",
        "lecture"
      ],
      "homeReady": false,
      "motionPoint": "힉스 장·질량-에너지 등가 개념 비유 모션",
      "status": "pending",
      "url": "labs/63-origin-of-mass/index.html"
    },
    {
      "id": "64",
      "number": 64,
      "title": "달에서 살아남기 (행성 체험)",
      "category": "bio",
      "source": "수업 활동지·연수·보관소",
      "targets": [
        "class",
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "달 환경(진공·중력 1/6·일교차) 생존 물품 우선순위 시뮬",
      "status": "pending",
      "url": "labs/64-survive-on-moon/index.html"
    },
    {
      "id": "65",
      "number": 65,
      "title": "보이저호 골든레코드",
      "category": "bio",
      "source": "자료 보관소",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "태양계 위치 펄사 지도 & 인류 메시지 해독 체험",
      "status": "pending",
      "url": "labs/65-voyager-golden-record/index.html"
    },
    {
      "id": "66",
      "number": 66,
      "title": "판게아 — 베게너의 일기",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "대륙 퍼즐 맞추기 & 화석·지질 연결 증거",
      "status": "pending",
      "url": "labs/66-pangea-wegener/index.html"
    },
    {
      "id": "67",
      "number": 67,
      "title": "지구 내부 구조 만들기 & 지진대·화산대",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": true,
      "motionPoint": "지진파(P파·S파) 통과 & 판 경계 지도",
      "status": "pending",
      "url": "labs/67-earth-interior-structure/index.html"
    },
    {
      "id": "68",
      "number": 68,
      "title": "암석 관찰 & 광물·암석 인포그래픽",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class"
      ],
      "homeReady": false,
      "motionPoint": "화성암·퇴적암·변성암 생성 조건 & 결정 크기",
      "status": "pending",
      "url": "labs/68-rocks-minerals/index.html"
    },
    {
      "id": "69",
      "number": 69,
      "title": "찻잎의 역설 (아인슈타인 강물 굽는 이유)",
      "category": "bio",
      "source": "inbox",
      "targets": [
        "genius",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "원심력·바닥 마찰·2차 순환류에 의한 침식·퇴적",
      "status": "pending",
      "url": "labs/69-tea-leaf-paradox/index.html"
    },
    {
      "id": "70",
      "number": 70,
      "title": "일주운동 (영월·단양)",
      "category": "bio",
      "source": "inbox",
      "targets": [
        "class",
        "lecture"
      ],
      "homeReady": false,
      "motionPoint": "시간 경과별 별자리 일주 궤적 타임랩스 시뮬",
      "status": "pending",
      "url": "labs/70-diurnal-motion/index.html"
    },
    {
      "id": "71",
      "number": 71,
      "title": "대한민국 창의력 챔피언대회 · 과자 위치에너지",
      "category": "bio",
      "source": "수업 활동지·연수",
      "targets": [
        "genius",
        "training"
      ],
      "homeReady": true,
      "motionPoint": "창의 문제해결 미션 조건 시뮬레이터",
      "status": "pending",
      "url": "labs/71-creativity-champion-snack/index.html"
    },
    {
      "id": "72",
      "number": 72,
      "title": "과학적 합의 도출 — 자비에르씨의 죽음",
      "category": "bio",
      "source": "수업 활동지 DB",
      "targets": [
        "class",
        "genius"
      ],
      "homeReady": false,
      "motionPoint": "단서 조합 추리형 과학 탐구 보드",
      "status": "pending",
      "url": "labs/72-scientific-consensus-xavier/index.html"
    },
    {
      "id": "73",
      "number": 73,
      "title": "반응속도 테스트 · 돈 1만 원 잡기",
      "category": "bio",
      "source": "교사 연수",
      "targets": [
        "class",
        "training",
        "lecture"
      ],
      "homeReady": true,
      "motionPoint": "시각 자극→대뇌→척수→근육 반응 시간 측정(cm↔초)",
      "status": "pending",
      "url": "labs/73-reaction-time-money/index.html"
    },
    {
      "id": "74",
      "number": 74,
      "title": "오일러 공식 시각화 실험",
      "category": "bio",
      "source": "inbox",
      "targets": [
        "genius",
        "lecture"
      ],
      "homeReady": false,
      "motionPoint": "복소평면 회전과 파동 함수의 연결",
      "status": "pending",
      "url": "labs/74-euler-formula/index.html"
    },
    {
      "id": "75",
      "number": 75,
      "title": "AI 퀵드로우 신경망 학습 & 빛의 발생원리 광원",
      "category": "bio",
      "source": "교사 연수·보관소",
      "targets": [
        "genius",
        "training"
      ],
      "homeReady": false,
      "motionPoint": "신경망 패턴 인식 & 광원 에너지 방출 원리",
      "status": "pending",
      "url": "labs/75-ai-quickdraw-light/index.html"
    }
  ]
};
