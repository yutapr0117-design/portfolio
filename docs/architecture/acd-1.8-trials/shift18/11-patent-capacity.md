# 11　自社単独保有の請求項でも共同研究契約が許諾を妨げる場合を明記する

[Rejection grounds](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses) · 1.8 試案用の内部資料。採決前、法的レビューなし。

1.4 の owns or controls を移すと、名義上の単独所有と無償で許諾できる権限を同一視してしまう。共同研究先への支払義務を一つだけ加えた場合を比べる。

### 現行の1.8草案から言えること

Even a solely owned claim must pass the control test for §2.3. Section 2.5(b) can still restrain assertion by the Dedicator. The research partner has made no such promise merely by contracting.

### §2.3 の変更候補

```diff
-a Patent Claim that the Dedicator controls
+a Patent Claim, even one solely owned, that the Dedicator controls
```

置換元は条内で空白をまとめて1件。本文 5253 語（+4、単独適用）。

### 採否を左右する反例と負担

無条件で許諾できる他の請求項まで除外しない。不行使の保護が残るのに所有者の全請求が自由になるかのような説明を退ける。

### 照合先

[ACD-1.4.txt L427-433](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) · [ACD-1.0.submission.md L237](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L237)  
1.8 試案　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-11
