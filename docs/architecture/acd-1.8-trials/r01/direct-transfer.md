# ACD 1.8 試案　§2.4 一人の利用者によるライセンス譲渡が他の直接許諾に影響しないことを示す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L184) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L257-L263) · [OSD 7](https://opensource.org/osd)

## 争点

同じバイナリが複数社に届いた後、一社が許諾を譲渡した場合、譲受人が他社の利用を制限できるとの誤解が生じます。§7.5 が扱う原権利の移転とは別の問題です。

## 英文案（本文 +10 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -182,5 +182,7 @@

   2.4  Terms of the licences. The licences in Sections 2.2 and 2.3 are
-       worldwide, royalty-free, non-exclusive, sublicensable, and transferable.
+       worldwide, royalty-free, non-exclusive, sublicensable, and
+       transferable. A transfer by You leaves other persons' direct licences
+       intact.
        They are irrevocable for the full term of each Covered Right and Patent
        Claim they reach, including any extension, restoration or revival of that
```

## 採否を分ける例

甲と乙が直接許諾を持ち、甲が丙へ許諾を譲渡した後も乙の配布を妨げない。甲自身に残る権利や丙との契約上の約束はこの一文で決めない。

## 残る負担・限界

直接許諾のある他者に限る。再許諾だけで許された追加部分の帰趨は契約に残り、譲受人が期待する独占性を保証しない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
