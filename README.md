# naver-blog-daily

네이버 다계정 블로그(진트쌤·모찌코치·오늘뭐지) 일일 발행 원고 검토용 탭 HTML.

- `docs/<날짜>.html` — 그날 발행분. 탭 하나 = 포스팅 하나.
  본문 복사 버튼(서식 없는 텍스트) · 글자수/키워드 체크 · 이미지 프롬프트 목록.
- `docs/index.html` — 날짜별 목록.
- 생성기: `ClaudeCode/.claude/skills/tab-html/generate.py` (`tab-html` 스킬)

공개 URL: https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/

> 네이버 에디터 조작은 100% 수동. 이 페이지는 복붙용 참고 자료.

## 애드센스 (Vital Food Lab, 영문 워드프레스 블로그)

- 원고 파일: `docs/vitalfoodlab/posts/<날짜>.md` (맨 위 `---` 글 정보, 본문 HTML, `=== IMAGES ===` 이미지 3장)
- 페이지: `docs/vitalfoodlab/index.html` (목록 + 새 원고 올리기), `post.html?d=<날짜>` (복사 버튼·이미지 가이드·체크리스트·자동 점검)
- 빌드 과정 없음: 깃허브에 원고 파일만 저장하면 페이지가 그 파일을 읽어서 화면을 만든다.
- 공개 URL: https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/vitalfoodlab/

## Blanket Moon (수면음악 유튜브 채널)

- `docs/blanket-moon/index.html` — 23편 업로드 관리 목록 (공개일·테마·곡·자연음·진행 상태)
- `docs/blanket-moon/<YYMMDD>.html` — 편별 업로드 패키지 (썸네일 요청문·태그·고정 댓글·6개 언어 제목/설명, 복사 버튼)
- 공개 URL: https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/blanket-moon/

## 유튜브 채널: 쌈지극장 · 야담불패 · 일본시니어(人生しみる話)

- `docs/ssamzie/`, `docs/yadam/`, `docs/jp-senior/` — 채널별 목록(`index.html`)과 편별 업로드 패키지(`<코드>.html`, 복사 버튼)
- 원본은 `docs/<채널>/data/<코드>.json`. 새 편은 이 파일 하나를 추가하고(형식은 `docs/ssamzie/data/SZ261223-01.json` 참고) `python tools/channel_pack.py && python tools/hubnav.py docs` 실행 후 해당 채널 폴더를 커밋·푸시.
- 진행 상태는 json의 `done` 목록(대본·음성·이미지·편집·썸네일·내보내기·업로드)을 고친다.
- 공개 사이트이므로 대본 전문, 반전, 계정 정보는 올리지 않는다. 단, 일본시니어는 운영자 요청으로 대본 전문을 `script` 항목에 넣어 올린다(2026-12-24).
- 공개 URL: https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/ssamzie/ , https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/yadam/ , https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/jp-senior/

## 상단 메뉴 (hubnav)

- 메뉴 목록은 `tools/hubnav_menu.json` 한 곳에서 관리. 메뉴를 추가·변경할 때 이 파일만 고친다.
- 배포 때 `tools/hubnav.py`가 docs 아래 모든 페이지의 메뉴를 목록대로 다시 만든다 → 생성기가 예전 메뉴로 만든 새 원고 페이지도 자동으로 최신 메뉴가 됨.
- `docs/hubnav.js` — 같은 목록으로 자동 생성. 당근 소식·쇼핑쇼츠 저장소 페이지가 이 파일을 불러서 메뉴를 맞춘다.
