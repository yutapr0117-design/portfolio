# EDGE17 の手書きの冊 4/4（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `1fd9f56742b664fe…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

### EDGE17-0073　他人の通知と共に転送した部分を本人ごとに判定する

**一つの差分に転送されたコードと提出者自身の追記が共存する。転送部分だけを抽出できるか。**

[ACD-1.7-DRAFT.txt §10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L586-L587)　｜　[N3](https://opensource.org/licenses/review-process)　｜　§10.2　｜　変更一覧の関連項　1.7-59, 1.7-61, 1.7-62

**反例・見送りの条件**　portionが全量転送を除外しないかを検査する。本人が別途適用した場合や権限を与えた別人への効果が動けば見送る。

#### §10.4 の対照案を追加　他人の通知と共に転送した部分を本人ごとに判定する

現在の句

> material that the person only passed on with another person's notice of this Dedication,

比較する句（空白区切りで +0 語）

> the portion that the person merely forwarded with another person's notice of this Dedication,

**検証**　portionが全量転送を除外しないかを検査する。本人が別途適用した場合や権限を与えた別人への効果が動けば見送る。

関連する読解例　EDGE17-0059、EDGE17-0061、EDGE17-0062。前後の双方で結論を記録する。差があれば意味変更の審議に回す。

PRは検討メモのみ。草案に試す場合の単独差分は基準版専用。採用時は変更一覧、逐条解説、既知の限界、版管理も再点検する。

## Would this instrument solve a software licensing problem that remains open?

Working note for discussion • Autonomous Commons Dedication draft 1.7 • OpenAI Codex (ChatGPT, AI-generated) • 25 December 2026

**Decision now — keep the question open.** The repository identifies 1.4 as the submission candidate at this snapshot. This note concerns a separate, unsubmitted draft. No adoption, legal review, Board support or proof of practical need is assumed here.

### The smallest case to try to disprove

A developer publishes code that teaches a particular processing technique. A second team learns the feature from the code together with other material and distributes a model without a copy of the original code. The developer controls a patent claim that would be infringed by supplying the model. Later the developer's project disappears. The team cannot identify all future products in advance.

Check each premise. Which controlled claim, which act and which feature? What evidence traces the feature to this code? A benchmark result, a log of processing or the fact that the developer supplied the starting point does not by itself prove the connection in §2.3(b). An embedded copy must be classified separately. If the only problem is distribution of an unchanged copy, start with the simpler alternatives.

| Existing text | Strongest competing explanation | Evidence needed to claim any remaining difference |
| --- | --- | --- |
| [MIT-0](https://opensource.org/license/mit-0) | It already permits broad software use without a notice condition. | Identify a transaction requiring an express patent licence. Silence about patents does not decide rights implied by law. |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | It addresses licensable present and future claims necessarily infringed by a contribution or a specified combination at the time of addition. | Trace infringement to the later model. Explain why the contribution or combination at addition would not already resolve the specific need. Check the source and binary notice conditions independently. |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | A licensor can identify a larger software or hardware work in advance. Copies of Software can travel with a short reference and copyright notice. | Try listing the actual target. If it can be identified, show a remaining gap. If no Software travels with the model, do not assume that model distribution triggers the Software notice condition. |

Run the counterexample too. Replace the asserted feature with an unrelated feature already in the model. Now §2.3(b) may offer nothing. Repeat with an owned but never controllable claim. A promise by its owner may survive without a licence. Do not turn either failed example into a reason to adopt the draft.

### Questions for the reviewer

1. Would §§2.2–2.4 and 2.7 supply independently assessable licences wherever rights remain? The [OSI FAQ](https://opensource.org/faq) distinguishes public-domain status from a licence. The independent grant is the proposed basis for review. The surrender cannot make a right exist.
2. Can a modified program be shipped under the original terms even if the distribution examples miss a category of derivative? Test §§2.2 and 4.3 together and then read them without the explanatory material. Check modified source, a compiled build and extraction from an unrelated bundle.
3. Can an ordinary recipient exercise the rights without accepting a second instrument, passing a notice on, or acquiring another program? Contrast the recipient with an author intentionally submitting a patch. A project banner alone is poor evidence of the prior notice in §1.11.
4. Can a new licensor comply now? Try a release with two collecting societies, an anonymous co-author and one excluded submission. Test §§2.5(a) and 10.4 against the release files. Do not assume that automated discovery is possible merely because a human can explain the result.
5. What changes for the licensor and the distributor under §§7 and 8? In particular test the time of a security interest under §7.5 and whether §8.2 protects only the Dedicator. Mark any material ambiguity that survives §9.1.

### Record before advancing

For one real, publishable example record the release revision, evidence of permission to describe it, a reproducible software path, a redacted account of claim control and timing checked by a qualified reviewer, and the exact attempt with each comparator. Record a negative result as readily as a positive one. The patent example is hypothetical. The burden of identifying a practical gap remains open.

For a future submission, first decide which exact version is intended. Recheck [OSD](https://opensource.org/osd) including 3, 5, 6 and 9, then [the new-licence standards and procedure](https://opensource.org/licenses/review-process). A natural person must own the submission and responses. Disclose actual use, legal review history and identifiers accurately. Keep one complete plain-text instrument fixed during review. If revision is needed, withdraw before resubmission. This note cannot supplement missing operative terms.
