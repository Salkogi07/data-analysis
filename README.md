# 대학가 자취방 월세는 어디가 제일 비쌀까?

서울시 부동산 전월세가 정보(2017~2025)로 서울 대학가 8곳의 자취방 월세를 비교한 데이터 분석입니다.

- `University_Rent_Presentation.ipynb`: 발표용 노트북 (슬라이드는 이 노트북으로 만듦)
- `대학가_월세분석.ipynb`: 처음 분석 노트북 (PPT 링크가 가리키는 노트북 페이지)
- `발표대본.md`: 발표 대본
- `발표자료.pptx`: PPT 버전 (슬라이드마다 노트북 해당 셀로 가는 링크)
- `data/jachwi_rent.csv`: 원본에서 자취방 월세 계약만 걸러낸 데이터 (노트북이 이 파일을 읽음)

## Jupyter에서 슬라이드로 발표 (RISE)

1. `pip install jupyterlab_rise`
2. Anaconda 환경이면 `jupyter labextension disable --level=user @pyviz/jupyterlab_pyviz`
   (이 확장이 켜져 있으면 RISE 슬라이드가 빈 화면으로 뜸)
3. JupyterLab에서 `University_Rent_Presentation.ipynb`를 열고 `Ctrl+R`
   - `Space`: 다음, `Shift+Enter`: 코드 실행, 실행 장면을 보이려면 먼저 Edit → Clear Outputs of All Cells
   - 디자인은 노트북 옆의 `rise.css`가 자동 적용

## 발표 슬라이드 (GitHub Pages)

- 슬라이드: https://salkogi07.github.io/data-analysis/slides.html
  - `→`·스페이스·클리커: 코드 슬라이드에서는 먼저 '▶ 실행'(결과 표시), 한 번 더 누르면 다음 슬라이드
  - `S`: 발표자 노트(노트북의 '발표 대본'), `Alt`+클릭: 확대, `F`: 전체화면
  - '실행'은 노트북에 저장된 결과를 보여 주는 연출입니다. 브라우저에서 파이썬을 돌리지는 않습니다.
- 노트북 전체: https://salkogi07.github.io/data-analysis/

노트북을 고친 뒤 아래를 실행하고 push하면 슬라이드가 갱신됩니다. 슬라이드 스타일은 `slides/style.css`, 동작은 `slides/template.html.j2`에 있습니다.

```bash
jupyter nbconvert --to slides University_Rent_Presentation.ipynb --template-file slides/template.html.j2 \
  --SlidesExporter.reveal_width=1280 --SlidesExporter.reveal_height=720 \
  --SlidesExporter.reveal_number=c/t --SlidesExporter.reveal_transition=fade \
  --SlidesExporter.file_extension=.html --output-dir docs --output slides
jupyter nbconvert --to html 대학가_월세분석.ipynb --output-dir docs --output index
```

## 원본 데이터

[서울 열린데이터광장 OA-21276](https://data.seoul.go.kr/dataList/OA-21276/S/1/datasetView.do)에서 연도별 파일을 받아 `data/raw/2017.txt` … `data/raw/2025.csv`처럼 연도 이름으로 저장하면, `data/jachwi_rent.csv`가 없을 때 노트북이 원본에서 다시 만듭니다. (원본은 약 700MB라 저장소에 포함하지 않음)
