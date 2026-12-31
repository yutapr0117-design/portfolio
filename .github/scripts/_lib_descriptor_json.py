"""ACD 記述子の同じ JSON object にある重複メンバーを、情報を捨てる前に拒む。"""
import json


def _unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"記述子 JSON の同じ object にメンバー名 {key!r} が重複している")
        result[key] = value
    return result


def loads_descriptor(text: str) -> object:
    """JSON の復号境界で名前の衝突を止める。版・型・参照先は呼出側が検証する。

    RFC 8259 §4 は名前の一意性を SHOULD とする。重複名の扱いが実装で異なる入力を、
    ACD の照合では最後の値だけに縮めて測定しない。別 object の同名キーはそのまま残す。
    >>> loads_descriptor('{"score": 0.5, "label": "NaN"}')
    {'score': 0.5, 'label': 'NaN'}
    >>> loads_descriptor('{"permissions": [NaN]}')
    Traceback (most recent call last):
    ...
    ValueError: 記述子 JSON に非有限定数 NaN がある
    """
    def reject_constant(value: str):
        raise ValueError(f"記述子 JSON に非有限定数 {value} がある")

    return json.loads(text, object_pairs_hook=_unique_object, parse_constant=reject_constant)
