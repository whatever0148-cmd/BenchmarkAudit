set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python verify.py
python test_more.py
python graph_tests.py
python plan.py example.csv 2
python run.py
python extra.py
python follow.py
python order_test.py
python tables.py
python render.py
