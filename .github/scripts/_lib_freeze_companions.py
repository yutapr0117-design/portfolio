"""版確定で役割が変わる裏面を、旧版の散文を複製せずに作る。本文・記述子は生成しない。"""
from __future__ import annotations


def freeze_companions(version: str, previous: str, following: str, day: str, *, changes_pointer: bool = True) -> dict[str, str]:
    """file名・基準版・状態・確定日を同じ引数から導く。旧版mirrorは入力にしない。"""
    frozen = f"ACD-{version}.txt"
    history = f"ACD-{version}-CHANGELIST.md"
    draft = f"ACD-{following}-DRAFT.txt"
    changelist = f"ACD-{following}-CHANGELIST.md"
    changes = f"CHANGES-ACD-{following}.txt"
    rows = {
        frozen: (
            f"LICENSES/{history} / LICENSES/FROZEN.md",
            f"ACD-{version} の確定した英語本文。{day} に草案から確定・凍結した。直前の確定版は ACD-{previous}。",
            "採用や審査で参照するテキストの版を一意に定める。",
            f"prepare_version_freeze.py が草案の本文と確定ヘッダから作る。変更の理由と確定時の草案ヘッダは `{history}` で読む。",
            "FROZEN.md の FREEZE-DATA が本文のbyteを固定する。凍結した本文を直接改訂しない。",
            f"改善は `{draft}` で行い、確定済みの説明はその版を名指して書く。"),
        f"ACD-{version}.machine.json": (
            f"LICENSES/{frozen} / LICENSES/FROZEN.md",
            f"ACD-{version} の本文の権利・条番号へ辿るための非operativeな機械可読記述子。{day} の確定物。",
            "採用者や検査器が、どの版のどの条に依拠する値かを確認できるようにする。",
            f"prepare_version_freeze.py が直前の版の記述子と ACD-{version} の本文を使って作る。条番号・通知文・各値は `{frozen}` と照合する。",
            f"正文は `{frozen}`。この索引は権利を増減しない。記述子自身も FREEZE-DATA の固定対象である。",
            "本文と記述子の対応に誤りを見つけたら記録し、凍結したbyteを上書きせず次版で直す。"),
        f"ACD-{version}.spdx.xml": (
            f"LICENSES/{frozen} / .github/scripts/generate_spdx_license_xml.py",
            f"ACD-{version} の英語本文を SPDX のライセンス記述用XMLの形へ変換した確定物。{day} に作成。",
            "本文とXMLの差を再生成で照合できるようにする。XMLの存在自体は外部の収録や承認を示さない。",
            f"`python3 .github/scripts/generate_spdx_license_xml.py --version {version} --check` で `{frozen}` からの再生成結果と照合する。",
            "凍結したXMLを手で編集しない。本文が単一の入力で、FREEZE-DATA がXMLのbyteも固定する。",
            f"生成器の変更時も既存の凍結出力を保持し、版を明示した `--version {version} --check` で一致を確かめる。"),
        draft: (
            f"LICENSES/{changelist} / LICENSES/{frozen}",
            f"ACD-{following} の作業中の草案。{day} に ACD-{version} の確定本文を基に作り始めた。",
            f"凍結した ACD-{version} の本文を保ちながら、次版の変更を検討する。",
            f"本文の変更は `{changes}` の英文一覧と `{changelist}` の理由・費用へ同時に記録し、差分と照合する。",
            "草案は未適用・未提出の作業場である。確定済みの正文とは区別する。",
            "確定する日は prepare_version_freeze.py と既存の提出ゲートに従い、本文と説明の対応を確認する。"),
        changelist: (
            f"LICENSES/{draft} / LICENSES/{frozen}",
            f"ACD-{version} から ACD-{following} の草案へ加える変更の理由と費用の記録。{day} に空の表から始めた。",
            "英文の変更一覧と、各変更を採る理由・費用を同じ本文差分へ結び付ける。",
            f"変更が入るときに表へ足し、`{changes}` と `{draft}` の差分へ当てる。",
            "件数や条番号を裏面へ複写しない。現在の表と本文が根拠である。",
            "版を確定すると、確定時点の草案ヘッダがこの記録の付録へ保存される。"),
        changes: (
            f"LICENSES/{draft} / LICENSES/{changelist}",
            f"ACD-{version} から ACD-{following} 草案への英文の変更一覧。{day} に次版の一覧として作成。",
            "長い変更一覧を本文ファイルの外に置き、草案の本文との差を照合できるようにする。",
            f"変更の箇条を足し、`_lib_draft_counts.with_changes()` を通して `{draft}` の冒頭へ組み合わせて読む。",
            "一覧の引用・条番号・語数を同じ版の本文と照合する。",
            "確定すると一覧をCHANGELISTの付録へ保存し、このfileは保存先を指すpointerになる。次版の一覧も別fileへ作る。"),
        f"ACD-{version}-DRAFT.txt": (
            f"LICENSES/{frozen} / LICENSES/{draft}",
            f"ACD-{version} が {day} に確定済みであることを知らせるpointer。作業中の草案本文はここには置かない。",
            "旧草案への参照から確定本文と次の作業場へ辿れるようにする。",
            f"確定本文は `{frozen}`、次の草案は `{draft}` を読む。",
            "HAS BEEN FROZEN の印を保ち、作業中の草案として選ばせない。",
            "過去の確定日と版の説明を、次版の現在の状態へ置き換えない。"),
        history: (
            f"LICENSES/{frozen} / LICENSES/ACD-{previous}.txt",
            f"ACD-{previous} から ACD-{version} へ採った変更の記録。{day} の確定時点の草案ヘッダを付録へ保存した。",
            "確定本文と、変更を採った理由・その時点の一覧を結び付けて残す。",
            f"変更表と付録を `{frozen}` に当てて読む。次版の変更は `{changelist}` に記録する。",
            "確定時点の記録を次版の作業一覧として書き換えない。",
            "過去の記録への訂正が必要なら時点と対象版を明記し、保存した本文や付録と区別する。"),
        f"CHANGES-ACD-{version}.txt": (
            f"LICENSES/{history} / LICENSES/{changes}",
            f"ACD-{version} の変更一覧が {day} に確定時の付録へ保存されたことを知らせるpointer。",
            "旧一覧への参照を失わず、保存した一覧と次版の一覧を区別する。",
            f"確定時の逐語の一覧は `{history}` の付録、次版の一覧は `{changes}` を読む。",
            "このpointerに作業中の変更の箇条を加えない。",
            "次の草案への変更は次版の一覧とCHANGELISTへ記録する。"),
    }
    if not changes_pointer:
        del rows[f"CHANGES-ACD-{version}.txt"]
    documents = {}
    sections = ("What", "Why", "How", "Constraints", "Change impact")
    for name, (canonical, *paragraphs) in rows.items():
        rel = f"LICENSES/{name}"
        documents[name + ".md"] = (
            f"---\nfile: {rel}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {day}\n"
            f"canonical-ref: {canonical}\n---\n\n# {rel}\n\n"
            + "".join(f"## {heading}\n\n{text}\n\n" for heading, text in zip(sections, paragraphs))
            + "## Audience-specific notes\n\n- **監査人**: この説明が指すfileの版・状態・根拠を原本で確認する。\n")
    return documents


