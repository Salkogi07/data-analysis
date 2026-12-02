# 대학가 자취방 월세는 어디가 제일 비쌀까?

서울시 부동산 전월세가 정보(2017~2025)로 서울 대학가 8곳의 자취방 월세를 비교하고, 동양미래대 근처 고척동이 어느 수준인지 살펴본 데이터 분석입니다. 발표는 주피터 노트북 `University_Rent_Presentation.ipynb`로 진행합니다.

## 바로 열기

**https://salkogi07.github.io/data-analysis/** 를 열면 발표 노트북이 브라우저 안에서 바로 실행되는 Jupyter(JupyterLite)로 열립니다. 로그인과 설치가 필요 없습니다.

내 컴퓨터의 Jupyter, VS Code로 실행하는 방법과 문제 해결은 **[실행방법.md](실행방법.md)** 에 있습니다.

## 파일 구성

| 경로 | 설명 |
|---|---|
| `University_Rent_Presentation.ipynb` | 발표 노트북. 절마다 설명과 접힌 '발표 대본'이 있고, 코드 셀에는 `# [1]`, `# [2]` … 번호 주석으로 무엇을 하는지 적어 둠 |
| `발표대본.md` | 노트북 순서대로 정리한 발표 대본. 코드 셀의 번호 주석에 맞춘 코드 설명, 실행 시점, 예상 질문 |
| `실행방법.md` | 노트북을 실제로 실행하는 방법 (웹사이트 / Anaconda Jupyter / VS Code)과 문제 해결 |
| `data/jachwi_rent.csv` | 원본에서 자취방 월세 계약만 걸러 낸 데이터 (노트북이 읽는 파일) |
| `fonts/` | 그래프 한글용 나눔고딕. Windows가 아닌 환경용이며 OFL 라이선스(`fonts/OFL.txt`) |
| `figures/` | 1절 서울 대학가 지도: `make_figures.py`(그리는 스크립트), `seoul_gu.json`(서울 구 경계, [southkorea/seoul-maps](https://github.com/southkorea/seoul-maps), 통계청 2013), `map.png` |
| `build_site.py` | 웹사이트(`docs/lite/`)를 다시 만드는 스크립트 |
| `docs/` | GitHub Pages. `index.html`은 노트북으로 바로 이동, `lite/`는 JupyterLite |

## 노트북을 고친 뒤 웹사이트 갱신

```bash
pip install jupyterlite-core jupyterlite-pyodide-kernel   # 처음 한 번
python build_site.py                                      # docs/lite/ 다시 만듦
```

그다음 commit하고 push하면 GitHub Pages에 반영됩니다. 지도를 바꿨다면 `python figures/make_figures.py`로 다시 그린 뒤 노트북 1절의 그림을 교체합니다.

## 원본 데이터

[서울 열린데이터광장 OA-21276 서울시 부동산 전월세가 정보](https://data.seoul.go.kr/dataList/OA-21276/S/1/datasetView.do)에서 연도별 파일을 받아 `data/raw/2017.txt` … `data/raw/2025.csv`처럼 저장하면, `data/jachwi_rent.csv`가 없을 때 노트북이 원본에서 다시 만듭니다. 원본은 약 700MB라 저장소에 넣지 않았습니다.
