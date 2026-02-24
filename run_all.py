import runpy
import os

os.chdir(os.path.dirname(__file__) or '.')

scripts = [
    'src/preprocess.py',
    'src/feature_engineering.py',
    'src/statistical_tests.py',
    'src/visualization.py',
    'src/plots_h2_h3.py'
]

for s in scripts:
    print(f"\n--- Running {s} ---")
    runpy.run_path(s, run_name='__main__')

print('\nAll scripts complete.')
