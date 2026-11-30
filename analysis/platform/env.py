"""The numerical environment of this machine, as JSON on stdout."""

import io
import json
import os
import platform
import sys
from contextlib import redirect_stdout

import numpy
import scipy

facts = {
    "python": sys.version,
    "machine": platform.machine(),
    "platform": platform.platform(),
    "processor": platform.processor(),
    "cpu_count": os.cpu_count(),
    "numpy": numpy.__version__,
    "scipy": scipy.__version__,
    "threads_env": {
        k: os.environ.get(k)
        for k in (
            "OMP_NUM_THREADS",
            "OPENBLAS_NUM_THREADS",
            "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS",
            "NUMEXPR_NUM_THREADS",
        )
    },
}
try:
    facts["numpy_config"] = numpy.show_config(mode="dicts")
except TypeError:
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        numpy.show_config()
    facts["numpy_config"] = buffer.getvalue()
try:
    facts["scipy_config"] = scipy.show_config(mode="dicts")
except TypeError:
    facts["scipy_config"] = None
try:
    from threadpoolctl import threadpool_info

    facts["threadpools"] = threadpool_info()
except ImportError:
    facts["threadpools"] = "threadpoolctl not installed"
try:
    from numpy._core._multiarray_umath import __cpu_features__

    facts["cpu_features"] = sorted(k for k, v in __cpu_features__.items() if v)
except ImportError:
    pass
if os.path.exists("/proc/cpuinfo"):
    with open("/proc/cpuinfo", encoding="utf-8") as handle:
        for line in handle:
            if line.startswith("model name"):
                facts["cpu_model"] = line.split(":", 1)[1].strip()
                break
print(json.dumps(facts, indent=1, default=str))
