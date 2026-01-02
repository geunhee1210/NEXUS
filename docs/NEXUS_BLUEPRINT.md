# 🏗️ NEXUS CREATIVE - 웹사이트 설계도 (Blueprint)

> **버전**: 2.0  
> **최종 업데이트**: 2026-01-02  
> **목적**: 향후 프로젝트 참고용 기술 문서

---

## 📁 프로젝트 구조

```
NEXUS/
├── index.html              # 메인 페이지 (Single Page Application)
├── main.js                 # 핵심 JavaScript (5,800+ lines)
├── styles.css              # 메인 스타일시트 (4,700+ lines)
├── package.json            # 의존성 관리
├── railway.json            # Railway 배포 설정
│
├── 서비스 상세 페이지/
│   ├── 3d-web.html         # 3D Web Experience
│   ├── interactive.html    # Interactive Campaign
│   ├── motion.html         # Motion & Animation
│   └── ar-vr.html          # AR/VR Experience
│
├── service-page.css        # 서비스 페이지 공통 스타일
├── service-page.js         # 서비스 페이지 공통 스크립트
│
├── assets/                 # 이미지, 폰트 등
└── docs/                   # 문서
```

---

## 🛠️ 기술 스택

### 핵심 라이브러리

| 라이브러리 | 버전 | 용도 |
|-----------|------|------|
| **Three.js** | r128 | 3D 그래픽, WebGL 렌더링 |
| **GSAP** | 3.12.2 | 고급 애니메이션 |
| **ScrollTrigger** | 3.12.2 | 스크롤 기반 애니메이션 |
| **ScrollToPlugin** | 3.12.2 | 부드러운 스크롤 네비게이션 |

### CDN 링크

```html
<!-- Three.js -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<!-- GSAP -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollToPlugin.min.js"></script>
```

### 폰트

```html
<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<!-- Pretendard (한글) -->
<link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" rel="stylesheet">
```

---

## 🎨 디자인 시스템

### 색상 팔레트 (Cyberpunk Theme)

```css
:root {
    /* Primary Colors */
    --primary: #00f5ff;      /* 시안 - 메인 강조색 */
    --secondary: #ff00ff;    /* 마젠타 - 보조 강조색 */
    --accent: #ffff00;       /* 옐로우 - 포인트 */
    
    /* Backgrounds */
    --bg-dark: #0a0a0a;      /* 메인 배경 */
    --bg-darker: #050505;    /* 더 어두운 배경 */
    --bg-card: rgba(20, 20, 25, 0.9);  /* 카드 배경 */
    
    /* Text */
    --text-primary: #ffffff;
    --text-secondary: rgba(255, 255, 255, 0.7);
    --text-muted: rgba(255, 255, 255, 0.4);
    
    /* Gradients */
    --gradient-primary: linear-gradient(135deg, #00f5ff 0%, #ff00ff 50%, #ffff00 100%);
    --gradient-neon: linear-gradient(90deg, #00f5ff, #ff00ff, #00f5ff);
}
```

### 타이포그래피

```css
:root {
    --font-display: 'Orbitron', sans-serif;    /* 헤더, 숫자 */
    --font-body: 'Pretendard', 'Inter', sans-serif;  /* 본문 */
    --font-mono: 'Inter', monospace;           /* 코드, 번호 */
}
```

---

## 📑 섹션별 구조

### 1️⃣ Hero Section (`#hero`)

**특징:**
- Three.js 3D 그리드 배경
- 재귀적 공간 분할 (Recursive Space Partitioning) 건축물 패턴
- 글리치 타이틀 효과
- 통계 카운터 애니메이션

```html
<section id="hero" class="hero">
    <canvas id="hero-canvas"></canvas>           <!-- 3D 그리드 -->
    <div class="hero-grid-overlay"></div>        <!-- 그리드 오버레이 -->
    <div class="hero-content">
        <h1 class="hero-title">...</h1>
        <div class="hero-cta">...</div>
    </div>
    <div class="hero-stats">...</div>
</section>
```

**건축물 패턴 알고리즘 (main.js):**
```javascript
class Bound {
    divide() {
        if (this.d === 0) {
            this.createSkyline(g);      // 스카이라인
        } else if (this.d === 1) {
            // 패턴 랜덤 선택
            switch(pattern) {
                case 0: this.createWindows(g); break;
                case 1: this.createFloors(g); break;
                case 2: this.createTower(g); break;
                case 3: this.createModernBuilding(g); break;
            }
        }
    }
}
```

---

### 2️⃣ About Section (`#about`)

**특징:**
- Plexus 네트워크 배경 (연결선 애니메이션)
- 스킬 프로그레스 바
- 3D 캔버스 시각적 요소

```html
<section id="about" class="about">
    <canvas id="about-plexus-canvas"></canvas>  <!-- 플렉서스 배경 -->
    <canvas id="about-canvas"></canvas>          <!-- 3D 시각화 -->
    <div class="skills-container">...</div>
</section>
```

