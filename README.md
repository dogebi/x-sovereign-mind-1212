# x-sovereign-mind-1212

X(@stocktrader / The Sovereign Mind)의 30초 무음 클립 — 물리 공식으로 만든 크리스마스 트리 — 을 rea-video로 분해한 4개 언어 해부 사이트.

- 라이브: https://dogebi.github.io/x-sovereign-mind-1212/ (ko) · /en/ · /zh/ · /ja/
- 원본 포스트: https://x.com/stocktrader/status/2131758356864160121
- 형식: 1080×1440 · 30fps · 30.0s · H.264 4.1Mbps · 무음

## 구성

- `scripts/build.py` — 4개 언어 index.html + 언어별 SVG 2종(변화 곡선, 팔레트) 생성
- `styles.css`(FileOS 다크/라이트) · `theme.js` — 테마 토글
- `assets/frames/` 프레임 · `assets/svg/<lang>/` 차트 · `assets/metrics.json` 측정값
- `src/`·`out/`은 gitignore (원본 mp4와 rea-video 작업물은 배포하지 않음)

## 갱신

```
python3 scripts/build.py
git add -A && git commit -m "..." && git push origin main
```
