# ACD 1.8 試案　§7.4 譲渡後に過去の利用を争われた取得者の受益者資格を残す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L324-L329) · [OSD 7](https://opensource.org/osd)

## 争点

現在分詞 receiving と obtaining だけでは、製品を転売し手元に残らない時点で過去の実施について約束を援用できるか判然としません。

## 英文案（本文 +8 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -433,8 +433,9 @@
        an act of an officer in one.

-  7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
-       anything made by an act described in Section 2.3 may rely on every
-       covenant and undertaking in this Dedication as an intended beneficiary,
-       to the fullest extent the law permits.
+  7.4  Anyone who receives or has received Covered Material or who obtains or
+       has obtained, directly or indirectly, anything made by an act
+       described in Section 2.3 may rely on every covenant and undertaking in
+       this Dedication as an intended beneficiary, to the fullest extent the
+       law permits.

   7.5  The Dedicator covenants to transfer, exclusively license, or grant a
```

## 採否を分ける例

装置を受け取り、小売店へ転売した後で保管期間中の使用を問われた卸を含める。一度も取得していない見込み客にはこの追加だけで資格を与えない。

## 残る負担・限界

過去の取得者への約束が長く残り得る。具体的な請求の時効や法的な救済範囲は変えない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
