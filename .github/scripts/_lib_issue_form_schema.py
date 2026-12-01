"""Check 493: 採用者フォームの必須値と入力欄の基礎構造を YAML として検査する。"""
import re
import yaml


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def issue_form_problems(text: str) -> list[str]:
    """GitHub の基本的な form schema の誤りを返す。URL 解決・受付の実測ではない。"""
    try:
        form = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        return [f"YAML を読めない ({type(exc).__name__})"]
    if not isinstance(form, dict):
        return ["form が mapping でない"]
    bad = [f"{key} が空でない文字列でない" for key in ("name", "description") if not _text(form.get(key))]
    if _text(form.get("name")) and len(form["name"].strip()) <= 3:
        bad.append("name が4文字未満")
    body = form.get("body")
    if not isinstance(body, list) or not body:
        return bad + ["body が空でない入力欄の配列でない"]
    inputs, ids = 0, set()
    for i, field in enumerate(body):
        where = f"body[{i}]"
        if not isinstance(field, dict):
            bad.append(f"{where} が mapping でない")
            continue
        kind = field.get("type")
        if kind not in ("markdown", "input", "textarea", "dropdown", "checkboxes", "upload"):
            bad.append(f"{where}.type が有効な入力型でない")
            continue
        inputs += kind != "markdown"
        if "id" in field:
            ident = field["id"]
            if not isinstance(ident, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", ident) or ident in ids:
                bad.append(f"{where}.id が不正か重複")
            if isinstance(ident, str):
                ids.add(ident)
        attrs = field.get("attributes")
        if not isinstance(attrs, dict):
            bad.append(f"{where}.attributes が mapping でない")
            continue
        key = "value" if kind == "markdown" else "label"
        # checkboxes の上位 label の欠落判定はこの基本検査の範囲外 (公式の例と表が一致しない)。
        if (kind != "checkboxes" or key in attrs) and not _text(attrs.get(key)):
            bad.append(f"{where}.{key} が空でない文字列でない")
        if kind in ("dropdown", "checkboxes"):
            options = attrs.get("options")
            if not isinstance(options, list) or not options:
                bad.append(f"{where}.options が空でない配列でない")
            else:
                names = [x.get("label") if isinstance(x, dict) else None for x in options] if kind == "checkboxes" else options
                if not all(_text(x) for x in names) or len(set(x for x in names if isinstance(x, str))) != len(names):
                    bad.append(f"{where}.options の値が文字列でないか空・重複")
                if kind == "checkboxes" and any(isinstance(x, dict) and "required" in x and type(x["required"]) is not bool for x in options):
                    bad.append(f"{where}.options.required が真偽値でない")
        if "validations" in field:
            validations = field["validations"]
            if not isinstance(validations, dict) or ("required" in validations and type(validations["required"]) is not bool):
                bad.append(f"{where}.validations / required の型が不正")
    if not inputs:
        bad.append("body に利用者の入力欄が無い (markdown の説明だけ)")
    return bad


def issue_form_regressions() -> list[str]:
    """実受付に触れず、空の鍵を『フォームあり』とした形と通常の入力欄を対照する。"""
    input_field = {"type": "input", "id": "project", "attributes": {"label": "Project"}, "validations": {"required": True}}
    valid = {"name": "Adoption", "description": "Synthetic form", "body": [input_field]}
    cases = [
        ("input", valid, False),
        ("root list", [], True),
        ("all null", {"name": None, "description": None, "body": None}, True),
        ("boolean description", {**valid, "description": True}, True),
        ("short name", {**valid, "name": "Use"}, True),
        ("blank name", {**valid, "name": " \t"}, True),
        ("body empty", {**valid, "body": []}, True),
        ("body scalar", {**valid, "body": "input"}, True),
        ("body mapping", {**valid, "body": input_field}, True),
        ("scalar field", {**valid, "body": ["input"]}, True),
        ("markdown only", {**valid, "body": [{"type": "markdown", "attributes": {"value": "Explanation"}}]}, True),
        ("type missing", {**valid, "body": [{"attributes": {"label": "Project"}}]}, True),
        ("type invalid", {**valid, "body": [{**input_field, "type": "textbox"}]}, True),
        ("attributes empty", {**valid, "body": [{**input_field, "attributes": None}]}, True),
        ("label empty", {**valid, "body": [{**input_field, "attributes": {"label": ""}}]}, True),
        ("duplicate id", {**valid, "body": [input_field, {**input_field, "attributes": {"label": "Other"}}]}, True),
        ("same label distinct ids", {**valid, "body": [input_field, {**input_field, "id": "other"}]}, False),
        ("invalid id", {**valid, "body": [{**input_field, "id": "a b"}]}, True),
        ("quoted boolean", {**valid, "body": [{**input_field, "validations": {"required": "true"}}]}, True),
        ("dropdown", {**valid, "body": [{"type": "dropdown", "attributes": {"label": "Version", "options": ["1.4", "1.5"]}}]}, False),
        ("dropdown empty", {**valid, "body": [{"type": "dropdown", "attributes": {"label": "Version", "options": []}}]}, True),
        ("dropdown boolean", {**valid, "body": [{"type": "dropdown", "attributes": {"label": "Version", "options": [True]}}]}, True),
        ("dropdown duplicate", {**valid, "body": [{"type": "dropdown", "attributes": {"label": "Version", "options": ["same", "same"]}}]}, True),
        ("checkboxes", {**valid, "body": [{"type": "checkboxes", "attributes": {"label": "Confirm", "options": [{"label": "True", "required": True}]}}]}, False),
        ("checkbox upper label omitted", {**valid, "body": [{"type": "checkboxes", "attributes": {"options": [{"label": "True"}]}}]}, False),
        ("checkbox upper label blank", {**valid, "body": [{"type": "checkboxes", "attributes": {"label": "", "options": [{"label": "True"}]}}]}, True),
        ("checkbox scalar", {**valid, "body": [{"type": "checkboxes", "attributes": {"label": "Confirm", "options": ["True"]}}]}, True),
        ("textarea", {**valid, "body": [{**input_field, "type": "textarea"}]}, False),
        ("upload", {**valid, "body": [{**input_field, "type": "upload"}]}, False),
    ]
    bad = [f"form regression: {name}" for name, value, expected in cases
           if bool(issue_form_problems(yaml.safe_dump(value))) != expected]
    if not issue_form_problems("name: Adoption\ndescription: Form\nbody: [\n"):
        bad.append("form regression: malformed YAML")
    return bad
