"""版を確定するときの非 operative な機械記述子の生成。

本文と既存の記述子を読み、JSON 文字列を返す。凍結・pin・書き込みは行わない。
条の表は 1.5 の書き直しに対応し、statusAtFixing と説明の参照先は生成する版から決める。
Check 451g が schema 1 / 2 からの生成と、前版の状態・説明の持ち越しを検証する。
"""
from __future__ import annotations

import json
from pathlib import Path

from _lib_draft_markers import NOTICE_LEAD, clause_by_lead


# 次版の記述子の textRedistribution の注 (errata E10 を閉じる鍵・§16.4 の機械可読の写し)。Check 451g が、草案の §16.4 の鍵の語を
#   この注が落としていないかを照らす (2026-11-16・9b: 1.4 草案の §16.4 は「ACD- を含む・大文字小文字を問わない・前の Steward・
#   折り返しは改変でない」へ動いたが、注は「ACD- で始まる」のまま残っていた —— 確定すると記述子が本文と違うことを言う)
TEXT_REDISTRIBUTION_NOTE = (
    "Anyone may copy and distribute the text of this Dedication verbatim. A modified text may not be distributed under a name "
    "that contains \"Autonomous Commons Dedication\" or an identifier that contains \"ACD-\" followed by a digit, in either case "
    "regardless of case. Making a modified text is not restricted, and one may be distributed under any other name and "
    "identifier. Differences of line breaking, indentation, or markup are not modifications. "
    "Not modified texts: a translation that is identified as one and states that the English text prevails; a "
    "re-encoding that is identified as one and leaves the words unchanged; and a new version that the Steward publishes under "
    "a version number and identifier that no earlier text published by the Steward or a former Steward, other than a draft identified as such, has "
    "borne. This restriction concerns the text of this Dedication as a document; it is not a term of the Work (section 10.7).")
# 草案の §16.4 に在れば注にも在るべき語 (Check 451g)
#   語は「どの部分の語か」が分かる句にする: "contains" だけだと名前の側にも在り、識別子の側を「begins with」へ戻しても通った
#   (mutation で実測・2026-11-16)
TEXT_REDISTRIBUTION_TERMS = ("name that contains", "identifier that contains", "regardless of case", "any other name and identifier",
                             "version number and identifier", "a former Steward", "translation", "re-encoding",
                             "draft identified as such", "Differences of line breaking, indentation, or markup are not modifications")


# 1.5 の書き直し (2026-11-24・議題 15) の条の番号。記述子の key ごとに 1.5 の条を置く (1 つの旧条が複数の新条へ分かれるので、
#   条から条への写しでは決まらない)。1.4 以前から引き継いだ key がここに無ければ descriptor() が止まる
CLAUSES_1_5 = {
    "reusableByAnyone": "10.3",
    **{k: "2.2" for k in ("use", "studyAndAnalysis", "reverseEngineering", "reproduction", "modification", "distribution",
                          "commercialUse", "computationalUse", "machineLearningTraining", "textAndDataMining",
                          "databaseExtraction")},
    "sublicensing": "2.4", "relicensingUnderAnyTerms": "4.3", "modelAndOutputUnencumbered": "4.1",
    "patentUse": "2.3", "patentUseForTraining": "2.3",
    **{k: "4.2" for k in ("attribution", "noticeRetention", "stateChanges", "sourceDisclosure", "reciprocalLicensing",
                          "actOfAcceptance", "fieldOfUseRestriction")},
    "tdmReservation": "3.1", "patentRetaliation": "4.1", "termination": "4.1", "trademarkGrant": "6.2",
    "governingLawSpecified": "9.3", "textRedistribution": "10.5",
    "noAssertionOfCoveredRights": "2.5", "noCollateralObligationByDedicator": "5.1",
    "noAssertionOfLicensedPatentClaims": "2.5",
    "rightAssertedByDedicator": "3.2", "recipientMustDetermineWhichParts": "3.2",
    "warranty": "8.1", "liability": "8.2",
}
OUT_OF_SCOPE_1_5 = ("6.2", "6.4", "6.1", "2.6")


