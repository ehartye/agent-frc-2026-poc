"""Project-only shim for Agent FRC 0.174.0 concept_study_eval.py.

Its parallel path calls ProcessPoolExecutor.imap_unordered, which concurrent.futures does not
provide (that is the multiprocessing.Pool API), so any concept:study with --workers > 1 fails at
once. Loaded only when scripts/kernel_shim is on PYTHONPATH; it adds the missing method and
changes nothing else. Remove when the plugin fixes the call.
"""
from concurrent.futures import ProcessPoolExecutor, as_completed

if not hasattr(ProcessPoolExecutor, "imap_unordered"):
    def _imap_unordered(self, fn, iterable):
        futures = [self.submit(fn, item) for item in iterable]
        for future in as_completed(futures):
            yield future.result()

    ProcessPoolExecutor.imap_unordered = _imap_unordered
