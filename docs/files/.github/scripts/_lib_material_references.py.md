---
file: .github/scripts/_lib_material_references.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_register_structure.py (Check 474c) / .github/scripts/_lib_dossier.py (AGAINST_FILES)
---

# .github/scripts/_lib_material_references.py

## What

提出材料の「所在」セルで、against のファイル名と結び付いた #N を読む。
フル名・短縮名、登録済みの分冊、単純な Markdown リンクに対応し、番号の直後を状態の印の検査へ渡す。

## Why

従来は `against.md` に直結する #N だけを読んだ。`against-2.md` を名指したり、
既存の参照をクリックできるリンクへ変えたりすると、その番号の状態検査が消えた。
別の行に正常な参照があれば、古い状態を残したまま表全体が成功していた。
資料の参照を読みやすくしたことで、register の状態との照合を失わないための読み手である。

## How

`named_register_references(cell)` は #N を group 1 に持つ match の list を返す。
名指しするファイルの一覧は `AGAINST_FILES` から導出し、別の一覧を作らない。
呼出側は match の末尾から直後の状態の印を読み、register の現状態と照らす。

## Constraints

- 「所在」セルの、登録された against ファイルを名指す形が対象。他文書の #N を register へ割り当てない。
- 読むのは表示された名指しと番号であり、リンク先URLの到達性や番号の帰属先の冊までは保証しない。
- Markdown 全般の構文解析ではなく、通常の名前表記と単純なリンクだけを対象とする。
- 反論の意味や状態の妥当性を決めず、既に記録された状態との一致を保つ。実資料を書き換えない。

## Change impact

Check 474 に20条件の合成対照を接続する。正常な名前、分冊、リンク、参照が複数あるセル、
未記入の印を見つける位置、対象外の名前を一緒に検証する。

## Audience-specific notes

- **実装者**: 分冊は `AGAINST_FILES` を更新する。状態の印が無い参照を読み手側で除外しない。
- **監査人**: リンク化前後で照らす番号と状態を保つための検査であり、内容の法的判断ではない。
