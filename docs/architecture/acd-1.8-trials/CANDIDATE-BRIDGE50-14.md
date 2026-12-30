# §10.2　公開先の全員が守秘義務を負う場合を公衆提供から除く

[1.8 試案 §10.2 L528–528](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L528-L528) ／ [新規基準 3・5](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

不特定の参加者を募る試用サイトで、誰でも申し込めることを public と捉えると、全員が当該資料について守秘を約束しても適用が起こり得る。

## 原文と置換候補

> to the public or to someone who receives it neither on

↓

> to the public without a general duty of confidence as to that material or to someone who receives it neither on

## 境界を分ける事例

- 全閲覧者が試作コードの秘密保持を負う場合、公募だけでコードを公開済みとしない。寄与の特則は別途 §10.4 で見る。
- 参加者のメールアドレスだけが秘密なら、コード自体への一般的な義務がないため公衆提供の経路を閉じない。

## 採用の代償と原文を残す理由

利用者が自由利用を期待した公募でも成立時が遅くなり得る。general の範囲と守秘義務の実効性が争われるなら、公開という原語に任せる選択がある。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5259 語（+10）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -525,7 +525,8 @@

   10.2 A person applies this Dedication to material only when that person, or
        another with that person's authority, makes the material available, with
-       such a notice, to the public or to someone who receives it neither on
+       such a notice, to the public without a general duty of confidence as to
+       that material or to someone who receives it neither on
        that person's behalf nor under an obligation of confidence, or when it is
        submitted as a Contribution under Section 10.4. Such a notice, placed by
        a Dedicator, is sufficient notice of this Dedication, whose terms apply
```

OpenAI Codex (ChatGPT) · AI-generated
