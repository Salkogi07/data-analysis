"""GitHub Pages(docs/lite/)를 다시 만든다: 브라우저에서 실행되는 Jupyter(JupyterLite).

실행 (저장소 루트에서): python build_site.py
필요: pip install jupyterlite-core jupyterlite-pyodide-kernel
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent
NB = 'University_Rent_Presentation.ipynb'
LITE = ROOT / 'docs' / 'lite'


def pyodide_extension():
    """jupyterlite-pyodide-kernel이 설치한 브라우저용 커널 확장 폴더."""
    import jupyter_core.paths
    for d in jupyter_core.paths.jupyter_path('labextensions'):
        ext = Path(d) / '@jupyterlite' / 'pyodide-kernel-extension'
        if ext.is_dir():
            return ext
    sys.exit('pyodide-kernel-extension을 찾지 못함: pip install jupyterlite-pyodide-kernel')


def main():
    with tempfile.TemporaryDirectory() as tmp:
        contents = Path(tmp) / 'contents'
        (contents / 'data').mkdir(parents=True)
        shutil.copy(ROOT / 'data/jachwi_rent.csv', contents / 'data')
        shutil.copytree(ROOT / 'fonts', contents / 'fonts')
        nb = nbformat.read(ROOT / NB, as_version=4)
        # 브라우저 커널 이름으로 바꿔야 열자마자 커널 선택 창이 뜨지 않는다
        nb.metadata['kernelspec'] = {'name': 'python', 'display_name': 'Python (Pyodide)', 'language': 'python'}
        nbformat.write(nb, contents / NB)

        out = Path(tmp) / 'lite'
        # --ignore-sys-prefix: Anaconda에 깔린 JupyterLab 확장(수백 MB)을 빼고 커널 확장만 넣는다
        subprocess.run([sys.executable, '-m', 'jupyter', 'lite', 'build', '--contents', str(contents),
                        '--output-dir', str(out), '--ignore-sys-prefix', '--no-sourcemaps',
                        '--no-unused-shared-packages',
                        f'--LiteBuildConfig.federated_extensions={pyodide_extension()}'],
                       cwd=tmp, check=True)
        assert (out / 'api/contents/all.json').is_file(), 'Lite 빌드에 파일 목록이 없음'

        # JupyterLite는 한 번 연 노트북 사본을 브라우저 저장소(IndexedDB)에 두고 다음부터 그 사본을 연다.
        # 그래서 사이트를 갱신해도 예전 노트북이 보였다. 노트북이 바뀔 때마다 저장소 이름을 바꿔
        # 예전 사본을 읽지 않게 하고(contentsStorageName), 새 사본도 저장하지 않는다(enableMemoryStorage).
        version = hashlib.sha256((ROOT / NB).read_bytes()).hexdigest()[:12]
        cfg_path = out / 'jupyter-lite.json'
        cfg = json.loads(cfg_path.read_text(encoding='utf-8'))
        cfg['jupyter-config-data']['enableMemoryStorage'] = True
        cfg['jupyter-config-data']['contentsStorageName'] = f'University_Rent_Presentation {version}'
        cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding='utf-8')
        shutil.rmtree(LITE, ignore_errors=True)
        shutil.copytree(out, LITE)
    print('완료:', LITE)


if __name__ == '__main__':
    main()
