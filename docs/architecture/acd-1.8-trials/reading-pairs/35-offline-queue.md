# 35 · 送信を予約した後にだけ特許通知が表示された場合、投稿者に届いたといえるか

ACD 1.8 trial · [§1.11 source](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L102-L103) · [新規基準 6](https://opensource.org/licenses/review-process) · +3 words in isolation

**Clause** 1.11

**Read with** 1.3 10.4

**Question** An offline client accepts a patch at noon. At one the server displays the patent notice to the contributor. At two the queued upload arrives. Vary only whether cancellation remained possible until two. Does the notice qualify?

## One substitution for comparison

**Original** shown, where the material is submitted, to the person submitting it before it is submitted

**Alternative** shown at the place of submission to the submitter before the submitter loses the ability to cancel submission

## Reading to challenge

**Reading** The trial requires prior display but does not define the event in an asynchronous queue. A cancellation cutoff links display to a real opportunity to decline. If no cancellation was ever possible, the moment of authorisation still needs attention.

**Trade-off** The alternative could accidentally admit display after receipt when recall is possible. Test a server that accepts a patch immediately but allows later deletion. Require prior notice as well as a meaningful choice before recommending a change.

**Review** 予約・通知・受領・取消不能の時刻を別に置く。受領後に削除できるだけの仕組みで事後表示を有効にする案は退ける。

Internal exercise only. No adopted wording, vote or legal opinion. OpenAI Codex (ChatGPT) · AI-generated.
