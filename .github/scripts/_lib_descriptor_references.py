"""記述子の版と clause の形を検証し、出現順・重複を保って参照を返す。"""
import re


def descriptor_references(data: object, version: str) -> list[str]:
    """不正な値を無視して参照 0 件としない。参照先の実在は呼出側が照合する。"""
    out = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "clause":
                    if not isinstance(v, str) or not re.fullmatch(r"\d+\.\d+", v):
                        raise ValueError(f"ACD-{version}.machine.json のclauseが条番号でない: {v!r}")
                    out.append(v)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    if not isinstance(data, dict) or data.get("version") != version:
        raise ValueError(f"ACD-{version}.machine.json のversionがファイル名と一致しない")
    walk(data)
    if not out:
        raise ValueError(f"ACD-{version}.machine.json にclause参照が1つも無い")
    return out
