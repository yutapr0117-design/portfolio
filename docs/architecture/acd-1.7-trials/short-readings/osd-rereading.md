# ACD 1.7 SC17-130｜OSD全10項の再読と配布実物で確かめる点を分離する

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

短縮案の語数と引用だけを検査した後、ソフトウェアの自由について何を別途確かめる必要があるか。

[OSD](https://opensource.org/osd)の各項に二つの確認箇所を結び、条文の問題と配布時の事実の問題を切り分ける。

| OSD | SC17番号・試案の条 | 問い | 追加の確認 |
| --- | --- | --- | --- |
| 1 | [061・§5.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L331-L333) ／ [001・§4.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L285-L286) | 媒体代は実行許可のロイヤルティに化けないか。 | 複製の代金と権利行使の対価を請求書で分ける。 |
| 2 | [024・§2.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L136-L137) ／ [086・§8.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L454-L455) | ソースとバイナリの双方を配れるか。 | 許諾文に加え、実配布物から改変に適したソースの入手経路を別に確認する。 |
| 3 | [025・§2.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L142-L143) ／ [001・§4.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L285-L286) | 改変物を原作と同じ条件で頒布できるか。 | 任意の条件を選べることに同一条件が含まれるかを原文から示す。 |
| 4 | [005・§6.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L373-L374) ／ [070・§6.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L378-L380) | 改変後のソースとそこからのビルドを配れるか。 | 由来の表示や虚偽の公認への留保が、改変版の配布禁止に転じないかを読む。 |
| 5 | [009・§1.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L41-L42) ／ [046・§4.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L263-L264) | 役割の違いが人物や集団による制限にならないか。 | 同じ人の投稿者としての行為と利用者としての行為を入れ替える。 |
| 6 | [053・§5.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L294-L296) ／ [047・§4.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L264-L266) | 使用分野の制限を別規約で戻せないか。 | 有償・無償で目的だけを替え、誰が条件を課したのかとサービスの例外を記す。 |
| 7 | [002・§2.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L179-L180) ／ [048・§4.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L270-L272) | 受領者ごとの追加契約を要求していないか。 | 本人への直接許諾と、適用法が承諾を求める場面を分け、追加契約の要否を読む。 |
| 8 | [006・§1.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L29-L30) ／ [065・§5.6](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L350-L352) | 構成要素を単独で抜き出しても権利は残るか。 | 複製部分と周囲の別素材を同じ対象にしない。 |
| 9 | [051・§4.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L284-L285) ／ [122・§10.7](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L601-L602) | 同梱した無関係のプログラムに条件が移らないか。 | 上流の許諾、配布者独自の条件、規約文の改名規則をそれぞれ分離する。 |
| 10 | [015・§1.9](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L81-L82) ／ [017・§1.11](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L95-L96) | 一つのUIや通信方式でしか手続できないか。 | 投稿通知を紙、Web、代理入力で比べる。投稿自体を利用の前提にしない。 |

## 先に記録する四点

[新規審査の手続](https://opensource.org/licenses/review-process)が個別の明言を求める3、5、6、9について、同じ変更版を同条件で売る例を使う。販売者の属性、利用分野、別ソフトの同梱を一つずつ変え、判断が変わったときだけその根拠を抜き出す。全項の確認をこの四点で代替しない。

## 検証範囲

SC17の番号は短縮案と反例を探す手掛かり。各行の二つのリンクは採決前の試案の置換範囲を指す。20か所を照合した。適合認定や申請用の肯定文には使わない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