---

### 3️⃣ Team Section (`#team`)

**특징:**
- 3D 플립 카드 (앞/뒤)
- 기하학적 Three.js 배경
- 클릭 시 파동 애니메이션 + 사운드

```html
<section id="team" class="team">
    <canvas id="team-canvas"></canvas>
    <div class="team-card" data-role="ceo">
        <div class="card-3d-wrapper">
            <div class="card-3d">
                <div class="card-front">...</div>
                <div class="card-back">...</div>
            </div>
        </div>
    </div>
</section>
```

**클릭 사운드 시스템:**
```javascript
function playTeamQuadrantSound(quadrant) {
    const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    // 4분면별 다른 코드 재생
    const chords = {
        'top-left': [261.63, 329.63, 392.00],     // C major
        'top-right': [293.66, 369.99, 440.00],    // D major
        'bottom-left': [329.63, 415.30, 493.88],  // E major
        'bottom-right': [349.23, 440.00, 523.25]  // F major
    };
}
```

---

### 4️⃣ Services Section (`#services`)

**특징:**
- 4개의 회전 가능한 3D 큐브
- 캐릭터가 큐브를 자석처럼 끌어당김
- 공전 애니메이션 (다중 레이어)

```html
<section id="services" class="services">
    <canvas id="services-canvas"></canvas>
    <div class="services-grid four-col">
        <div class="service-cube-container" data-service="3d-web" data-color="#00f5ff">
            <canvas class="service-cube-canvas"></canvas>
        </div>
        <!-- 4개 큐브 -->
    </div>
</section>
```

**캐릭터 상호작용:**
```javascript
// ServicesCubes 클래스 내
if (spiritActive) {
    // 캐릭터 주변 공전
    const orbitRadius = 150 + layerIndex * 50;
    const orbitSpeed = 0.001 * (layerIndex + 1);
    // 자석 효과
    obj.userData.attracted = true;
}
```

---

### 5️⃣ Showreel / Journey Section (`#showreel`)

**특징:**
- 3D 파노라마 비디오 캐러셀
- Torus 토네이도 배경 애니메이션
- 드래그 인터랙션

```html
<section id="showreel" class="showreel">
    <canvas id="showreel-canvas"></canvas>
    <div class="video-carousel-3d">
        <div class="carousel-track" id="carouselTrack">
            <div class="carousel-card" data-index="0">
                <video muted loop playsinline>
                    <source src="..." type="video/mp4">
                </video>
            </div>
        </div>
    </div>
</section>
```

---

### 6️⃣ Works Section (`#works`)

**특징:**
- 플로팅 기하학적 도형 배경
- 호버 시 미리보기 효과
- 가로 스크롤 갤러리

```html
<section id="works" class="works">
    <canvas id="works-geometric-canvas"></canvas>
    <div class="works-gallery">
        <article class="work-item" data-category="E-Commerce">
            <div class="work-image">...</div>
            <div class="work-info">...</div>
        </article>
    </div>
</section>
```

---

### 7️⃣ Process Section (`#process`)

**특징:**
- 타임라인 진행 애니메이션
- 4단계 프로세스 카드
- 스크롤 연동 진행률

```html
<section id="process" class="process">
    <div class="process-timeline">
        <div class="timeline-line">
            <div class="timeline-progress"></div>
        </div>
        <div class="process-steps">
            <div class="process-step" data-step="1">...</div>
        </div>
    </div>
</section>
```

---

### 8️⃣ Contact Section (`#contact`)

**특징:**
- 인터랙티브 폼 애니메이션
- 성공/실패 피드백
- 3D 캔버스 배경

```html
<section id="contact" class="contact">
    <canvas id="contact-canvas"></canvas>
    <form class="contact-form" id="contactForm">
        <div class="form-group">
            <input type="text" required>
            <label>YOUR NAME</label>
            <div class="form-line"></div>
        </div>
    </form>
</section>
```

---

## 🎮 인터랙티브 요소

### 1. Global Spirit Character (전역 캐릭터)

```html
<div id="hero-character" class="hero-character spirit global-character">
    <div class="spirit-glow"></div>
    <div class="spirit-body">
        <div class="spirit-ear ear-left"></div>
        <div class="spirit-ear ear-right"></div>
        <div class="spirit-head">
            <div class="spirit-eye eye-left"></div>
            <div class="spirit-eye eye-right"></div>
        </div>
        <div class="spirit-tail">...</div>
    </div>
</div>
```

**조작법:**
- `←↑↓→`: 이동
- `Space`: 부스트

### 2. Custom Cursor

```html
<div class="cursor">
    <div class="cursor-dot"></div>
    <div class="cursor-circle"></div>
    <span class="cursor-text">EXPLORE</span>
</div>
```

### 3. Mouse Spotlight

```html
<div class="spotlight"></div>
```

### 4. Magnetic Button Effect

