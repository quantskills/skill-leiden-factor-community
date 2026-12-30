#!/usr/bin/env python3
# Vendored by tools/sync_skills.py; edit tools/runtime/ instead.
from functools import partial
from curve_runtime import run_curve
from graph_methods import configure, fit_graph

if __name__ == '__main__':
    run_curve('leiden', partial(fit_graph, 'leiden'), partial(configure, 'leiden'), variable=True)