def descriptor_comment(v: str, body: str) -> str:
    """版をまたいで説明を複写せず、本文で識別した条を引く。"""
    language, _ = clause_by_lead(body, (
        "English is the authoritative language of this Dedication.",
        "This Dedication specifies no governing law and no forum. This English text prevails",
    ))
    definition, _ = clause_by_lead(body, '"Dedication" means')
    if not language or not definition:
        raise SystemExit("記述子の説明に必要な言語の条または Dedication の定義を本文から読めない")
    return (
        f"NON-OPERATIVE. The operative terms are LICENSES/ACD-{v}.txt; where this file and the text differ, "
        f"the text governs (ACD-{v} section {language} for language, section {definition} for what the Dedication is). "
        "Every entry with a clause key cites the clause it comes from, and a blocking CI check verifies that each cited "
        "clause exists in the text. name, version, text, and steward identify this file; statusAtFixing records outside "
        "facts on the date this file was fixed and is not drawn from any clause. "
        f"Any adopter of ACD-{v} may copy this file verbatim.")


def recite_1_5(d: dict) -> None:
    """記述子の clause を 1.5 の番号へ。key が一覧に無ければ止める (古い番号のまま残すと 451 が別の条を指す記述子を通しうる)。"""
    for part in [d] + [x for x in d.values() if isinstance(x, dict)]:
        for k, x in part.items():
            if isinstance(x, dict) and "clause" in x:
                if k not in CLAUSES_1_5:
                    raise SystemExit(f"記述子の key {k} の 1.5 の条が CLAUSES_1_5 に無い")
                x["clause"] = CLAUSES_1_5[k]
                if k != "textRedistribution" and "Section 5.2" in x.get("note", ""):
                    del x["note"]
    if len(d["outOfScope"]) != len(OUT_OF_SCOPE_1_5):
        raise SystemExit("記述子の outOfScope の件数が OUT_OF_SCOPE_1_5 と違う")
    for x, c in zip(d["outOfScope"], OUT_OF_SCOPE_1_5):
        x["clause"] = c


def descriptor(v: str, prev: str, body: str, date: str, licenses_dir: Path) -> str:
    raw = (licenses_dir / f"ACD-{prev}.machine.json").read_text(encoding="utf-8")
    d = json.loads(raw.replace(f"ACD-{prev}", f"ACD-{v}").replace(f'"{prev}"', f'"{v}"').replace(f"Dedication {prev}", f"Dedication {v}"))
    d["notice"] = " ".join(" ".join(x.split()) for x in clause_by_lead(body, NOTICE_LEAD)[1].splitlines()
                           if x.strip() and len(x) - len(x.lstrip()) >= 11)
    status = {"date": date, "osiApproved": False, "spdxListed": False, "legalReview": False,
              "note": "True on the date above. LICENSES/FROZEN.md records what has happened since."}
    # 状態の key は凍結すると承認の日に偽になるので、日付つきの記録へ移す (ACD-1.4-CHANGELIST-VERIFICATION.md「確定前検証（段 7）」・2026-11-24 に本体から分けた)。
    if "osiApproved" in d:
        d["schemaVersion"] = 2
        out = {}
        for k, val in d.items():
            if k in ("osiApproved", "spdxListed"):
                continue
            out[k] = val
            if k == "steward":
                out["statusAtFixing"] = status
        d = out
        d["permissions"] = {**{k: x for k, x in d["permissions"].items() if k == "use"},
                            "studyAndAnalysis": {"value": True, "clause": "4.2"},
                            "reverseEngineering": {"value": True, "clause": "4.2"},
                            **{k: x for k, x in d["permissions"].items() if k != "use"}}
        d["reservationsAndLimits"]["textRedistribution"]["note"] = TEXT_REDISTRIBUTION_NOTE
        out = {}
        for k, val in d.items():
            out[k] = val
            if k == "reservationsAndLimits":
                out["covenants"] = {
                    "noAssertionOfCoveredRights": {"value": True, "clause": "5.1"},
                    "noCollateralObligationByDedicator": {"value": True, "clause": "5.2", "note": "Section 5.2, paragraph (b)."},
                    "noAssertionOfLicensedPatentClaims": {"value": True, "clause": "8.6"},
                }
                out["machineGeneratedMaterial"] = {
                    "rightAssertedByDedicator": {"value": False, "clause": "9.2"},
                    "recipientMustDetermineWhichParts": {"value": False, "clause": "9.3"},
                }
        d = out
    if v == "1.5":
        recite_1_5(d)
        d["reservationsAndLimits"]["textRedistribution"]["note"] = TEXT_REDISTRIBUTION_NOTE
    # schema 2 の前版にも旧日付・旧説明がある。schema 1 からの移行時だけ更新してはいけない。
    # 承認・収録・法律家の確認は版ごとの外部事実なので、前版の true を新版へ継承しない。
    d["statusAtFixing"] = status
    d["$comment"] = descriptor_comment(v, body)
    return json.dumps(d, ensure_ascii=False, indent=2) + "\n"
