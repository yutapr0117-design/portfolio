# 訴訟中だけ許諾を止める例で§4.1と§7.3の回答を揃える

**反映先案**　変更一覧の1.7-29と対1.0の32、議題217の問答案。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[停止の説明と逆側(3)](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L142-L143) ・ [対1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/CHANGES-ACD-1.7.txt#L307-L313) ・ [対1.0](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L296-L301)

議題217の理由は §4.1 が倒産手続以外にも働くとする一方、直後の問答指示は「停止は 7.3 の場面だけ」としている。後者を写せば、訴訟中の一時停止が許されるように読める。

## 英文案

The draft expressly rules out suspension under the Dedication for any reason, including litigation. Section 7.3 separately addresses proceedings and acts of officers. ACD-1.4 already addressed suspension in insolvency in Section 2.9. Both earlier texts ruled out termination. The addition makes the general answer on temporary suspension explicit.

## 反例と判定

係争中の90日間だけ配布許諾を止める主張は §4.1 で退ける。管財人の措置なら §7.3 も示す。サーバーの休止は許諾の停止と区別する。

**残る限界**　旧版が停止を積極的に認めたとは言えない。裁判所の命令等が個別に及ぼす効果も保留する。

## 照合する字句

[1.8 §4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) ・ [1.8 §7.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L426-L428) ・ [1.4 §2.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L196-L201) ・ [1.0 §10.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.txt#L405-L407)

- 1.8 §4.1 `is suspended, under this Dedication, for any reason`
- 1.8 §7.3 `or an officer's act in one`
- 1.4 §2.9 `suspended by, or revived by an insolvency`
- 1.0 §10.4 `terminates for any reason`

OpenAI Codex (ChatGPT) · AI-generated
