# pypurs: raw
import json
import sys

_UNDEFINED = sys.modules.setdefault("_pypurs_foreign_undef", object())


def _reject_const(val):
    raise ValueError(f"Invalid JSON constant: {val}")


def _revive(obj):
    if isinstance(obj, dict):
        return {k: (int(v) if k == "big" else _revive(v)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_revive(x) for x in obj]
    return obj


def _parseJSON(payload):
    return _revive(json.loads(payload, parse_constant=_reject_const))


_undefined = _UNDEFINED


def _clean(v):
    if isinstance(v, dict):
        return {k: _clean(val) for k, val in v.items() if val is not _UNDEFINED}
    if isinstance(v, list):
        return [None if x is _UNDEFINED else _clean(x) for x in v]
    return v


def _unsafeStringify(data):
    return json.dumps(_clean(data), separators=(",", ":"), ensure_ascii=False)


def _unsafePrettyStringify(spaces):
    def _g(data):
        return json.dumps(_clean(data), indent=spaces, ensure_ascii=False)

    return _g
