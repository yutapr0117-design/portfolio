# §10.1　例示通知で再配布者が寄与の受入れを宣言してしまう場合を防ぐ

ACD 1.8 試案 · [新規ライセンス基準 5 · 適用形態ごとの適合](https://opensource.org/licenses/review-process) · [草案 §10.1 L520–521](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L520-L521)

## 確かめたい読み

例文が「取り込み用に送った素材」を一律に扱う。これを複製先の窓口にも掲示すると、元の献呈者と別の管理者が例外を捨てたように読める。

## 英文の差し替え候補

```diff
-Material submitted for inclusion in this work is dedicated under the same Dedication, including its patent licence.
+Contributions as defined in Section 1.11 are dedicated under this Dedication, including its patent licence, subject to Section 10.4.
```

## 変更後の読みを確かめる

1. フォークの受付画面に例文を置き、送信者が議論専用と明示する。§1.11 の除外が例文からもたどれること。
2. 同じ画面で取込み用に無留保で送る。§1.11 の他の要件もそろえば、特許を含む告知は残ること。

## 受け手への影響と採否

告知案。定義への参照で読み手の負担が増す。告知の明示性が §1.11 を満たさないとの反例が残れば例文への採用を見送る。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,251 語（+2）。

---

ACD-EDITPAIR18-01 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
