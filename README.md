# 대학가 자취방 월세는 어디가 제일 비쌀까?

서울시 부동산 전월세가 정보(2017~2025)로 서울 대학가 8곳의 자취방 월세를 비교한 데이터 분석입니다.

- `대학가_월세분석.ipynb`: 분석 노트북 (발표용, 셀마다 슬라이드 설정 포함)
- `발표대본.md`: 발표 대본
- `발표자료.pptx`: PPT 버전 (슬라이드마다 노트북 해당 셀로 가는 링크)
- `data/jachwi_rent.csv`: 원본에서 자취방 월세 계약만 걸러낸 데이터 (노트북이 이 파일을 읽음)

## 발표 슬라이드 (GitHub Pages)

- 슬라이드: https://salkogi07.github.io/data-analysis/slides.html (방향키로 넘김, `Alt`+클릭 확대, `F` 전체화면)
- 노트북 전체: https://salkogi07.github.io/data-analysis/

노트북을 고친 뒤 아래를 실행하고 push하면 둘 다 갱신됩니다. 슬라이드 스타일은 `slides/style.css`, 동작은 `slides/template.html.j2`에 있습니다.

```bash
jupyter nbconvert --to slides 대학가_월세분석.ipynb --template-file slides/template.html.j2 \
  --SlidesExporter.reveal_width=1280 --SlidesExporter.reveal_height=720 \
  --SlidesExporter.reveal_number=c/t --SlidesExporter.reveal_transition=fade \
  --SlidesExporter.file_extension=.html --output-dir docs --output slides
jupyter nbconvert --to html 대학가_월세분석.ipynb --output-dir docs --output index
```

## 원본 데이터

[서울 열린데이터광장 OA-21276](https://data.seoul.go.kr/dataList/OA-21276/S/1/datasetView.do)에서 연도별 파일을 받아 `data/raw/2017.txt` … `data/raw/2025.csv`처럼 연도 이름으로 저장하면, `data/jachwi_rent.csv`가 없을 때 노트북이 원본에서 다시 만듭니다. (원본은 약 700MB라 저장소에 포함하지 않음)
