# §2.2　生成プログラムの編集元と生成結果を別々に配布できる根拠を示す

ACD 1.8 試案 · [OSD 2 · ソースコード](https://opensource.org/osd) · [草案 §2.2 L143–143](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L143-L143)

## 確かめたい読み

生成済みソースだけを見せる配布例では、開発者が直接直すテンプレートに許しがあるかと、取得経路があるかが混ざる。

## 英文の差し替え候補

```diff
-in any form (including source and object code),
+in any form (including source templates, source code and object code),
```

## 変更後の読みを確かめる

1. 献呈者のテンプレートと生成コードが共に Work なら、編集用テンプレートだけを配る行為も含む。
2. 第三者の非公開ジェネレータまで入手できるとはいえない。テンプレートが配られない場合は、推奨編集形態の入手先を別に検証する。

## 受け手への影響と採否

例示案。列挙がビルド用の他ファイルを外すように読まれないかを §1.12 で確認する。実際のソース提供を保証する文ではない。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,252 語（+3）。

---

ACD-EDITPAIR18-06 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
