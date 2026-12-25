#!/usr/bin/env python3
"""Check LC17 citations against the trial or an explicitly supplied candidate.

OpenAI Codex / 議題137・157の未採用資料。ライセンスの本文・合否判定ではない。
Use Python 3.10+ with its standard library. No repository modifications.
    python3 -I check_lc17.py
    python3 -I check_lc17.py --candidate path/to/candidate.txt
    python3 -I check_lc17.py --self-test
Exit 0 = references stable, 1 = review needed, 2 = invalid input.
The reference set is embedded so that this check works before any case merges.
It tests citations and wording, never legal equivalence or approval.
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys

# Normalised clause text at 7444ec1f6245439ae52b1cef2ba26c5cf38876f2 (TRIAL-1.7-FULL-TEXT.md).
BASE = {
    "1.1": "65ff0227875c2db80d6fe1691c294e8e26a11cd14f6927a13c2a5a211a7a50d1",
    "1.2": "8c9ff32c1d5ce5eacb6f774bb2bbdc00d0b9af7170a2f535449af06f447104ea",
    "1.3": "f4a3ea0e0eaabe6b95463d3e8c98c6563721e8f169e51a2cbffaa21f910eb20a",
    "1.4": "eb2968f6d725601e8a41b1b54d47c23adf3a4700e3e765e3915088d82d043f04",
    "1.5": "49e139cdc0efe3093fb7330aa9d8f51b2b78bd12441625da32f001d9eab55279",
    "1.6": "bcbd4e6fae8e98e5c2983d58b505002bb03dedbea2ee2957e055aaa13fbd9a1c",
    "1.7": "83be19fea887d48c4f7ba8d602fc38a627e6ce8cc7153e69877cd615d98ca93b",
    "1.8": "50a5a87df9e2074bb14ebc724d5f5c9acea47e45a4d6eac54888a5322ea59616",
    "1.9": "463c616641f1fa3f114082fe62cadf393ad3f6d7405147e1f4c86d90a3ba90d5",
    "1.10": "e833562381759c18153af215fde72833e330fec43e03ebd207f339725689cc36",
    "1.11": "035c7653355c3f34074d9d4591c3b3a5792b6b75311171165d71bc75cd718e1f",
    "1.12": "b469c99f0c73a9b296cb09087061543b6b1bb782a662516cc3e373c550d50af1",
    "1.13": "b00654c7c58039733e9636ca157ee26f661fdad5b14cc74205dbc523e7533576",
    "2.1": "a3a5a3997ef4a29a28ebef0726dad25a5d0bafb29173fe4d90387c0cad62ed77",
    "2.2": "068f1bdab584577f9b438340c0080a6def31de5c8f30a8975fb242198fe63203",
    "2.3": "28a9143bdc53bf90bb28d19aa8c72fec8477c496c8204f239e7f61b37ed1c1eb",
    "2.4": "590fd7b7ca855a6bb9ef492f48d3f08f4d5406424e4a4ab8174a73ab5c6325f6",
    "2.5": "1a4e0520341fa90ef66d990cf661daf8e3d9c9daa78573a7af922b6c7bed1725",
    "2.6": "4b96fa0eb12845cda92c13b87d11bc2567b455540a798995f185a09cc22dde27",
    "2.7": "8ff2c84498820d1c06b79f94b53d1c651dd4d282de54d8d2eee85d0c7b3ebc77",
    "3.1": "616f281f919fe9cd411155425870a343c3fad2b6da302cc468d632cf21ea097d",
    "3.2": "7e48fc71b2f7da18ff423af0334d5cd0646cabf275b0c364ca229ab6e92af730",
    "4.1": "e20fd7f7a101ed5701076f6c354531d0482711bfd9f82bf1b6ca9e4e4123742c",
    "4.2": "cc241ab4bbf794393952b5a3e4c1442f6611f6cb593f58ce16f201178fcb2f8b",
    "4.3": "61470ca02679628884975ef881f69762457b0d93bf78488142cd944277cbd15f",
    "4.4": "415bdbdafffcf9b3ee01d017b4cc635ec7f20aa0dc4980690cf52a6c441f4ee2",
    "5.1": "094714028281a2aea40b02864c58465aef91e2d3cd46626d20de5ed602ded289",
    "5.2": "9daa74502ed7eb424b1b11902b910f5b979f7770527783b7e0b6df13c4127043",
    "5.3": "a36ed19d8c1fa2273abce2f1f7841cdd4c56c4a525c85f501923a479d71a18c0",
    "5.4": "5331b784fbc6faddbbabd646d3f745e193dd634bb6464ce17ede57e4c6bef34c",
    "5.5": "43bde5e626161cf8dd2477e1fc16ddb561c1ab1cd5a62d73d0c973c012d4cdf1",
    "5.6": "82d752cdd3a23abd1cd0371f62410e0aaeac1b806d3018308016512ddb86ba03",
    "6.1": "2dd1e6b1b3ad3f7ff40eb36d61582f0703e83e456d573b8d7d7050e3a68614ed",
    "6.2": "0a174e455afbdaa6f62d1a28304164609def38671f6e0e85925ca2a9adf8aefc",
    "6.3": "18e17a343b9bf99e4e3419e8318c9e086eab8b1964dd587c246fe040325a641a",
    "6.4": "6a5bdc08aff148bc071a66c753e35514ec44080f356ef076ad7877e6f8a81dbf",
    "6.5": "c2bb209f0a18794098f49b06bdf576ace31ecb8823c8a2a89b3feb56863efe78",
    "7.1": "f3583f894e06a016fdd5cf6871a9967f03f38db8e6a6caafe93c230c99c11d9c",
    "7.2": "5d0afe49594e8a614e8bad7f29453ba2bfe9aefd0a89913429afcf11ec705ff3",
    "7.3": "7c7dbbb74aa12d1451ac4d45dcaa1b03eea3ef3abe7184edfd62b1651342631e",
    "7.4": "43759c4a8fff0ff2e6ee6bf9e4e6f2df080543a67b40e286dab02925b7deb44d",
    "7.5": "d0334ec792270b107d2eea2bedf0e71a16ae0e4bf3e2089d43422f185d5580db",
    "7.6": "ea0f5e1499e59ebe3699b908e4069e165ec95a43bbdfdb8917ded9f2be31aac3",
    "8.1": "9869f73adf747226db9c7d17d2eb493b63c9004b68eb8fcc58cde4743e4e4984",
    "8.2": "e22fe78264f836ef0bcc728066f119b6b7ff3645e2e94aa44ca22d71799d62bd",
    "9.1": "745afd95640ca1136346057335c7e4cb9d595f054e2248a1f01f46dc155c1553",
    "9.2": "573dd56298f8f961db876e1dba2a8eb36b0d3c401066dbb2b6e0fb072bf8c496",
    "9.3": "64f93ec0d3698027139f9d898969aebb02801d8ce5df25bfff866d45e918dce3",
    "10.1": "eb5aa942499132ffff588598fd50faf00b01daf14803ed727e7633af6067803a",
    "10.2": "28e1c63ed11c9c2f519cb3531402b25c059950b469590406bcd0ed7f7f21c5ad",
    "10.3": "6c91f849148825a0794207af372fbd73c5336e30caf00215ad76007c2bfc8ca8",
    "10.4": "e6a5d4884772824ef42f07d8ed61a28505f4dae693d926205b1c5130aefff7e7",
    "10.5": "1755c602cb5cedc3206584b889ffdd20f2a7721001d184cd7683c16bbcc77967",
    "10.6": "f664985566369f570321ab760b422bb970ca31bac1a7ee7f584c68fdb55ea64c",
    "10.7": "5bf0972fcbb8806f9fb02f890b561b21692b02baeddcfa37fe8b58a1d73ce808",
}

# LC17 number, focal clause, clauses read together, literal phrase.
CASES = (
    (501, "1.3", ["1.3", "1.2", "10.3"], "\"Dedicator\" means each person who applies"),
    (502, "1.5", ["1.5", "2.6"], "authors or performers"),
    (503, "1.7", ["1.7", "1.3", "7.2"], "a claim of a patent later granted on an application"),
    (504, "1.8", ["1.8", "2.3"], "including object code compiled from it"),
    (505, "2.3", ["2.3", "10.4"], "would infringe, on any theory"),
    (506, "2.3", ["2.3", "1.8"], "however much or little of the Work was used"),
    (507, "2.4", ["2.4", "4.3"], "directly from the Dedicator, whoever supplied Covered Material"),
    (508, "2.5", ["2.5", "2.6"], "any Moral Rights in the Work"),
    (509, "2.5", ["2.5", "6.4"], "by reason of its being such a use or of what the Work contains"),
    (510, "4.1", ["4.1", "1.13", "4.4"], "other than in Your capacity as a Dedicator"),
    (511, "5.2", ["5.2"], "a copy of the Work that has been made available"),
    (512, "9.1", ["9.1", "8.2"], "the reading giving You more prevails"),
    (513, "5.4", ["5.4", "6.4"], "other than a right of privacy, publicity, or personality"),
    (514, "6.3", ["6.3", "4.2"], "Omitting attribution alone"),
    (515, "6.1", ["6.1", "6.5"], "gives no patent licence by implication"),
    (516, "10.2", ["10.2"], "a reasonable recipient would understand as applying it"),
    (517, "10.4", ["10.4", "1.11"], "on whose authority, the submitter's own included"),
    (518, "10.3", ["4.2", "10.3"], "without permission from or notice to the authors"),
    (519, "2.5", ["2.5", "4.1", "7.2"], "any Covered Right for any use of the Work or any Result"),
    (520, "1.11", ["1.11", "5.4"], "puts such submissions under other terms instead"),
    (521, "8.1", ["8.1", "8.2"], "WITHOUT WARRANTY OR CONDITION OF ANY KIND"),
    (522, "10.1", ["10.1", "6.4", "2.5"], "covenants not to assert some claims"),
    (523, "7.2", ["7.2"], "after this Dedication is applied, transferred"),
    (524, "5.4", ["5.4", "5.1"], "other than one restricting, or imposing an obligation"),
    (525, "5.5", ["5.5", "5.6"], "terms or measures the Dedicator applies to that material"),
    (526, "2.1", ["2.1"], "under the Covered Rights to compensation"),
    (527, "7.1", ["7.1", "4.1"], "for any copy of the Work made available"),
    (528, "7.4", ["7.4", "1.13", "2.5"], "every covenant and undertaking"),
    (529, "3.2", ["3.2", "8.1"], "regardless of human direction, review or editing"),
    (530, "10.5", ["10.5", "10.6"], "a new version that the Steward publishes"),
    (531, "10.2", ["10.2", "10.1"], "even without an accompanying copy of this text"),
    (532, "2.2", ["2.2", "1.6", "4.1"], "reproduce, extract, re-utilise"),
    (533, "6.2", ["6.2", "1.3"], "the Work's identity, provenance and makers"),
    (534, "4.1", ["4.1"], "terminates or narrows, under this Dedication"),
    (535, "1.4", ["1.4"], "extends equally to its operator and anyone it acts for"),
    (536, "2.6", ["2.6", "1.13"], "anyone who receives Covered Material from anyone"),
    (601, "2.3", ["2.3", "10.4"], "if never included in it, at its submission"),
    (602, "7.2", ["7.2", "7.5"], "or recover for its infringement against others"),
    (603, "2.6", ["2.5", "2.6", "6.3"], "Section 2.5(c)'s covenant"),
    (604, "6.4", ["6.4", "2.5"], "merely by being the Dedicator"),
    (605, "5.4", ["5.4", "6.3"], "or an obligation not to make such a representation"),
    (606, "2.1", ["2.1"], "whether it arose before or after"),
    (607, "1.7", ["1.7", "2.5"], "otherwise to make as to it the covenant"),
    (608, "2.6", ["2.6", "6.3"], "even after the Dedicator's death"),
    (609, "5.6", ["5.6", "5.5"], "the terms or measures it names"),
    (610, "6.1", ["6.1"], "leaves exhaustion of rights, statutory exceptions and statutory limitations on rights intact"),
    (611, "6.5", ["6.5", "6.3"], "except as Section 6.3 states"),
    (612, "2.4", ["2.4", "4.2"], "even without that person's prior receipt or action"),
    (613, "1.11", ["1.11", "10.4"], "and that this includes its patent licence"),
    (614, "10.2", ["10.2"], "that names no other licence or terms"),
    (615, "1.3", ["1.3", "10.2"], "by that person or with that person's authority"),
    (616, "10.2", ["10.1", "10.2"], "adopts such a notice as the Dedicator's signature"),
    (617, "7.5", ["7.2", "7.5", "2.5"], "a claim that Section 2.5(d) reaches"),
    (618, "10.1", ["10.1", "1.11", "10.4"], "Material submitted for inclusion in this work is dedicated"),
    (619, "8.2", ["7.5", "7.4", "8.2"], "or for a breach of a covenant in Section 3.1, 5.1, or 7.5"),
    (620, "2.3", ["2.3", "1.7", "2.5"], "controls when this Dedication is applied or at any later time"),
    (621, "2.5", ["2.5", "7.4"], "in respect of that thing"),
    (622, "2.4", ["2.4", "2.1"], "Patent Claim they reach, including any extension, restoration or revival"),
    (623, "10.2", ["10.2", "2.4"], "neither on that person's behalf nor under an obligation of confidence"),
    (624, "10.2", ["10.2"], "even where one adds material of one's own beside it"),
    (625, "8.1", ["8.1", "5.3", "7.1"], "does not limit Section 5.3 or the reliance"),
    (626, "8.2", ["8.2", "2.5"], "other than as the law requires"),
    (627, "7.4", ["7.4", "1.4", "10.4"], "Anyone receiving Covered Material"),
    (628, "3.1", ["3.1", "8.2"], "covenants to make none that identifies the Work"),
    (629, "8.2", ["8.2"], "fraud, wilful misconduct, or gross negligence"),
    (630, "9.2", ["9.2"], "where lawful, reformed there only as necessary"),
    (631, "1.4", ["1.4", "4.2"], "whether or not exercising a permission given here"),
    (632, "10.2", ["10.2", "10.4"], "or, for a Contribution, the time it is submitted"),
    (633, "5.2", ["5.2", "6.3"], "except an alteration making a false representation"),
    (634, "10.4", ["10.4", "10.2"], "with it included, as that Section states"),
    (635, "2.4", ["2.4"], "None of these licences lapses because it is not exercised"),
    (636, "9.1", ["4.1", "9.1", "8.2"], "Section 9.1 does not apply to Section 8"),
    (637, "10.2", ["10.2", "4.4"], "puts under other terms instead of this Dedication"),
    (638, "10.4", ["10.4"], "withholding any part of what this Dedication gives"),
    (639, "10.4", ["1.11", "10.4"], "was submitted for inclusion but is not a Contribution"),
    (640, "5.4", ["5.4", "5.1"], "asked of the person submitting a Contribution"),
    (641, "2.5", ["2.5", "2.3"], "as that contract stood when the Dedicator applied"),
    (642, "2.1", ["2.1", "2.2", "2.5"], "surrender would pass it to another co-owner"),
    (643, "6.1", ["6.1", "2.3"], "own supply of the Work or anything else"),
    (644, "8.1", ["8.1", "9.2"], "INCLUDING ANY WARRANTY OF TITLE"),
    (645, "2.6", ["2.6"], "except as to any part of it as contained in the Work"),
    (646, "7.2", ["7.2", "2.6"], "after the Dedicator's death or dissolution"),
    (647, "10.1", ["10.1", "6.2", "5.4"], "the full text governs"),
    (648, "1.12", ["1.12", "2.3", "2.5"], "every act that Section 2.2 or 2.3 names"),
    (649, "9.1", ["9.1", "1.13"], "in that person's capacity as a Dedicator"),
    (650, "8.2", ["8.2", "5.1"], "for a breach of a covenant in Section 3.1, 5.1, or 7.5"),
    (651, "7.6", ["7.6", "8.2", "7.4"], "at the requester's expense"),
    (652, "4.2", ["4.2", "2.7"], "any licence, consent, waiver or covenant"),
    (653, "10.4", ["10.4", "1.11"], "does not affect another person's application"),
    (654, "7.5", ["7.5", "2.5"], "when it is transferred or licensed"),
    (655, "1.7", ["1.7", "2.3", "2.4"], "or controls, when applying this Dedication or at any later time"),
    (656, "2.5", ["2.5", "2.3"], "entitled to enforce and that such an act would infringe"),
    (657, "8.2", ["8.2"], "death or personal injury resulting from negligence"),
    (658, "4.2", ["4.2", "7.2"], "It survives any transfer or the Dedicator's death or dissolution"),
    (659, "1.11", ["1.11", "8.2", "10.4"], "to the person submitting it before it is submitted"),
    (660, "7.2", ["7.2", "1.3", "1.7"], "what they acquire from the Dedicator"),
    (661, "2.5", ["2.5", "2.1"], "without the Dedicator's agreement"),
    (662, "5.4", ["5.4", "6.3"], "rests only on retaining a notice"),
    (663, "2.3", ["2.3", "2.2"], "designed, documented, or reasonably expected"),
    (664, "7.2", ["7.2", "7.5"], "if that person becomes entitled to enforce it"),
    (665, "1.12", ["1.12", "10.2"], "the time the Dedicator applied it to that material"),
    (666, "6.1", ["6.1", "2.3"], "from the Dedicator's own supply"),
    (667, "10.2", ["10.2", "10.4"], "Except as to a statement that Section 10.4 describes"),
    (668, "2.5", ["2.5", "1.12"], "entrusted it before applying this Dedication"),
    (669, "2.5", ["2.5"], "so far as it can"),
    (670, "5.4", ["5.4", "6.2"], "nominative reference that Section 6.2 describes"),
    (671, "2.3", ["2.3", "10.4"], "the starting point for what was made"),
    (672, "9.2", ["9.2"], "any part of one that can stand alone"),
    (673, "1.11", ["1.11", "10.4"], "or in material offered with a notice of this Dedication"),
    (674, "10.7", ["10.7", "10.3", "10.5"], "which the authors of this text give"),
    (675, "8.2", ["2.5", "8.2", "7.4"], "an order to perform a covenant or undertaking"),
    (676, "5.6", ["5.6", "1.2"], "Any copy of part of the Work in that material remains the Work"),
    (677, "10.4", ["10.4", "7.5", "7.2"], "then apply as from its submission"),
    (678, "1.7", ["1.7", "2.3", "2.5"], "without breaching an obligation to, or incurring a payment to"),
    (679, "2.1", ["2.1", "7.2"], "or is bound by it under Section 7.2"),
    (680, "4.2", ["4.2"], "A response that proposes different terms does not end the offer"),
    (681, "1.11", ["1.11", "10.4"], "as not being a Contribution"),
    (682, "7.5", ["7.5", "5.6", "7.2"], "to the extent that Section 5.6 limits it"),
    (683, "2.5", ["2.5"], "the organisation, the material, and the rights"),
    (684, "1.12", ["1.12", "1.6", "2.3"], "the design that a registered design protects is its claim"),
    (685, "4.4", ["4.4", "1.13", "5.1"], "even as to attribution or citation"),
    (686, "10.4", ["10.4", "1.11"], "whether any of them is not identified"),
    (687, "5.6", ["5.6", "5.2"], "in order to exercise, as to what is the Work"),
    (688, "1.12", ["1.12", "10.3"], "and so do \"anyone\""),
    (689, "7.2", ["7.2", "7.5"], "a right, claim, or application that Section 7.5 describes"),
    (690, "5.5", ["5.5", "5.1"], "except a term limiting only the rate"),
    (691, "8.1", ["8.1", "2.7", "8.2"], "TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK"),
    (692, "2.3", ["2.3"], "at that Contribution's first inclusion"),
    (693, "2.3", ["2.3", "2.4", "10.4"], "only as Section 10.4 states"),
    (694, "2.3", ["2.3", "1.12"], "each of the Dedicator's Contributions"),
    (695, "2.3", ["2.3", "1.3"], "subject matter in each of the Dedicator's Contributions"),
    (696, "2.2", ["2.1", "2.2"], "when Section 2.2 first reaches that right"),
    (697, "1.12", ["1.12", "2.6"], "\"include\", \"including\", and \"in particular\" are non-exhaustive"),
    (701, "1.1", ["1.1", "10.7"], "this document's Sections 1 to 10"),
    (702, "1.2", ["1.2", "10.7", "4.3"], "including separable parts but excluding this Dedication's text"),
    (703, "1.6", ["1.6", "7.2"], "remains one after the Dedicator ceases to hold it"),
    (704, "1.9", ["1.9", "2.2", "4.2"], "any automated processing of the Work"),
    (705, "1.10", ["1.10", "3.1"], "any measure (including acts, notices, metadata, protocol elements, signals and contractual terms)"),
    (706, "1.13", ["1.13", "4.1", "5.1"], "means the Work, anything derived from it, or any Result"),
    (707, "2.7", ["2.7", "2.1", "2.2"], "whether or not another is effective"),
    (708, "4.3", ["4.3", "2.4"], "Those terms govern what You give"),
    (709, "5.1", ["5.1", "5.5", "4.2"], "registration requirement or other collateral means"),
    (710, "5.3", ["5.3", "4.2"], "for want of consideration or formality"),
    (711, "7.3", ["7.3", "7.2"], "ends, narrows or is suspended"),
    (712, "9.3", ["9.3", "10.5"], "specifies neither governing law nor forum"),
    (713, "10.6", ["10.6", "10.3", "10.5"], "the role's last assignee from the role's holder"),
)


def normal(text):
    return " ".join(text.split())


def parse(text):
    """Read numbered plain text or a trial in a single text fence."""
    if re.search(r"(?m)^```text[ \t]*$", text):
        blocks = re.findall(r"(?ms)^```text[ \t]*\n(.*?)^```[ \t]*$", text)
        if len(blocks) != 1:
            raise ValueError("expected one complete text block")
        text = blocks[0]
    result = {}
    current = None
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(\d+\.\d+)\s+", line)
        if match:
            current = match[1]
            if current in result:
                raise ValueError(f"duplicate clause {current}")
            result[current] = []
        elif re.match(r"^(?:\d+\. |END OF TERMS)", line):
            current = None
        if current is not None:
            result[current].append(line)
    if not result:
        raise ValueError("no numbered clauses")
    return {key: normal(" ".join(lines)) for key, lines in result.items()}


def validate_manifest():
    ids = [i for i, _, _, _ in CASES]
    expected = [*range(501, 537), *range(601, 698), *range(701, 714)]
    if ids != expected or len(BASE) != 55:
        raise ValueError("case or clause inventory mismatch")
    if {clause for _, clause, _, _ in CASES} != set(BASE):
        raise ValueError("incomplete focal clause coverage")
    for i, clause, refs, quote in CASES:
        if clause not in refs or set(refs) - BASE.keys() or not quote:
            raise ValueError(f"bad reference LC17-{i}")


def compare(clauses):
    changed = {
        key for key, value in BASE.items()
        if hashlib.sha256(clauses.get(key, "").encode("utf-8")).hexdigest() != value
    }
    extra = set(clauses) - BASE.keys()
    review = {}
    for number, clause, refs, quote in CASES:
        count = clauses.get(clause, "").count(quote)
        edits = [key for key in refs if key in changed]
        if count != 1 or edits:
            review[number] = (clause, count, edits)
    return changed, extra, review


def run_tests(clauses):
    def require(condition, name):
        if not condition:
            raise ValueError(f"self-test failed: {name}")

    require(not any(compare(clauses)), "clean baseline")
    require(parse("  1.1   aa\n       bb") == {"1.1": "1.1 aa bb"}, "whitespace")
    number, key, refs, phrase = next(row for row in CASES if len(row[2]) > 1)
    altered = dict(clauses)
    altered[key] += " " + phrase
    require(compare(altered)[2][number][1] == 2, "duplicate phrase")
    del altered[key]
    require(compare(altered)[2][number][1] == 0, "missing clause")
    other = next(k for k in refs if k != key)
    altered = dict(clauses)
    altered[other] += " revised"
    require(compare(altered)[2][number][1:] == (1, [other]), "related clause")
    require("99.1" in compare({**clauses, "99.1": "new"})[1], "added clause")
    for source in ("no sections", "  1.1 one\n  1.1 two"):
        try:
            parse(source)
        except ValueError:
            continue
        raise ValueError("ambiguous or empty input accepted")
    print("Self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    trial = Path(__file__).resolve().parents[1] / "TRIAL-1.7-FULL-TEXT.md"
    validate_manifest()
    if args.self_test:
        run_tests(parse(trial.read_text(encoding="utf-8-sig")))
    source = args.candidate or trial
    actual = parse(source.read_text(encoding="utf-8-sig"))
    changed, extra, review = compare(actual)
    for key in sorted(extra):
        print(f"New clause {key} needs mapping")
    for number, (section, hits, edits) in review.items():
        print(f"LC17-{number} section={section} hits={hits} review={','.join(edits)}")
    bad = sum(hits != 1 for _, hits, _ in review.values())
    print(f"Cases={len(CASES)} clauses={len(actual)} changed_or_missing={len(changed)} "
          f"new={len(extra)} nonunique_or_absent={bad} review={len(review)}")
    return int(bool(changed or extra or review))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
