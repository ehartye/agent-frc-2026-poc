"""Project shim for frc-design-kernel 8bd82df: drop initial states the referee refuses.

At kernel 8bd82df, trials.concept_field.initial_fms_assertions() asserts every alliance
FIELD_SYSTEM state that a paid achievement references negatively, including credit-lead
states such as ach.auto-fuel-leader. The same kernel's referee refuses any snapshot state
whose test is a CreditLead ("is computed from credited events"), so every 2026 concept
match fails at step 0.

Python imports this module at start-up when this folder is on PYTHONPATH. It waits for the
three kernel modules that hold the function (concept_field, concept_kinematic,
concept_mujoco) and, as each finishes loading, rebinds initial_fms_assertions to a filter
that removes only the states the referee's own predicate refuses. All other states pass
through unchanged, and once the kernel is fixed it removes nothing. Nothing is imported
early and the runtime's installed files are not modified.

Wiki backlog: frc-design-kernel-initial-fms-credit-lead-refused.
"""
try:
    import importlib.util
    import sys

    _FIELD = "frc_design_kernel.trials.concept_field"
    _USERS = ("frc_design_kernel.trials.concept_kinematic", "frc_design_kernel.trials.concept_mujoco")
    _patched = {}

    def _filter(original):
        def initial_fms_assertions(season):
            from game_model.scoring import Achievement, CreditLead

            rows = {row.id: row for row in season.of_type(Achievement)}
            kept, dropped = [], []
            for state in original(season):
                row = rows.get(state.get("state"))
                if isinstance(getattr(getattr(row, "test", None), "credit_lead", None), CreditLead):
                    dropped.append(state)
                else:
                    kept.append(state)
            initial_fms_assertions.dropped = dropped
            return kept

        initial_fms_assertions._credit_lead_shim = True
        initial_fms_assertions.dropped = []
        return initial_fms_assertions

    def _after(name, module):
        fn = getattr(module, "initial_fms_assertions", None)
        if fn is None or getattr(fn, "_credit_lead_shim", False):
            return
        if name == _FIELD:
            _patched["fn"] = _filter(fn)
            module.initial_fms_assertions = _patched["fn"]
        else:
            field = sys.modules.get(_FIELD)
            if "fn" not in _patched and field is not None:
                _after(_FIELD, field)
            module.initial_fms_assertions = _patched.get("fn", _filter(fn))

    class _Hook:
        def find_spec(self, fullname, path=None, target=None):
            if fullname != _FIELD and fullname not in _USERS:
                return None
            sys.meta_path.remove(self)
            try:
                spec = importlib.util.find_spec(fullname)
            finally:
                sys.meta_path.insert(0, self)
            if spec is None or spec.loader is None:
                return spec
            exec_module = spec.loader.exec_module

            def run(module, _name=fullname, _exec=exec_module):
                _exec(module)
                try:
                    _after(_name, module)
                except Exception as exc:
                    print(f"[kernel-shim] not applied to {_name}: {exc}", file=sys.stderr)

            spec.loader.exec_module = run
            return spec

    sys.meta_path.insert(0, _Hook())
except Exception as _exc:  # never break an unrelated Python run
    import sys as _sys

    print(f"[kernel-shim] disabled: {_exc}", file=_sys.stderr)
