"""ACD 記述子の同じ JSON object にある重複メンバーを、情報を捨てる前に拒む。"""
import json


def _unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"記述子 JSON の同じ object にメンバー名 {key!r} が重複している")
        result[key] = value
    return result


def _invalid_constant(value: str):
    raise ValueError(f"記述子 JSON に非標準の数値 {value} がある")


def loads_descriptor(text: str) -> object:
    """JSON の復号境界で名前の衝突を止める。版・型・参照先は呼出側が検証する。

    RFC 8259 §4 は名前の一意性を SHOULD とする。重複名の扱いが実装で異なる入力を、
    ACD の照合では最後の値だけに縮めて測定しない。別 object の同名キーはそのまま残す。

    >>> loads_descriptor('{"note": "NaN", "value": 0}')
    {'note': 'NaN', 'value': 0}
    >>> for token in ("NaN", "Infinity", "-Infinity"):
    ...     try:
    ...         loads_descriptor('{"permissions": [{"value": ' + token + '}]}')
    ...     except ValueError:
    ...         print(token)
    NaN
    Infinity
    -Infinity
    """
    return json.loads(text, object_pairs_hook=_unique_object, parse_constant=_invalid_constant)
