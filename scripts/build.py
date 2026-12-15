#!/usr/bin/env python3
"""x-sovereign-mind-1212 — X(@stocktrader) 30초 무음 물리공식 트리 클립 해부, 4개 언어."""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.15"
SLUG = "x-sovereign-mind-1212"
BASE = f"https://dogebi.github.io/{SLUG}/"
POST = "https://x.com/stocktrader/status/2131758356864160121"
AUTHOR = "The Sovereign Mind (@stocktrader)"

PERSEC = [3.82, 3.55, 3.93, 3.9, 3.43, 4.33, 3.86, 3.8, 4.08, 4.21, 3.65, 4.35, 3.72, 3.71, 3.96,
          4.06, 3.55, 4.29, 3.81, 3.8, 4.28, 4.17, 3.62, 4.45, 3.99, 3.99, 4.27, 4.01, 3.47]
PALETTE = [("green", "#6ba691", 29.7), ("amber", "#c0a060", 31.3), ("cyan", "#5f9fb5", 19.9),
           ("red", "#c46b6b", 4.2), ("white", "#d8d4c4", 8.7), ("other", "#6e6e6e", 6.2)]

L = {
 "ko": {"title": "움직임 곡선 — 초당 평균 프레임 차이", "sub": "2fps 샘플 · 270×360 축소 · 29개 구간",
        "yl": "프레임 차이 (0–255)", "xl": "초", "peak": "최대 4.45 (23초)", "min": "최소 3.43 (4초)",
        "foot": "평균 3.9 · 장면 컷이 아니라 촘촘한 트윙클이 계속되는 곡선",
        "ptitle": "빛나는 픽셀의 색 분포", "psub": "t=15s 프레임 · 밝기 18% 이상 픽셀만 분류",
        "pnote": "프레임의 90.9%는 거의 검정 — 빛은 9.1%에만 있다",
        "legend": {"green": "그린/틸", "amber": "앰버/골드", "cyan": "시안/블루", "red": "레드/핑크", "white": "화이트/그레이", "other": "기타"}},
 "en": {"title": "Motion curve — mean frame delta per second", "sub": "2 fps sample · 270×360 downscale · 29 intervals",
        "yl": "frame delta (0–255)", "xl": "seconds", "peak": "peak 4.45 (23 s)", "min": "min 3.43 (4 s)",
        "foot": "Mean 3.9 · no cut; a continuous fine twinkle",
        "ptitle": "Hue split of the lit pixels", "psub": "frame at t=15 s · pixels brighter than 18%",
        "pnote": "90.9% of the frame is near-black — light lives in 9.1%",
        "legend": {"green": "green/teal", "amber": "amber/gold", "cyan": "cyan/blue", "red": "red/pink", "white": "white/grey", "other": "other"}},
 "zh": {"title": "运动曲线 — 每秒平均帧差", "sub": "2fps 采样 · 270×360 缩小 · 29 个区间",
        "yl": "帧差 (0–255)", "xl": "秒", "peak": "峰值 4.45（23 秒）", "min": "最小 3.43（4 秒）",
        "foot": "均值 3.9 · 没有镜头切换，是持续的细碎闪烁",
        "ptitle": "发光像素的色相分布", "psub": "t=15s 帧 · 只统计亮度 18% 以上像素",
        "pnote": "画面的 90.9% 接近纯黑 — 光只占 9.1%",
        "legend": {"green": "绿/青绿", "amber": "琥珀/金", "cyan": "青/蓝", "red": "红/粉", "white": "白/灰", "other": "其他"}},
 "ja": {"title": "動きの曲線 — 秒あたり平均フレーム差分", "sub": "2fps サンプル · 270×360 縮小 · 29 区間",
        "yl": "フレーム差分 (0–255)", "xl": "秒", "peak": "最大 4.45（23 秒）", "min": "最小 3.43（4 秒）",
        "foot": "平均 3.9 · カットはなく、細かいきらめきが続く",
        "ptitle": "光るピクセルの色相分布", "psub": "t=15s のフレーム · 明度 18% 超の画素のみ",
        "pnote": "画面の 90.9% はほぼ黒 — 光は 9.1% にしかない",
        "legend": {"green": "グリーン/ティール", "amber": "アンバー/ゴールド", "cyan": "シアン/ブルー", "red": "レッド/ピンク", "white": "ホワイト/グレー", "other": "その他"}},
}

