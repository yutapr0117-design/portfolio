# ACD 1.8 試案　§7.1 配布元からの適用通知の削除を過去の献呈の撤回にしない

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L405-L408) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L143-L147) · [OSD 7](https://opensource.org/osd)

## 争点

最新版から適用通知が消え、同じ版の古い複製だけが残ると、許諾の根拠を示せなくなることと許諾の消滅が混同されます。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -404,7 +404,7 @@

   7.1  The Dedicator irrevocably makes this Dedication and intends others to
-       rely on it. Under its terms, no further term or restriction, silence,
-       delay or non-enforcement by the Dedicator narrows what this Dedication
-       gives.
+       rely on it. Under its terms, no later term, restriction, removal of a
+       notice, silence, delay or non-enforcement by the Dedicator narrows
+       what this Dedication gives.

   7.2  This Dedication binds, to the fullest extent the law permits:
```

## 採否を分ける例

先に有効に献呈済みの版を通知削除後にミラーから入手しても旧版への効果は維持する。削除後に初めて追加された別のコードは §10.2 から判定する。

## 残る負担・限界

配布元に旧証拠を保管する義務は生じない。古い版と取得物の同一性を外部の記録で確認する負担は残る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