def selftest_errors() -> list[str]:
    """旧版散文を使わず、確定物・次版・pointerの役割と参照版を保持する対照。"""
    documents = freeze_companions("9.9", "9.8", "9.10", "2030-02-03")
    problems = []
    if len(documents) != 9:
        problems.append("freeze companions: 9 lifecycle surfaces required")
    for name, text in documents.items():
        if f"file: LICENSES/{name[:-3]}\n" not in text or "last-updated: 2030-02-03\n" not in text:
            problems.append(f"freeze companions: metadata {name}")
        if any(stale in text for stale in ("ACD-1.3", "ACD-1.4", "§16.1", "2026-10-25")):
            problems.append(f"freeze companions: stale copied prose {name}")
    checks = {
        "ACD-9.9.txt.md": ("ACD-9.9 の確定した英語本文", "ACD-9.8", "ACD-9.9-CHANGELIST.md"),
        "ACD-9.9.machine.json.md": ("ACD-9.9 の本文", "正文は `ACD-9.9.txt`"),
        "ACD-9.9.spdx.xml.md": ("--version 9.9 --check", "ACD-9.9.txt"),
        "ACD-9.10-DRAFT.txt.md": ("ACD-9.10 の作業中の草案", "ACD-9.9 の確定本文"),
        "ACD-9.10-CHANGELIST.md.md": ("ACD-9.9 から ACD-9.10", "空の表"),
        "CHANGES-ACD-9.10.txt.md": ("ACD-9.9 から ACD-9.10", "次版の一覧も別file"),
        "ACD-9.9-DRAFT.txt.md": ("確定済みであることを知らせるpointer", "ACD-9.10-DRAFT.txt"),
        "ACD-9.9-CHANGELIST.md.md": ("ACD-9.8 から ACD-9.9", "付録へ保存"),
        "CHANGES-ACD-9.9.txt.md": ("知らせるpointer", "ACD-9.9-CHANGELIST.md", "CHANGES-ACD-9.10.txt"),
    }
    for name, required in checks.items():
        if any(fragment not in documents.get(name, "") for fragment in required):
            problems.append(f"freeze companions: wrong lifecycle or version {name}")
    without = freeze_companions("9.9", "9.8", "9.10", "2030-02-03", changes_pointer=False)
    if set(without) != set(documents) - {"CHANGES-ACD-9.9.txt.md"}:
        problems.append("freeze companions: mirror for absent historical CHANGES")
    return problems
