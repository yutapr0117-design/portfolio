"""Check 493: 採用者フォームの query が指定する template を省略せず照らす。"""
from html import unescape
from pathlib import Path
import re
import tempfile
from urllib.parse import parse_qs


_NEW_QUERY = re.compile(r'''issues/new\?([^\s<>()`"']*)''')


def issue_template_problems(forms: Path, documents: list[tuple[str, str]]) -> tuple[int, list[str]]:
    """単純な URL 記法の template query を読み、件数と未解決の理由を返す。"""
    count, problems = 0, []
    for source, text in documents:
        for match in _NEW_QUERY.finditer(text):
            try:
                query = parse_qs(unescape(match.group(1)).split("#", 1)[0], keep_blank_values=True, errors="strict")
            except ValueError:
                problems.append(f"{source}: issue form の query を復号できない")
                continue
            if "template" not in query:
                continue  # 通常の issue 作成 URL を template 選択の主張として数えない。
            count += 1
            values = query["template"]
            if len(values) != 1 or not values[0]:
                problems.append(f"{source}: template は空でない値をちょうど 1 個指定する ({len(values)} 個)")
                continue
            name = values[0]
            path = forms / name
            # 値を丸ごと読む際に、以前の basename 限定から directory 外の読取へ広げない。
            if (name in (".", "..") or any(c in name for c in ("/", "\\", "\0"))
                    or path.resolve().parent != forms.resolve()):
                problems.append(f"{source}: template は ISSUE_TEMPLATE 内のファイル名で指定する")
                continue
            if not path.is_file():
                problems.append(f"{source} → {name}")
                continue
            body = path.read_text(encoding="utf-8")
            problems += [f"{name}: 鍵 {key} が無い" for key in ("name", "description", "body")
                         if not re.search(rf"(?m)^{key}:", body)]
    return count, problems


def issue_template_examples() -> tuple[int, list[str]]:
    """架空のフォームと query だけを使い、GitHub の UI や実際の受付には触れない。"""
    problems = []
    with tempfile.TemporaryDirectory(prefix="acd-issue-template-") as td:
        root = Path(td)
        forms = root / ".github/ISSUE_TEMPLATE"
        forms.mkdir(parents=True)
        body = "name: Fixture\ndescription: Synthetic form\nbody: []\n"
        (forms / "acd-use.yml").write_text(body, encoding="utf-8")
        (forms.parent / "outside.yml").write_text(body, encoding="utf-8")
        base = "https://github.com/example/project/issues/new?"
        fixed = ("ADOPTING.md", base + "template=acd-use.yml")
        cases = (
            ("existing", "template=acd-use.yml", False),
            ("missing", "template=acd-use.yml.missing", True),
            ("encoded-missing-suffix", "template=acd-use.yml%2Emissing", True),
            ("encoded-existing-dot", "template=acd-use%2Eyml", False),
            ("parameter-order", "labels=acd&template=acd-use.yml", False),
            ("empty", "template=", True),
            ("no-equals", "template", True),
            ("duplicate-same", "template=acd-use.yml&template=acd-use.yml", True),
            ("duplicate-different", "template=acd-use.yml&template=absent.yml", True),
            ("parent-directory", "template=../outside.yml", True),
            ("encoded-parent-directory", "template=%2e%2e%2foutside.yml", True),
            ("absolute-path", "template=" + str(forms.parent / "outside.yml"), True),
            ("encoded-backslash", "template=..%5Coutside.yml", True),
            ("fragment", "template=acd-use.yml#preview", False),
            ("template-in-other-value", "title=template%3Dabsent.yml&template=acd-use.yml", False),
            ("encoded-key", "templat%65=acd-use.yml", False),
            ("html-ampersand", "labels=acd&amp;template=acd-use.yml", False),
            ("invalid-utf8", "template=%ff.yml", True),
        )
        for label, query, expected_error in cases:
            count, errors = issue_template_problems(forms, [fixed, ("README.md", base + query)])
            if bool(errors or count < 2) != expected_error:
                problems.append(label)
        count, errors = issue_template_problems(forms, [fixed, fixed, ("README.md", base + "title=generic")])
        if count != 2 or errors:
            problems.append("generic-issue-not-a-template-claim")
        (forms / "acd-use.yml").write_text("name: Fixture\ndescription: Synthetic form\n", encoding="utf-8")
        count, errors = issue_template_problems(forms, [fixed, fixed])
        if count != 2 or not any("body" in error for error in errors):
            problems.append("required-form-key")
    return len(cases) + 2, problems
