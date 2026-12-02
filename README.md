# 대학가 자취방 월세는 어디가 제일 비쌀까?

서울시 부동산 전월세가 정보(2017~2025)로 서울 대학가 8곳의 자취방 월세를 비교하고, 동양미래대 근처 고척동이 어느 수준인지 살펴본 데이터 분석입니다.

## 바로 열기

| 링크 | 내용 |
|---|---|
| https://salkogi07.github.io/data-analysis/ | 발표 노트북을 **브라우저에서 바로 실행되는 Jupyter**(JupyterLite)로 엽니다. 설치 필요 없음 |
| https://salkogi07.github.io/data-analysis/slides.html | 같은 노트북으로 만든 **웹 슬라이드** |

### 브라우저 Jupyter로 발표할 때
- 처음 열면 브라우저용 파이썬(Pyodide)을 받느라 몇 초~수십 초 걸립니다. 오른쪽 위 커널 표시가 `Python (Pyodide)`로 준비되면 시작합니다.
- 셀을 순서대로 `Shift+Enter`로 실행합니다. 메뉴의 **Run → Run All Cells**로 한 번에 실행할 수도 있습니다.
- 실행하면 그래프가 나오는 장면을 보이려면 먼저 **Edit → Clear Outputs of All Cells**로 저장된 결과를 지웁니다.
- 노트북을 고쳐도 내 브라우저에만 저장됩니다. 사이트의 원본은 바뀌지 않습니다.
- 인터넷 연결이 필요합니다.

### 웹 슬라이드로 발표할 때
- `→` · 스페이스 · 클리커: 코드 슬라이드에서는 먼저 '▶ 실행'(결과 표시), 한 번 더 누르면 다음 슬라이드
- `S`: 발표자 노트(노트북의 '발표 대본'), `Alt`+클릭: 확대, `F`: 전체 화면
- 웹 슬라이드의 '실행'은 노트북에 저장된 결과를 보여 주는 연출입니다.

## 파일 구성

| 경로 | 설명 |
|---|---|
| `University_Rent_Presentation.ipynb` | 발표 노트북 (분석 코드, 설명, 그래프, 절마다 접힌 '발표 대본'). 코드 셀마다 `# [1]`, `# [2]` … 번호 주석으로 무엇을 하는지 적어 둠 |
| `발표대본.md` | 슬라이드 23장 순서의 발표 대본. 코드 셀의 번호 주석에 맞춰 코드를 설명하는 말과 실행 시점, 예상 질문 |
| `data/jachwi_rent.csv` | 원본에서 자취방 월세 계약만 걸러 낸 데이터 (노트북이 읽는 파일) |
| `fonts/` | 그래프 한글용 나눔고딕 (Windows가 아닌 환경용, OFL 라이선스: `fonts/OFL.txt`) |
| `slides/template.html.j2`, `slides/style.css` | 웹 슬라이드의 동작과 디자인 |
| `slides/make_figures.py` | 1절 서울 대학가 지도(`slides/img/map.png`)를 그리는 스크립트 |
| `slides/seoul_gu.json` | 지도용 서울 구 경계 ([southkorea/seoul-maps](https://github.com/southkorea/seoul-maps), 통계청 2013) |
| `slides/build_site.py` | `docs/`(GitHub Pages)를 다시 만드는 스크립트 |
| `docs/` | GitHub Pages: `index.html`(브라우저 Jupyter로 이동), `lite/`(JupyterLite), `slides.html`(웹 슬라이드) |

## 내 컴퓨터에서 실행

Anaconda(Python, pandas, numpy, matplotlib)가 있으면 됩니다.

```bash
jupyter lab University_Rent_Presentation.ipynb
```

## 노트북을 고친 뒤 사이트 갱신

```bash
pip install jupyterlite-core jupyterlite-pyodide-kernel   # 처음 한 번
python slides/build_site.py                               # docs/slides.html, docs/lite/ 다시 만듦
```

그다음 commit하고 push하면 GitHub Pages에 반영됩니다. 지도를 바꿨다면 `python slides/make_figures.py`로 다시 그린 뒤 노트북 1절의 그림을 교체합니다.

## 원본 데이터

[서울 열린데이터광장 OA-21276 서울시 부동산 전월세가 정보](https://data.seoul.go.kr/dataList/OA-21276/S/1/datasetView.do)에서 연도별 파일을 받아 `data/raw/2017.txt` … `data/raw/2025.csv`처럼 저장하면, `data/jachwi_rent.csv`가 없을 때 노트북이 원본에서 다시 만듭니다. 원본은 약 700MB라 저장소에 넣지 않았습니다.
