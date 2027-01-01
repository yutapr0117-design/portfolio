"""Read the generator's static census declarations without executing it."""
from __future__ import annotations

import ast

_FAMILIES = {"tdm", "ml", "train", "model", "param", "art4"}


def _module_nodes(node):
    """Keep module control-flow assignments, excluding local function/class bodies."""
    yield node
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
        return
    for child in ast.iter_child_nodes(node):
        yield from _module_nodes(child)


def _targets(target, name):
    if isinstance(target, ast.Name):
        return target.id == name
    if isinstance(target, (ast.Tuple, ast.List)):
        return any(_targets(child, name) for child in target.elts)
    if isinstance(target, (ast.Attribute, ast.Subscript)):
        return _targets(target.value, name)
    return False


def _changes(node, name):
    if isinstance(node, (ast.Assign, ast.Delete)):
        return any(_targets(target, name) for target in node.targets)
    if isinstance(node, (ast.AnnAssign, ast.AugAssign, ast.NamedExpr)):
        return _targets(node.target, name)
    if isinstance(node, (ast.For, ast.AsyncFor)):
        return _targets(node.target, name)
    if isinstance(node, (ast.With, ast.AsyncWith)):
        return any(item.optional_vars is not None and _targets(item.optional_vars, name) for item in node.items)
    if isinstance(node, ast.ExceptHandler):
        return node.name == name
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return node.name == name
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        return any((alias.asname or alias.name.split(".")[0]) == name for alias in node.names)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        return _targets(node.func.value, name) and node.func.attr not in {"get", "items", "keys", "values", "copy"}
    return False


def read_mishits(source: str) -> dict[str, set[str]]:
    """Accept one module-level dictionary, with literal sets or set(literal iterable).

    Function/class-local assignments cannot replace the module declaration.
    Reassignments and unsupported expressions are unknown, never empty sets.
    This reads a static declaration, not arbitrary Python execution effects.
    """
    tree = ast.parse(source)
    nodes = list(_module_nodes(tree))
    assignments = [node for node in nodes if _changes(node, "READ_MISHITS")]
    if len(assignments) != 1 or assignments[0] not in tree.body:
        raise ValueError("READ_MISHITS must have one unambiguous module-level declaration")
    declaration = assignments[0]
    if isinstance(declaration, ast.Assign) and len(declaration.targets) == 1:
        target = declaration.targets[0]
    elif isinstance(declaration, ast.AnnAssign):
        target = declaration.target
    else:
        raise ValueError("READ_MISHITS must be a simple assignment")
    if not isinstance(target, ast.Name) or not isinstance(declaration.value, ast.Dict):
        raise ValueError("READ_MISHITS must be a literal dictionary")
    out = {}
    for key, value in zip(declaration.value.keys, declaration.value.values):
        if not isinstance(key, ast.Constant) or not isinstance(key.value, str):
            raise ValueError("READ_MISHITS keys must be literal family names")
        family = key.value
        if family in out or family not in _FAMILIES:
            raise ValueError(f"READ_MISHITS has a duplicate or unknown family: {family!r}")
        if isinstance(value, ast.Call):
            if not (isinstance(value.func, ast.Name) and value.func.id == "set"
                    and len(value.args) <= 1 and not value.keywords):
                raise ValueError(f"READ_MISHITS {family}: unsupported set expression")
            if any(_changes(node, "set") for node in nodes):
                raise ValueError("READ_MISHITS set() constructor is rebound in module scope")
            value = value.args[0] if value.args else ast.Set(elts=[])
            allowed = (ast.Set, ast.List, ast.Tuple)
        else:
            allowed = (ast.Set,)
        if not isinstance(value, allowed) or any(
                not isinstance(item, ast.Constant) or not isinstance(item.value, str) or not item.value
                for item in value.elts):
            raise ValueError(f"READ_MISHITS {family}: expected a static set of nonempty identifiers")
        out[family] = {item.value for item in value.elts}
    if set(out) != _FAMILIES:
        raise ValueError(f"READ_MISHITS is missing families: {sorted(_FAMILIES - set(out))}")
    return out


