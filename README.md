# 됐고 이거 제품 목록

- 제품 추가: `products.json`에 항목을 추가하고 push
- 제품당 링크는 하나. `store`는 `쿠팡` / `토스` / `네이버` / `공식몰`
- 수수료를 받는 링크는 반드시 `affiliate: true` (광고 표시와 지정 문구가 카드 안에 자동으로 붙음)
- 제품별 주소: `/#002`
- 로컬 확인: `python3 -m http.server`
- 빌드 없음. GitHub Pages가 `gh-pages` 브랜치를 배포함
- 배포: `git push origin main main:gh-pages`