T = {
"ko": {
 "title": "물리 공식 크리스마스 트리 — 30초 무음 모션 그래픽 해부",
 "desc": "X(@stocktrader)의 30초 세로 클립을 rea-video로 분해한 노트: 물리 공식으로 만든 트리, 단일 정지 구도, 무음, 코드/템플릿 렌더 추정 75%.",
 "kicker": "영상 해부 노트 · X 클립",
 "h1a": "공식으로 만든", "h1b": "크리스마스 트리", "h1e": "30초 · 무음 · 코드 렌더",
 "lede": "검은 화면 위에 별과 전구, 초록 가랜드를 두른 삼각형 트리 — 나무를 이루는 것은 장식이 아니라 물리 공식 20여 줄이다. 30초 동안 컷도 말도 없고, 빛만 촘촘하게 깜빡인다. rea-video로 분해한 결과다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "물리 공식 트리 · 모션 그래픽 · 코드 렌더 추정 · 무음",
 "toc_title": "목차",
 "toc": [["s1", "한눈에"], ["s2", "장면 구성"], ["s3", "움직임"], ["s4", "제작 단서"], ["s5", "색"], ["s6", "스펙"], ["s7", "출처"]],
 "s1": {"h": "한눈에",
   "p": "30초짜리 세로 클립 하나. 컷은 0회, 오디오 트랙은 없다. 화면은 처음부터 끝까지 같은 구도이고, 별과 전구의 깜빡임만 초당 평균 3.9의 작은 프레임 차이를 만든다.",
   "k": [["30.0초", "영상 길이"], ["1컷", "샷 1개 · 컷 0회"], ["무음", "오디오 트랙 없음"], ["1080×1440", "30fps · H.264 4.1Mbps"]],
   "note": "수치는 ffprobe·프레임 분석과 rea-video 분해 결과(이 페이지 분석 시점)입니다."},
 "s2": {"h": "장면 구성",
   "p": "위에서 아래로: 십자 광선이 뻗은 황금 별, 그 아래 초록 가랜드를 감은 삼각형 트리, 트리 안을 채운 물리 공식들. 역학(U=mgh, F=ma, K=½mv²), 전자기(N·m²/C², ∇·E=ρ/ε₀, ∇×B), 열역학(pV=nRT, ΔU=Q−W), 상대론(E=mc², γ, E²=(pc)²+(mc²)²), 양자(iħ∂ψ/∂t=Ĥψ, ΔxΔp≥ħ/2), 중력장 방정식까지 고전역학부터 일반상대론까지 고루 배치되어 있다.",
   "p2": "트리 아래에는 금색 큰 괄호 안에 뉴턴의 세 법칙이 들어간다 — ΣF=0 ⇒ v=const, F=ma, F₁₂=−F₂₁. 별·전구·가랜드의 빛 번짐은 계산된 글로우이고, 프레임에 워터마크나 계정 핸들은 없다.",
   "figs": [["f_0.1.jpg", "00:00.1", "시작 프레임 — 별과 트리, 첫 구도"], ["f_10.jpg", "00:10", "중간 프레임 — 공식 배치가 그대로 유지된다"], ["f_20.jpg", "00:20", "후반 프레임 — 전구 위치만 미세하게 흔들린다"], ["f_29.8.jpg", "00:29.8", "마지막 프레임 — 구도 변화 없음"]]},
 "s3": {"h": "움직임",
   "p": "2fps로 샘플링한 인접 프레임 차이는 3.43(4초)에서 4.45(23초) 사이에서 거의 일직선으로 유지된다. 컷이나 카메라 이동이 없는 대신, 별의 광선과 전구가 촘촘하게 깜빡이며 프레임 차이를 만든다. 즉 &ldquo;정지 이미지 + 트윙클 레이어&rdquo; 구조다.",
   "chart": "curve",
   "note": "곡선은 2fps 샘플(270×360 축소)의 인접 프레임 평균 절대차입니다. 0–255 스케일."},
 "s4": {"h": "제작 단서",
   "p": "rea-video는 이 클립을 단일 샷으로 잡고 &ldquo;코드/템플릿 렌더 75%, 3D 렌더 16%, AI 생성 영상 2%&rdquo;로 판정했다. 근거는 픽셀 통계다 — 평평한 색면 비중 56%, 픽셀 95%가 62색 안에서 해결, 축에 정렬된 에지 18%. 사진·3D 표면·AI 영상보다 벡터·템플릿 그래픽의 특징이다.",
   "p2": "OCR은 40개의 텍스트 트랙(공식 줄)을 잡았고, 등장 방식은 하드 인 18회·페이드 인 6회·타이프온 2회·스케일 팝 1회·슬라이드 인 1회로 집계됐다. 재현 경로는 코드 렌더다 — Remotion이나 HTML로 텍스트 트랙과 레이아웃을 다시 만들면 100% 통제 가능하고 생성 모델이 필요 없다.",
   "note": "rea-video decompose는 --no-stems --no-asr로 실행했습니다. 오디오 트랙이 없어 음성 분석은 해당 없음."},
 "s5": {"h": "색",
   "p": "t=15초 프레임 기준으로 90.9%가 거의 검정이고, 밝기 18% 이상인 픽셀은 9.1%뿐이다. 그 빛의 색 분포는 앰버/골드 31.3%, 그린/틸 29.7%, 시안/블루 19.9%, 화이트/그레이 8.7%, 레드/핑크 4.2%, 기타 6.2%다. 별과 괄호가 앰버, 가랜드와 전구가 그린·틸·시안, 공식 글씨가 크림 화이트다.",
   "chart": "palette",
   "note": "색 분류는 HSV 색상각 기반의 근사치이며, 세그먼트 비중이 14% 미만인 색은 아래 범례로 표기합니다."},
 "s6": {"h": "스펙",
   "rows": [["길이", "30.000초"],
            ["해상도 · fps", "1080×1440 · 30fps"],
            ["코덱 · 비트레이트", "H.264 · 약 4.1 Mbps"],
            ["파일 크기", "14.7 MB (15,419,263 bytes)"],
            ["오디오", "없음 — 비디오 스트림 1개만"],
            ["게시", "2026-12-12 · X (@stocktrader)"],
            ["공개 지표", "조회 1,008 · 좋아요 15 · 댓글 2 · 리포스트 0"],
            ["원본 URL", "x.com/stocktrader/status/2131758356864160121 (미디어 id 2131758185799192576)"]]},
 "s7": {"h": "출처",
   "p": "영상과 프레임의 저작권은 게시자 The Sovereign Mind(@stocktrader)에게 있다. 이 페이지는 수치와 화면을 인용한 해부 노트이며 원본 mp4를 호스팅하지 않는다. 권리자의 요청이 있으면 내린다.",
   "p2": "소셜 클립에는 자막·챕터가 없고 이 영상은 오디오 트랙 자체가 없으므로 스크립트 섹션도 두지 않았다. 분석 도구: yt-dlp(다운로드·메타데이터), ffprobe·ffmpeg(스펙·프레임·변화 곡선), rea-video decompose(샷 분해·패키징 OCR).",
   "links": [["원본 포스트 (X)", POST]]},
 "footer": ["원본: The Sovereign Mind (@stocktrader) · X, 2026-12-12", "분석: yt-dlp · ffmpeg · rea-video (--no-stems --no-asr)"],
 "srcnote": "원본 영상과 프레임의 권리는 게시자에게 있습니다. 인용 목적의 해부 노트이며 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
},
"en": {
 "title": "A Christmas tree made of physics formulas — 30 s silent motion graphic teardown",
 "desc": "Teardown of a 30-second vertical X clip (@stocktrader) decomposed with rea-video: a tree built from physics formulas, one static composition, no audio, code/template render estimate 75%.",
 "kicker": "VIDEO TEARDOWN · X CLIP",
 "h1a": "A tree built", "h1b": "from formulas", "h1e": "30 s · silent · code render",
 "lede": "A star, bulbs and a green garland on a triangular tree against black — except the tree is not made of ornaments but of about twenty lines of physics formulas. For thirty seconds there is no cut and no voice; only light twinkles densely. This is the rea-video decomposition.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "physics-formula tree · motion graphic · code-render estimate · silent",
 "toc_title": "Contents",
 "toc": [["s1", "At a glance"], ["s2", "Scene composition"], ["s3", "Motion"], ["s4", "How it was made"], ["s5", "Colour"], ["s6", "Specs"], ["s7", "Source"]],
 "s1": {"h": "At a glance",
   "p": "One 30-second vertical clip. Zero cuts, no audio track. The composition is identical from first frame to last; only the star and bulbs twinkle, producing a small frame delta of 3.9 on average.",
   "k": [["30.0 s", "running time"], ["1 shot", "one shot · zero cuts"], ["Silent", "no audio track"], ["1080×1440", "30 fps · H.264 4.1 Mbps"]],
   "note": "Figures from ffprobe, frame analysis and the rea-video decomposition at analysis time."},
 "s2": {"h": "Scene composition",
   "p": "Top to bottom: a golden star with cross-shaped rays, a triangle of formulas wrapped in a green garland, the trunk. Mechanics (U=mgh, F=ma, K=½mv²), electromagnetism (∇·E=ρ/ε₀, ∇×B), thermodynamics (pV=nRT, ΔU=Q−W), relativity (E=mc², γ, E²=(pc)²+(mc²)²), quantum (iħ∂ψ/∂t=Ĥψ, ΔxΔp≥ħ/2) and the Einstein field equation — classical mechanics through general relativity.",
   "p2": "Below the tree, large gold parentheses hold Newton's three laws: ΣF=0 ⇒ v=const, F=ma, F₁₂=−F₂₁. The glow on the star, bulbs and garland is rendered; there is no watermark or account handle in the frame.",
   "figs": [["f_0.1.jpg", "00:00.1", "Opening frame — star and tree, first composition"], ["f_10.jpg", "00:10", "Mid frame — formula layout unchanged"], ["f_20.jpg", "00:20", "Late frame — only bulb positions shift slightly"], ["f_29.8.jpg", "00:29.8", "Final frame — no compositional change"]]},
 "s3": {"h": "Motion",
   "p": "Frame delta between adjacent frames sampled at 2 fps stays nearly flat between 3.43 (4 s) and 4.45 (23 s). There is no cut or camera move; instead the star's rays and bulbs twinkle densely, which is what moves the delta. In other words: a still image plus a twinkle layer.",
   "chart": "curve",
   "note": "Curve is mean absolute difference of adjacent frames at 2 fps (downscaled to 270×360), on a 0–255 scale."},
 "s4": {"h": "How it was made",
   "p": "rea-video treats the clip as a single shot and estimates code/template render at 75%, 3D render 16%, AI-generated video 2%. The evidence is pixel statistics: 56% flat colour blocks, 95% of pixels resolved within 62 colours, 18% axis-aligned edges — signatures of vector or template graphics rather than a photo, 3D surface or AI footage.",
   "p2": "OCR captured 40 text tracks (formula lines), with entrances counted as hard in ×18, fade in ×6, type-on ×2, scale pop ×1, slide in ×1. The remake route is code render: rebuild the text tracks and layout in Remotion or HTML for complete control with no generative model.",
   "note": "rea-video decompose ran with --no-stems --no-asr; there is no audio track, so speech analysis does not apply."},
 "s5": {"h": "Colour",
   "p": "In the frame at t=15 s, 90.9% is near-black and only 9.1% of pixels are brighter than 18%. The hue split of that light: amber/gold 31.3%, green/teal 29.7%, cyan/blue 19.9%, white/grey 8.7%, red/pink 4.2%, other 6.2%. Star and brackets are amber, garland and bulbs green, teal and cyan, formulas cream white.",
   "chart": "palette",
   "note": "Hue classes are approximate (HSV hue); segments below 14% are listed in the legend."},
 "s6": {"h": "Specs",
   "rows": [["Length", "30.000 s"],
            ["Resolution · fps", "1080×1440 · 30 fps"],
            ["Codec · bitrate", "H.264 · about 4.1 Mbps"],
            ["File size", "14.7 MB (15,419,263 bytes)"],
            ["Audio", "none — a single video stream"],
            ["Posted", "2026-12-12 · X (@stocktrader)"],
            ["Public metrics", "1,008 views · 15 likes · 2 comments · 0 reposts"],
            ["Source URL", "x.com/stocktrader/status/2131758356864160121 (media id 2131758185799192576)"]]},
 "s7": {"h": "Source",
   "p": "The video and frames belong to the poster, The Sovereign Mind (@stocktrader). This page is a teardown quoting figures and frames and does not host the original mp4. It will be removed on request from the rights holder.",
   "p2": "Social clips have no captions or chapters and this video has no audio track at all, so there is no transcript section. Tools: yt-dlp (download, metadata), ffprobe/ffmpeg (specs, frames, change curve), rea-video decompose (shot breakdown, packaging OCR).",
   "links": [["Original post (X)", POST]]},
 "footer": ["Source: The Sovereign Mind (@stocktrader) · X, 2026-12-12", "Analysis: yt-dlp · ffmpeg · rea-video (--no-stems --no-asr)"],
 "srcnote": "Rights in the video and frames belong to the poster. This teardown quotes them and does not host the mp4. Removed on request.",
},
"zh": {
 "title": "物理公式组成的圣诞树 — 30 秒无声动态图形拆解",
 "desc": "用 rea-video 拆解 X(@stocktrader) 的 30 秒竖屏视频：由物理公式构成的圣诞树、单一静态构图、无音轨、代码/模板渲染估计 75%。",
 "kicker": "视频拆解 · X 短片",
 "h1a": "用公式搭起的", "h1b": "圣诞树", "h1e": "30 秒 · 无声 · 代码渲染",
 "lede": "黑底上是一颗星、彩灯和缠绕的绿色花环，组成三角形圣诞树——但树的装饰不是彩球，而是二十多行物理公式。30 秒内没有镜头切换，也没有声音，只有灯光细密地闪烁。这是 rea-video 的分解结果。",
 "meta": {"src": "原视频", "pub": "发布", "sub": "对象"},
 "subjects": "物理公式树 · 动态图形 · 代码渲染估计 · 无声",
 "toc_title": "目录",
 "toc": [["s1", "概览"], ["s2", "画面构成"], ["s3", "运动"], ["s4", "制作线索"], ["s5", "颜色"], ["s6", "规格"], ["s7", "来源"]],
 "s1": {"h": "概览",
   "p": "一段 30 秒竖屏短片。零次切换，没有音轨。从第一帧到最后一帧构图完全相同，只有星星和彩灯闪烁，带来每秒平均 3.9 的小幅帧差。",
   "k": [["30.0 秒", "视频长度"], ["1 个镜头", "镜头 1 个 · 切换 0 次"], ["无声", "无音轨"], ["1080×1440", "30fps · H.264 4.1Mbps"]],
   "note": "数字来自 ffprobe、帧分析与分析时的 rea-video 分解。"},
 "s2": {"h": "画面构成",
   "p": "从上到下：带十字光芒的金色星星、缠着绿色花环的三角形公式树。力学（U=mgh、F=ma、K=½mv²）、电磁学（∇·E=ρ/ε₀、∇×B）、热力学（pV=nRT、ΔU=Q−W）、相对论（E=mc²、γ、E²=(pc)²+(mc²)²）、量子（iħ∂ψ/∂t=Ĥψ、ΔxΔp≥ħ/2）乃至爱因斯坦场方程，从经典力学排到广义相对论。",
   "p2": "树下的金色大括号里是牛顿三定律：ΣF=0 ⇒ v=const、F=ma、F₁₂=−F₂₁。星、灯、花环的光晕是渲染效果，画面中没有水印或账号标识。",
   "figs": [["f_0.1.jpg", "00:00.1", "起始帧 — 星星与树"], ["f_10.jpg", "00:10", "中间帧 — 公式布局不变"], ["f_20.jpg", "00:20", "后段帧 — 仅灯泡位置微动"], ["f_29.8.jpg", "00:29.8", "最后一帧 — 构图未变"]]},
 "s3": {"h": "运动",
   "p": "以 2fps 采样，相邻帧差在 3.43（4 秒）到 4.45（23 秒）之间几乎持平。没有镜头切换或推拉，变化来自星星光芒和彩灯的细密闪烁。即：静态画面 + 闪烁图层。",
   "chart": "curve",
   "note": "曲线为 2fps 采样（缩放至 270×360）相邻帧平均绝对差，0–255 刻度。"},
 "s4": {"h": "制作线索",
   "p": "rea-video 判定整片为一个镜头：代码/模板渲染 75%、3D 渲染 16%、AI 生成视频 2%。依据是像素统计——纯色块占 56%，95% 的像素集中在 62 种颜色内，轴向边缘占 18%，更像矢量/模板图形而非照片、3D 表面或 AI 影像。",
   "p2": "OCR 抓到 40 条文字轨道（公式行），入场方式统计为硬切 18 次、淡入 6 次、打字机 2 次、缩放弹出 1 次、滑入 1 次。复现路径是代码渲染：用 Remotion 或 HTML 重建文字轨道与布局可 100% 控制，无需生成模型。",
   "note": "rea-video decompose 以 --no-stems --no-asr 运行；无音轨，语音分析不适用。"},
 "s5": {"h": "颜色",
   "p": "t=15 秒时，90.9% 接近纯黑，亮度高于 18% 的像素只有 9.1%。其中色相分布：琥珀/金 31.3%、绿/青绿 29.7%、青/蓝 19.9%、白/灰 8.7%、红/粉 4.2%、其他 6.2%。星星和括号是琥珀色，花环和灯泡是绿、青绿、青色，公式文字是奶油白。",
   "chart": "palette",
   "note": "色相分类基于 HSV，为近似值；占比低于 14% 的颜色放在下方图例。"},
 "s6": {"h": "规格",
   "rows": [["长度", "30.000 秒"],
            ["分辨率 · fps", "1080×1440 · 30fps"],
            ["编码 · 码率", "H.264 · 约 4.1 Mbps"],
            ["文件大小", "14.7 MB (15,419,263 bytes)"],
            ["音频", "无 — 仅一条视频流"],
            ["发布", "2026-12-12 · X (@stocktrader)"],
            ["公开数据", "播放 1,008 · 点赞 15 · 评论 2 · 转发 0"],
            ["原帖 URL", "x.com/stocktrader/status/2131758356864160121（媒体 id 2131758185799192576）"]]},
 "s7": {"h": "来源",
   "p": "视频与画面的权利归发布者 The Sovereign Mind(@stocktrader) 所有。本页是引用数字与画面的拆解笔记，不托管原 mp4。权利方要求即下架。",
   "p2": "社交短片没有字幕与章节，且本视频没有音轨，因此不设脚本段落。工具：yt-dlp（下载·元数据）、ffprobe/ffmpeg（规格·帧·变化曲线）、rea-video decompose（镜头分解·包装 OCR）。",
   "links": [["原帖（X）", POST]]},
 "footer": ["原视频：The Sovereign Mind (@stocktrader) · X, 2026-12-12", "分析：yt-dlp · ffmpeg · rea-video (--no-stems --no-asr)"],
 "srcnote": "原视频与画面的权利归发布者所有。本页为引用性拆解笔记，不托管原 mp4。权利方要求即下架。",
},
"ja": {
 "title": "物理公式で作ったクリスマスツリー — 30 秒無音モーショングラフィックの解剖",
 "desc": "rea-video で分解した X(@stocktrader) の 30 秒縦型クリップ：物理公式でできたツリー、単一の静止構図、音声なし、コード/テンプレート描画推定 75%。",
 "kicker": "動画解剖ノート · X クリップ",
 "h1a": "公式で作った", "h1b": "クリスマスツリー", "h1e": "30 秒 · 無音 · コード描画",
 "lede": "黒い画面に星、電球、緑のガーランドを巻いた三角形のツリー — ただしツリーを形づくるのは飾りではなく、二十数行の物理公式だ。30 秒間カットも声もなく、光だけが細かく瞬く。rea-video による分解結果。",
 "meta": {"src": "元動画", "pub": "公開", "sub": "対象"},
 "subjects": "物理公式ツリー · モーショングラフィック · コード描画推定 · 無音",
 "toc_title": "目次",
 "toc": [["s1", "概要"], ["s2", "画面構成"], ["s3", "動き"], ["s4", "制作の手がかり"], ["s5", "色"], ["s6", "仕様"], ["s7", "出典"]],
 "s1": {"h": "概要",
   "p": "30 秒の縦型クリップ 1 本。カット 0 回、音声トラックなし。最初から最後まで同じ構図で、星と電球が瞬くことだけが毎秒平均 3.9 の小さなフレーム差分を生む。",
   "k": [["30.0 秒", "動画の長さ"], ["1 ショット", "ショット 1 · カット 0"], ["無音", "音声トラックなし"], ["1080×1440", "30fps · H.264 4.1Mbps"]],
   "note": "数値は ffprobe・フレーム分析と分析時点の rea-video 分解による。"},
 "s2": {"h": "画面構成",
   "p": "上から下へ：十字の光を放つ金色の星、緑のガーランドを巻いた三角形の公式ツリー。力学（U=mgh、F=ma、K=½mv²）、電磁気（∇·E=ρ/ε₀、∇×B）、熱力学（pV=nRT、ΔU=Q−W）、相対論（E=mc²、γ、E²=(pc)²+(mc²)²）、量子（iħ∂ψ/∂t=Ĥψ、ΔxΔp≥ħ/2）、アインシュタイン場の方程式まで、古典力学から一般相対論まで並ぶ。",
   "p2": "ツリーの下、金色の大きな括弧の中にニュートンの 3 法則 — ΣF=0 ⇒ v=const、F=ma、F₁₂=−F₂₁。星・電球・ガーランドの淡い光は描画されたグローで、フレームにウォーターマークやアカウント名はない。",
   "figs": [["f_0.1.jpg", "00:00.1", "開始フレーム — 星とツリー"], ["f_10.jpg", "00:10", "中間フレーム — 公式配置は同じ"], ["f_20.jpg", "00:20", "後半フレーム — 電球の位置だけ微動"], ["f_29.8.jpg", "00:29.8", "最終フレーム — 構図に変化なし"]]},
 "s3": {"h": "動き",
   "p": "2fps でサンプリングした隣接フレーム差分は 3.43（4 秒）から 4.45（23 秒）の間でほぼ一定。カットやカメラ移動はなく、星の光と電球の細かい瞬きが差分を作る。つまり「静止画 + 瞬きレイヤー」の構造。",
   "chart": "curve",
   "note": "曲線は 2fps サンプル（270×360 に縮小）の隣接フレーム平均絶対差、0–255 スケール。"},
 "s4": {"h": "制作の手がかり",
   "p": "rea-video は全体を 1 ショットとみなし、コード/テンプレート描画 75%、3D 描画 16%、AI 生成動画 2% と推定した。根拠はピクセル統計 — 平坦な色面 56%、画素の 95% が 62 色以内、軸に揃ったエッジ 18%。写真・3D 表面・AI 映像よりベクター/テンプレート寄りの特徴だ。",
   "p2": "OCR は 40 本のテキストトラック（公式行）を検出し、登場はハードイン 18 回・フェードイン 6 回・タイプオン 2 回・スケールポップ 1 回・スライドイン 1 回。再現経路はコード描画 — Remotion や HTML でテキストとレイアウトを再構築すれば 100% 制御でき、生成モデルは不要。",
   "note": "rea-video decompose は --no-stems --no-asr で実行。音声トラックがないため音声分析は対象外。"},
 "s5": {"h": "色",
   "p": "t=15 秒のフレームで 90.9% がほぼ黒、明度 18% 超の画素は 9.1% だけ。その光の色相はアンバー/ゴールド 31.3%、グリーン/ティール 29.7%、シアン/ブルー 19.9%、ホワイト/グレー 8.7%、レッド/ピンク 4.2%、その他 6.2%。星と括弧はアンバー、ガーランドと電球は緑・ティール・シアン、公式はクリーム色の白。",
   "chart": "palette",
   "note": "色相分類は HSV による近似。14% 未満の色は下の凡例に表示。"},
 "s6": {"h": "仕様",
   "rows": [["長さ", "30.000 秒"],
            ["解像度 · fps", "1080×1440 · 30fps"],
            ["コーデック · ビットレート", "H.264 · 約 4.1 Mbps"],
            ["ファイルサイズ", "14.7 MB (15,419,263 bytes)"],
            ["音声", "なし — 映像ストリーム 1 本のみ"],
            ["公開", "2026-12-12 · X (@stocktrader)"],
            ["公開指標", "再生 1,008 · いいね 15 · コメント 2 · リポスト 0"],
            ["元 URL", "x.com/stocktrader/status/2131758356864160121（メディア id 2131758185799192576）"]]},
 "s7": {"h": "出典",
   "p": "動画とフレームの権利は投稿者 The Sovereign Mind(@stocktrader) に帰属する。本ページは数値と画面を引用した解剖ノートで、元の mp4 はホストしない。権利者の要請があれば削除する。",
   "p2": "ソーシャルクリップには字幕・チャプターがなく、この動画には音声トラック自体がないため、スクリプト節は設けていない。使用ツール：yt-dlp（取得・メタデータ）、ffprobe/ffmpeg（仕様・フレーム・変化曲線）、rea-video decompose（ショット分解・パッケージ OCR）。",
   "links": [["元ポスト（X）", POST]]},
 "footer": ["元動画：The Sovereign Mind (@stocktrader) · X, 2026-12-12", "分析：yt-dlp · ffmpeg · rea-video (--no-stems --no-asr)"],
 "srcnote": "元動画とフレームの権利は投稿者にあります。引用目的の解剖ノートで、元 mp4 は配布しません。権利者の申し出があれば削除します。",
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]


def esc(s):
    return html.escape(str(s), quote=True)


def table(rows, head=None, cls=""):
    c = f' class="{cls}"' if cls else ""
    out = [f'<div class="tablewrap"><table{c}>']
    if head:
        out.append('<thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead>')
    out.append('<tbody>')
    for r in rows:
        if isinstance(r, str):
            r = [r]
        out.append('<tr>' + "".join(f'<td>{esc(x)}</td>' for x in r) + '</tr>')
    out.append('</tbody></table></div>')
    return "".join(out)


# ---------- SVGs ----------
def svg_curve(lang):
    d = L[lang]
    W, H = 1400, 760
    Lm, Rm, Tm, Bm = 150, 60, 170, 110
    pw, ph = W - Lm - Rm, H - Tm - Bm
    ymin, ymax = 3.0, 5.0
    n = len(PERSEC)
    pts = []
    for i, v in enumerate(PERSEC):
        x = Lm + pw * i / (n - 1)
        y = Tm + ph * (1 - (v - ymin) / (ymax - ymin))
        pts.append((x, y))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    peak_i = max(range(n), key=lambda i: PERSEC[i])
    min_i = min(range(n), key=lambda i: PERSEC[i])
    pk = pts[peak_i]
    mx = pts[min_i]
    grid = []
    for gv in (3.0, 3.5, 4.0, 4.5, 5.0):
        gy = Tm + ph * (1 - (gv - ymin) / (ymax - ymin))
        grid.append(f'<line x1="{Lm}" y1="{gy:.1f}" x2="{Lm+pw}" y2="{gy:.1f}" stroke="#243040" stroke-width="1"/>'
                    f'<text x="{Lm-16}" y="{gy+7:.1f}" text-anchor="end" font-family="JetBrains Mono,monospace" font-size="20" fill="#93a0b1">{gv:.1f}</text>')
    for gs in (0, 5, 10, 15, 20, 25, 29):
        gx = Lm + pw * gs / (n - 1)
        grid.append(f'<text x="{gx:.1f}" y="{Tm+ph+38}" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="20" fill="#93a0b1">{gs}</text>')
    area = f'<polygon points="{Lm},{Tm+ph} {poly} {Lm+pw},{Tm+ph}" fill="#2fd3a8" fill-opacity="0.12"/>'
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">')
    s.append(f'<rect width="{W}" height="{H}" fill="#0b0f15"/>')
    s.append(f'<text x="88" y="72" font-family="JetBrains Mono,monospace" font-size="20" letter-spacing="3" fill="#93a0b1">REA-VIDEO · FRAME DELTA</text>')
    s.append(f'<text x="88" y="140" font-family="Instrument Sans,Helvetica,Arial,sans-serif" font-size="46" font-weight="700" fill="#eef2f7">{esc(d["title"])}</text>')
    s.append(f'<text x="88" y="182" font-family="Instrument Sans,Helvetica,Arial,sans-serif" font-size="23" fill="#93a0b1">{esc(d["sub"])}</text>')
    s.append("".join(grid))
    s.append(f'<text x="60" y="{Tm+ph/2:.0f}" transform="rotate(-90 60 {Tm+ph/2:.0f})" text-anchor="middle" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#93a0b1">{esc(d["yl"])}</text>')
    s.append(area)
    s.append(f'<polyline points="{poly}" fill="none" stroke="#2fd3a8" stroke-width="4" stroke-linejoin="round"/>')
    s.append(f'<circle cx="{pk[0]:.1f}" cy="{pk[1]:.1f}" r="9" fill="#f5c66b"/>')
    s.append(f'<text x="{pk[0]-12:.1f}" y="{pk[1]-22:.1f}" text-anchor="end" font-family="Instrument Sans,Arial,sans-serif" font-size="22" fill="#f5c66b">{esc(d["peak"])}</text>')
    s.append(f'<circle cx="{mx[0]:.1f}" cy="{mx[1]:.1f}" r="8" fill="#63b3ff"/>')
    s.append(f'<text x="{mx[0]+14:.1f}" y="{mx[1]+34:.1f}" font-family="Instrument Sans,Arial,sans-serif" font-size="22" fill="#63b3ff">{esc(d["min"])}</text>')
    s.append(f'<text x="{Lm+pw/2:.0f}" y="{H-16}" text-anchor="middle" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#93a0b1">{esc(d["xl"])}</text>')
    s.append(f'<text x="88" y="{H-58}" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#93a0b1">{esc(d["foot"])}</text>')
    s.append('</svg>')
    return "\n".join(s) + "\n"


def svg_palette(lang):
    d = L[lang]
    W, H = 1400, 760
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">')
    s.append(f'<rect width="{W}" height="{H}" fill="#0b0f15"/>')
    s.append(f'<text x="88" y="72" font-family="JetBrains Mono,monospace" font-size="20" letter-spacing="3" fill="#93a0b1">PALETTE · LIT PIXELS</text>')
    s.append(f'<text x="88" y="140" font-family="Instrument Sans,Helvetica,Arial,sans-serif" font-size="46" font-weight="700" fill="#eef2f7">{esc(d["ptitle"])}</text>')
    s.append(f'<text x="88" y="182" font-family="Instrument Sans,Helvetica,Arial,sans-serif" font-size="23" fill="#93a0b1">{esc(d["psub"])}</text>')
    x0, wbar, ybar, hbar = 88, 1224, 300, 120
    cx = x0
    total = sum(p[2] for p in PALETTE)
    for key, col, share in PALETTE:
        seg = wbar * share / total
        s.append(f'<rect x="{cx:.1f}" y="{ybar}" width="{max(seg-2,1):.1f}" height="{hbar}" rx="6" fill="{col}"/>')
        if share >= 14:
            s.append(f'<text x="{cx+seg/2:.1f}" y="{ybar+74}" text-anchor="middle" font-family="Instrument Sans,Arial,sans-serif" font-size="28" font-weight="700" fill="#0b0f15">{share:.1f}%</text>')
        cx += seg
    # legend
    lx, ly = 88, 520
    for i, (key, col, share) in enumerate(PALETTE):
        cx = lx + (i % 3) * 420
        cy = ly + (i // 3) * 64
        s.append(f'<rect x="{cx}" y="{cy-22}" width="28" height="28" rx="6" fill="{col}"/>')
        s.append(f'<text x="{cx+44}" y="{cy}" font-family="Instrument Sans,Arial,sans-serif" font-size="25" fill="#eef2f7">{esc(d["legend"][key])}</text>')
        s.append(f'<text x="{cx+44}" y="{cy+28}" font-family="JetBrains Mono,monospace" font-size="20" fill="#93a0b1">{share:.1f}%</text>')
    s.append(f'<text x="88" y="{H-58}" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#93a0b1">{esc(d["pnote"])}</text>')
    s.append('</svg>')
    return "\n".join(s) + "\n"


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="dark">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f6f5fa" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#0c0b14" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{BASE}{"" if lg == "ko" else lg + "/"}">')
    w.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == lang else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    theme_btn = ('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
                 '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right">{theme_btn}<span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{esc(AUTHOR)}<br>X · 2026-12-12</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026-12-12 · 0:30 · 1080×1440</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div></header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    w.append(f'<div class="toc-title">{esc(t["toc_title"])}</div>')
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    for i, key in enumerate(SECTIONS, 1):
        s = t[key]
        w.append(f'<section id="{key}"><h2><span class="num">{i:02d}</span>{esc(s["h"])}</h2>')
        if "p" in s:
            w.append(f'<p>{esc(s["p"])}</p>')
        if key == "s1":
            w.append('<div class="kpis">')
            for v, k in s["k"]:
                w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
            w.append('</div>')
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if "rows" in s:
            w.append(table(s["rows"], cls="plain"))
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "chart" in s:
            cid = "curve" if s["chart"] == "curve" else "palette"
            w.append(f'<figure><img src="{pre}assets/svg/{lang}/{cid}.svg" alt="{esc(s["h"])}" width="1400" height="760">'
                     f'<figcaption><b>{"FRAME DELTA" if cid == "curve" else "PALETTE"}</b> {esc(s["note"])}</figcaption></figure>')
        if "figs" in s:
            for fn, ts, cap in s["figs"]:
                label = (f'<b>{esc(ts)}</b> ' if ts else '') + esc(cap)
                w.append(f'<figure><img src="{pre}assets/frames/{fn}" alt="{esc(cap)}" width="1080" height="1440">'
                         f'<figcaption>{label}</figcaption></figure>')
        if "links" in s:
            for label, url in s["links"]:
                w.append(f'<p><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a></p>')
        if "note" in s and key not in ("s1",) and "chart" not in s:
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        w.append('</section>')

    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{lang}";</script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append('<script>')
    w.append('document.documentElement.style.scrollBehavior="auto";')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append("const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle(\"on\",a.getAttribute(\"href\")===\"#\"+e.target.id));}),{rootMargin:\"-15% 0px -70% 0px\"});")
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def main():
    for lang, t in T.items():
        d = ROOT / "assets" / "svg" / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "curve.svg").write_text(svg_curve(lang), encoding="utf-8")
        (d / "palette.svg").write_text(svg_palette(lang), encoding="utf-8")
        out = ROOT if lang == "ko" else ROOT / lang
        out.mkdir(exist_ok=True)
        (out / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", out / "index.html")
    # data sidecar for the record
    (ROOT / "assets" / "metrics.json").write_text(json.dumps({"per_second_delta": PERSEC, "palette_lit_pct": PALETTE}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