def read_mishits_failures() -> list[str]:
    """Static-expression and scope controls, including nonempty constructors."""
    source = ('READ_MISHITS = {"tdm": set(), "ml": {"Multics"}, "train": set(), '
              '"model": set(), "param": set(), "art4": set()}\n')
    baseline = {key: ({"Multics"} if key == "ml" else set()) for key in _FAMILIES}
    cases = [("literal", source, baseline),
             ("list constructor", source.replace('{"Multics"}', 'set(["Multics"])'), baseline),
             ("tuple constructor", source.replace('{"Multics"}', 'set(("Multics",))'), baseline),
             ("set constructor", source.replace('{"Multics"}', 'set({"Multics"})'), baseline),
             ("nonempty tdm", source.replace('"tdm": set()', '"tdm": set(["MIT"])'),
              dict(baseline, tdm={"MIT"})),
             ("empty list", source.replace('"tdm": set()', '"tdm": set([])'), baseline),
             ("annotation", source.replace('READ_MISHITS =', 'READ_MISHITS: dict ='), baseline),
             ("local assignment", source + 'def example():\n    READ_MISHITS = {"tdm": {"MIT"}}\n', baseline),
             ("class local", source + 'class Example:\n    READ_MISHITS = {"tdm": {"MIT"}}\n', baseline),
             ("nested only", 'def example():\n    ' + source, None),
             ("second assignment", source + source, None),
             ("conditional assignment", source + 'if flag:\n    ' + source, None),
             ("augmented assignment", source + 'READ_MISHITS |= {}\n', None),
             ("item assignment", source + 'READ_MISHITS["tdm"] = {"MIT"}\n', None),
             ("update", source + 'READ_MISHITS.update({"tdm": {"MIT"}})\n', None),
             ("delete", source + 'del READ_MISHITS\n', None),
             ("loop binding", source + 'for READ_MISHITS in values:\n    pass\n', None),
             ("with binding", source + 'with manager as READ_MISHITS:\n    pass\n', None),
             ("except binding", source + 'try:\n    pass\nexcept Exception as READ_MISHITS:\n    pass\n', None),
             ("unsupported call", source.replace('"tdm": set()', '"tdm": build_set()'), None),
             ("no execution", source.replace('"tdm": set()', '"tdm": __import__("missing_side_effect")'), None),
             ("constructor rebound", 'set = lambda values: {}\n' + source, None),
             ("constructor imported", 'from example import set\n' + source, None),
             ("constructor keyword", source.replace('set()', 'set(values=[])', 1), None),
             ("constructor string", source.replace('set()', 'set("MIT")', 1), None),
             ("computed element", source.replace('{"Multics"}', '{name}'), None),
             ("null element", source.replace('{"Multics"}', '{None}'), None),
             ("numeric element", source.replace('{"Multics"}', '{1}'), None),
             ("duplicate family", source.replace('"ml":', '"tdm":'), None),
             ("unknown family", source.replace('"ml":', '"unknown":'), None),
             ("missing family", source.replace(', "art4": set()', ''), None)]
    errors = []
    for name, text, expected in cases:
        try:
            actual = read_mishits(text)
        except (SyntaxError, ValueError):
            actual = None
        if actual != expected:
            errors.append(f"READ_MISHITS self-test {name}: {actual!r} != {expected!r}")
    return errors


def patent_scope_errors(source: str, rows: list[list[str]]) -> list[str]:
    """Compare census IDs with the generator's declared scope sets, without running it.

    A swap can preserve every count while moving a licence out of the review.
    This tests transcription, not the legal reading or the generator's execution.
    """
    tree = ast.parse(source)
    nodes = list(_module_nodes(tree))
    errors = []
    for scope, name in (("S2", "SCOPE_ACTIVITY"), ("S3", "SCOPE_BEYOND")):
        changes = [node for node in nodes if _changes(node, name)]
        if len(changes) != 1 or changes[0] not in tree.body:
            raise ValueError(f"{name}: expected one module-level declaration")
        stmt = changes[0]
        if not (isinstance(stmt, ast.Assign) and len(stmt.targets) == 1
                and isinstance(stmt.targets[0], ast.Name) and isinstance(stmt.value, ast.Dict)):
            raise ValueError(f"{name}: expected a literal dictionary")
        expected = set()
        for key in stmt.value.keys:
            if not (isinstance(key, ast.Constant) and isinstance(key.value, str) and key.value.strip()):
                raise ValueError(f"{name}: expected a literal SPDX ID")
            if key.value in expected:
                raise ValueError(f"{name}: duplicate SPDX ID {key.value}")
            expected.add(key.value)
        # Rows have passed census_table_rows (unique IDs, 11 columns, paired grants and scopes).
        observed = {row[1].strip("`") for row in rows if row[5] == scope}
        if observed != expected:
            errors.append(f"{scope} / {name}: missing in census {sorted(expected - observed)}, "
                          f"unexpected in census {sorted(observed - expected)}")
    return errors


def patent_scope_failures() -> list[str]:
    source = 'SCOPE_ACTIVITY = {"A": "acts"}\nSCOPE_BEYOND = {"B": "products"}\n'
    rows = [["", f"`{key}`", "", "", "明示", scope] for key, scope in zip("ABC", ("S2", "S3", "S1"))]
    errors = []
    for label, code, data, ok in (
            ("valid", source, rows[::-1], True),
            ("swap S2/S3", source, [rows[0][:5] + ["S3"], rows[1][:5] + ["S2"], rows[2]], False),
            ("swap S1/S3", source, [rows[0], rows[1][:5] + ["S1"], rows[2][:5] + ["S3"]], False),
            ("missing S2", source, rows[1:], False),
            ("reassigned", source + "SCOPE_ACTIVITY = {}\n", rows, False),
            ("mutated", source + "SCOPE_BEYOND.clear()\n", rows, False),
            ("duplicate", source.replace('{"A":', '{"A": "other", "A":'), rows, False),
            ("computed", source.replace('"A":', 'key(): '), rows, False)):
        try:
            valid = not patent_scope_errors(code, data)
        except ValueError:
            valid = False
        if valid != ok:
            errors.append(f"patent scope self-test: {label}")
    return errors