```javascript
document.querySelectorAll('.magnetic').forEach(el => {
    el.addEventListener('mousemove', (e) => {
        const rect = el.getBoundingClientRect();
        const x = e.clientX - rect.left - rect.width / 2;
        const y = e.clientY - rect.top - rect.height / 2;
        gsap.to(el, {
            x: x * 0.3,
            y: y * 0.3,
            duration: 0.3
        });
    });
});
```

---

## 📚 주요 JavaScript 클래스

### 1. Preloader
```javascript
class Preloader {
    init()              // 초기화
    simulateLoading()   // 로딩 시뮬레이션
    updateProgress()    // 진행률 업데이트
    hide()              // 숨기기
}
```

### 2. HeroCanvas (3D 그리드 + 건축물 패턴)
```javascript
class HeroCanvas {
    init()                  // Three.js 씬 초기화
    createGrid()            // 그리드 생성
    resetPartitions()       // 건축물 패턴 재생성 (클릭 시)
    updatePartitionLines()  // 파티션 라인 업데이트
    animate()               // 렌더 루프
}
```

### 3. Bound (재귀적 공간 분할)
```javascript
class Bound {
    divide()              // 분할 실행
    createSkyline()       // 스카이라인 패턴
    createWindows()       // 창문 패턴
    createFloors()        // 층 패턴
    createTower()         // 타워 패턴
    createModernBuilding() // 현대식 빌딩
    createWindowGrid()    // 창문 그리드
    reset()               // 초기화
}
```

### 4. ServicesCubes (3D 서비스 큐브)
```javascript
class ServicesCubes {
    init()              // 초기화
    createCube()        // 개별 큐브 생성
    handleInteraction() // 드래그/클릭 처리
    animate()           // 애니메이션 (캐릭터 공전 포함)
}
```

### 5. Navigation (네비게이션)
```javascript
class Navigation {
    init()              // 초기화
    handleScroll()      // 스크롤 처리
    toggleMenu()        // 모바일 메뉴 토글
    smoothScrollTo()    // 부드러운 스크롤 (GSAP)
}
```

### 6. VideoCarousel3D (비디오 캐러셀)
```javascript
class VideoCarousel3D {
    init()              // 초기화
    goToCard()          // 특정 카드로 이동
    handleDrag()        // 드래그 처리
    playActiveVideo()   // 활성 비디오 재생
}
```

---

## 🔊 사운드 시스템

### Web Audio API 활용

```javascript
function createSound(frequencies, duration = 0.3) {
    const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    const gainNode = audioCtx.createGain();
    
    frequencies.forEach(freq => {
        const osc = audioCtx.createOscillator();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
        osc.connect(gainNode);
        osc.start();
        osc.stop(audioCtx.currentTime + duration);
    });
    
    gainNode.gain.setValueAtTime(0.1, audioCtx.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + duration);
    gainNode.connect(audioCtx.destination);
}
```

---

## 📱 반응형 디자인

### 브레이크포인트

```css
/* Desktop */
@media (max-width: 1400px) { ... }

/* Laptop */
@media (max-width: 1200px) { ... }

/* Tablet */
@media (max-width: 992px) { ... }

/* Mobile */
@media (max-width: 768px) { ... }

/* Small Mobile */
@media (max-width: 480px) { ... }
```

---

## 🚀 배포 설정

### Railway 배포

**package.json:**
```json
{
  "name": "nexus-creative",
  "version": "1.0.0",
  "scripts": {
    "start": "npx serve -s . -l $PORT",
    "dev": "npx serve -s . -l 3000"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {
    "serve": "^14.2.0"
  }
}
```

**railway.json:**
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "npx serve -s . -l $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

---

## ✅ 체크리스트 (새 프로젝트 시작 시)

### 기본 설정
- [ ] CDN 라이브러리 연결 (Three.js, GSAP)
- [ ] 폰트 연결 (Orbitron, Pretendard)
- [ ] CSS 변수 설정 (색상, 폰트, 간격)
- [ ] 기본 리셋 스타일

### 필수 요소
- [ ] Preloader 구현
- [ ] Custom Cursor
- [ ] Navigation (모바일 대응)
- [ ] Scroll Progress Bar

### 애니메이션
- [ ] GSAP ScrollTrigger 등록
- [ ] Three.js 씬 초기화
- [ ] 반응형 리사이즈 핸들러

### 인터랙션
- [ ] Magnetic Effect
- [ ] Hover States
- [ ] Click Feedback
- [ ] Sound Effects (선택)

### 최적화
- [ ] 이미지 최적화
- [ ] 코드 분할 (필요시)
- [ ] 성능 모니터링

---

## 🔗 유용한 리소스

- [Three.js 공식 문서](https://threejs.org/docs/)
- [GSAP 공식 문서](https://greensock.com/docs/)
- [Awwwards 참고](https://www.awwwards.com/)
- [Dribbble 영감](https://dribbble.com/)

---

**Made with 💜 by NEXUS CREATIVE**

