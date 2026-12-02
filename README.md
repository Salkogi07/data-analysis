# 대학가 자취방 월세는 어디가 제일 비쌀까?

서울시 부동산 전월세가 정보(2017~2025)로 서울 대학가 8곳의 자취방 월세를 비교하고, 동양미래대 근처 고척동이 어느 수준인지 살펴본 데이터 분석입니다. 발표는 주피터 노트북 `University_Rent_Presentation.ipynb`로 진행합니다.

## 바로 열기

**https://salkogi07.github.io/data-analysis/** 를 열면 발표 노트북이 브라우저 안에서 바로 실행되는 Jupyter(JupyterLite)로 열립니다. 로그인과 설치가 필요 없습니다.

내 컴퓨터의 Jupyter, VS Code로 실행하는 방법과 문제 해결은 **[실행방법.md](실행방법.md)** 에 있습니다.

## 파일 구성

| 경로 | 설명 |
|---|---|
| `University_Rent_Presentation.ipynb` | 발표 노트북. 코드마다 위에 설명 셀이 있고 `핵심 코드` / `그래프 코드`로 구분. 대본은 들어 있지 않음 |
| `발표대본.md` | 발표 대본 (화면에 띄우지 않음). 발표자 3명(김동우 · 손민재 · 송지율)이 나눠 읽도록 정리, 실행 시점과 예상 질문 포함 |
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

[서울 열린데이터광장 OA-21276 서울시 부동산 전월세가 정보](https://data.seoul.go.kr/dataList/OA-21276/S/1/datasetView.do)의 2017~2025년 연도별 파일 9개(약 504만 건, 약 700MB)에서 월세 계약 · 단독다가구/연립다세대/오피스텔 · 임대면적 33㎡ 이하 · 2017~2025년 계약만 걸러 `data/jachwi_rent.csv`(880,525건)로 저장했습니다. 원본은 크기 때문에 저장소에 넣지 않았습니다.
