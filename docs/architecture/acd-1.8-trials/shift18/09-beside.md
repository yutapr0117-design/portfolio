# 09　動作確認用の別プログラムが同梱だけで寄与に変わる読みを閉じる

[OSD 9](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

独立した計測器をパッチと一緒に送る。組込みを意図したパッチの効力が、受け手だけが使う比較プログラムに波及すると別ソフトの条件を変えてしまう。

### 現行の1.8草案から言えること

Intent to include particular material is part of §1.11. Shipping an independent benchmark beside a patch is weak evidence of that intent. A separate dedication under §10.2 remains possible.

### §1.11 の変更候補

```diff
-A Section 5.4(d) term alone does not do so.
+A Section 5.4(d) term alone does not do so. Mere accompanying distribution is not submission for inclusion.
```

置換元は条内で空白をまとめて1件。本文 5257 語（+8、単独適用）。

### 採否を左右する反例と負担

計測器そのものをテスト一式に採り込む依頼は残す。「同梱」の有無だけで意図的な提出まで除外しない。

### 照合先

[ACD-1.0.submission-osd.md L128-142](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L128-L142) · [ACD-1.0.submission.md L207](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L207)  
1.8 試案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-09
