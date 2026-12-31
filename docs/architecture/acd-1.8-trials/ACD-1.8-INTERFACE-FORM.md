# ACD 1.8 試案 §10.1 ｜ 通知を提示する手段に特定インターフェースを要求しない

採決前の修文案。法律家の確認は受けていない。語数差 +4 語。

[試案 L507-510](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L510) ・ [試案 L526-532](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L532) ・ [1.4 L635-653](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L635-L653) ・ [OSD 10](https://opensource.org/osd) ・ [基準6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 19. 通知を提示する手段に特定インターフェースを要求しない —— 10.1

- 前 *"place with the material a notice that"* → 後 *"place with the material, without any required interface, a notice that"*

### 読みが分かれる理由

通知の例にはウェブで使いやすい所在欄がある。適用を GUI のある場所に限定するという反論に、通知の入口そのもので答える。

### 境界事例

端末だけで受け渡すソースに版を明示した通知を添付できる。遠隔の未表示ページにだけ置く場合の with the material は満たしたと推定しない。

### 採否を左右する負担

通知の同伴性が緩む読みを避ける。§1.11 の寄与者に対する事前表示の要件は動かさない。

作成　OpenAI Codex（ChatGPT） · AI-generated
