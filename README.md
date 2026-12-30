# 됐고 이거 제품 목록

- 제품 추가: `products.json`에 항목을 추가하고 push
- 목록은 한 줄에 3개씩 카드로 나옴. `short`는 카드에 보이는 짧은 이름("구강세정기"), `image`는 `img/002.webp` 같은 정사각형 사진, `video`는 쇼츠 주소
- 번호가 가장 큰 제품이 맨 위에 나옴. 많이 찾는 제품은 `"top": true`를 넣으면 번호와 상관없이 맨 위로 감. 5개부터 검색창 표시
- 제품당 링크는 하나. `store`는 `쿠팡` / `토스` / `네이버` / `공식몰`
- 수수료를 받는 링크는 반드시 `affiliate: true` (광고 표시와 지정 문구가 카드 안에 자동으로 붙음)
- 제품별 주소: `/002` (글에 거는 링크. 예전 `/#002`도 작동). 이 주소로 들어오면 그 제품만 맨 위 "영상에서 보신 제품" 섹션에 나오고 나머지는 "다른 제품"으로 내려감
- `002.html` 같은 번호 파일은 `make.py`가 `index.html`로 만드는 복사본. 직접 고치지 말 것
- 로컬 확인: `python3 -m http.server`
- 빌드 없음. GitHub Pages가 `gh-pages` 브랜치를 배포함
- 배포: `./deploy.sh "커밋 메시지"` (번호 파일 생성, 커밋, `main`과 `gh-pages` push까지 한 번에). `index.html`이나 `products.json`을 고친 뒤 꼭 이걸로 배포
- 주소: https://okthisone.shop (`CNAME` 파일은 지우지 말 것)
- `products.json`의 `tags`: 사람들이 검색할 만한 다른 이름
- 방문 통계: GA4 `G-R12RT7LK6K` (계정 "됐고이거"). 유입 채널은 `index.html`의 `channel()`이 리퍼러와 User-Agent로 구분, 제품 클릭은 `select_item`, 검색은 `search`, 결과 없는 검색은 `search_no_result`(`search_term`), 협찬 문의는 `sponsor_click` 이벤트
- `products.json`의 `hint`(선택): 버튼 위에 보이는 안내 한 줄. 링크가 검색 결과로 열려 제품을 골라야 할 때 씀
- `products.json`의 `guide`(선택): 있으면 카드를 눌렀을 때 바로 쿠팡으로 가지 않고 찾는 방법 팝업이 뜸. `title`, `photo`(사진 옆 설명), `tip`(꼭 알아야 할 한 줄, 빨간 상자), `steps`(`do` 할 일, `name` 상품 이름 강조, `more` 설명), `note`. 팝업을 열면 `view_item`, 팝업 안의 버튼을 누르면 `select_item`이 기록됨
- 공유 이미지: 제품을 추가하면 `python3 og.py`로 `img/og-005.jpg`를 만든 뒤 배포(Pillow 필요). 없으면 공통 이미지가 나옴
