# ACD 1.8 試案　§4.4 監査への協力依頼を商用利用の許可条件と取り違えない例を加える

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L480-L485) · [OSD 5・6](https://opensource.org/osd)

## 争点

組織向けの利用実態調査で監査を強く求めた場合、利用報告が許諾の対価だと受け手が誤認する危険があります。調査の依頼が非拘束であることを例示します。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -297,6 +297,6 @@
   4.4  Under this Dedication, the Dedicator's requests, preferences and
        expectations about Covered Material, however phrased, including for
-       attribution or citation, constitute no condition, create no obligation
-       and limit no permission.
+       attribution, citation, usage reports or audits, constitute no
+       condition, create no obligation and limit no permission.

 5. FURTHER COVENANTS
```

## 採否を分ける例

有償配布者が利用先一覧の提出と監査を断っても、その依頼からは義務を生じさせない。法令上の独立した調査権限は扱わない。

## 残る負担・限界

応じた利用者だけを採用者として数える調査には偏りが残る。別契約による強制は依頼の例に含めず §5.1 以下で判断する。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
