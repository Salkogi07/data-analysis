"""발표 슬라이드용 그림을 만든다: slides/img/map.png (서울 대학가 8곳 지도).

실행: python slides/make_figures.py   (저장소 루트에서)
구 경계: slides/seoul_gu.json — github.com/southkorea/seoul-maps (통계청 2013 행정구역, 간소화)
"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OURS, UNIV, LAND, EDGE = '#f47230', '#257de0', '#eef1f5', '#c9d0da'

# 학교 근처 대략 위치(위도, 경도). 지도 표시용이라 동 경계 중심이 아니라 캠퍼스 앞 기준
PLACES = {
    '고척 (동양미래대)':     (37.5000, 126.8660),
    '신촌 (연세·이화·서강)': (37.5585, 126.9380),
    '안암 (고려대)':         (37.5860, 127.0290),
    '회기 (경희·외대)':      (37.5930, 127.0560),
    '신림 (서울대)':         (37.4700, 126.9400),
    '건대입구 (건국대)':     (37.5430, 127.0720),
    '흑석 (중앙대)':         (37.5070, 126.9620),
    '혜화 (성균관대)':       (37.5860, 126.9960),
}
# 라벨이 겹치지 않게 점에서 띄우는 방향(포인트 단위)
OFFSET = {
    '고척 (동양미래대)': (-12, -26), '신촌 (연세·이화·서강)': (-14, 12), '안암 (고려대)': (-22, -22),
    '회기 (경희·외대)': (10, 6), '신림 (서울대)': (10, -18), '건대입구 (건국대)': (10, -14),
    '흑석 (중앙대)': (10, -6), '혜화 (성균관대)': (-60, 14),
}

AREAS = {
    '고척 (동양미래대)': ['고척동'], '신촌 (연세·이화·서강)': ['창천동', '대현동', '대신동', '노고산동'],
    '안암 (고려대)': [f'안암동{i}가' for i in range(1, 6)], '회기 (경희·외대)': ['회기동', '이문동'],
    '신림 (서울대)': ['신림동'], '건대입구 (건국대)': ['화양동'], '흑석 (중앙대)': ['흑석동'],
    '혜화 (성균관대)': [f'명륜{i}가' for i in range(1, 5)],
}


def main():
    plt.rc('font', family='Malgun Gothic')
    rent = pd.read_csv(ROOT / 'data/jachwi_rent.csv')
    y25 = rent[rent['연도'] == 2025]
    dong_to_area = {d: a for a, ds in AREAS.items() for d in ds}
    med = y25.assign(대학가=y25['법정동명'].map(dong_to_area)).groupby('대학가')['월세'].median()

    geo = json.loads((ROOT / 'slides/seoul_gu.json').read_text(encoding='utf-8'))
    fig, ax = plt.subplots(figsize=(7.2, 5.6), dpi=110)
    for f in geo['features']:
        g = f['geometry']
        rings = g['coordinates'] if g['type'] == 'Polygon' else [p[0] for p in g['coordinates']]
        for ring in rings[:1] if g['type'] == 'Polygon' else rings:
            xs, ys = zip(*ring)
            ax.fill(xs, ys, color=LAND, ec=EDGE, lw=0.8)

    for area, (lat, lon) in PLACES.items():
        ours = area.startswith('고척')
        ax.scatter(lon, lat, s=150 if ours else 90, color=OURS if ours else UNIV,
                   ec='white', lw=1.8, zorder=3)
        name = area.split(' ')[0]
        ax.annotate(f'{name}  {med[area]:.0f}만', (lon, lat), xytext=OFFSET[area],
                    textcoords='offset points', fontsize=12 if ours else 10.5,
                    fontweight='bold', color=OURS if ours else '#17213A', zorder=4)

    ax.set_aspect(1 / 0.79)   # 위도 37.5°에서 경도 1° ≈ 위도 0.79°
    ax.axis('off')
    ax.set_title('서울 대학가 8곳과 2025년 월세 중위값', loc='left', fontsize=13, color='#17213A')
    out = ROOT / 'slides/img/map.png'
    fig.savefig(out, bbox_inches='tight', facecolor='white')
    print('saved', out)


if __name__ == '__main__':
    main()
