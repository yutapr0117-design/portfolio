# 1.8 §10.4・1.11　秘密の寄与が編集され、一部だけ公表された場合の始期を分ける

採決前の比較案。[草案 L575–580](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L575-L580)　／　[新規基準 3・6／OSD 7](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

守秘付きで二つの修正を一緒に送った後、片方だけが取り込まれた。with it included を全部と読めば公表済み部分の許諾が遅れ、一部と読めば未公開部分も発効し得る。

守秘分の提出時点を、公にされた部分ごとに判定する。提出時の権利への遡及という後続の規律を残す。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -573,10 +573,11 @@
        application of this Dedication. The submitter adopts the submission and
        the notice of the place to which it is submitted as the submitter's
-       signature, to the fullest extent the law permits. A Contribution
-       submitted under an obligation of confidence is, for Section 10.2,
-       submitted when the material it was submitted for inclusion in is first
-       made available by anyone, with it included, as that Section states; the
-       Dedication so applied reaches every right the person held when it was
-       submitted, and Sections 7.2 and 7.5 then apply as from its submission. A
+       signature, to the fullest extent the law permits. For Section 10.2, each
+       part of a Contribution submitted under an obligation of confidence
+       counts as submitted when the material it was submitted for inclusion in
+       is first made available by anyone, with that part included, as that
+       Section states; the Dedication so applied reaches every right the person
+       held when it was submitted, and Sections 7.2 and 7.5 then apply as from
+       its submission. A
        Dedicator who includes with the Work, or causes to be included with it,
        material as to which a person stated otherwise, or that Section 1.11
```

## 読みを分ける二例

1. 修正Aだけが対象作品の初回公開に入ったなら、Aについて §10.2 の時点を判断できる。後日公開したBとは分ける。
2. Bが内部検討だけで終われば、Aの公開だけを根拠にBまで公開済み扱いしない。§10.4 の明示留保の単位は変えない。

## 採用の費用

分割により §2.3(a) の組合せ時点との関係が複雑になる。分けられない寄与や改作しか残らない場合にも発効を断定しない。

単独適用で本文 5,249 → 5,254 語（+5）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
