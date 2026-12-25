# ACD 1.7 SC17-126｜互いの根拠を変更する7組を両方向から読み直す

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

一方の短縮が他方の引用を変え、逆も成立すると、読み直しの順番だけでは根拠の不一致を解消できない。

各組について試案、前者だけ、後者だけ、両方の四通りで同じ事例を判定し、現行の根拠に代わる句を両側で記録する。

## SC17-006 × SC17-122　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L29-L30) と [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L601-L602)

原作の中に規約の全文が埋め込まれた単一ファイルを配る。

- 前者が変える後者の根拠　`excluding this Dedication's text`
- 後者が変える前者の根拠　`They are not terms of the Work`
- 両方を変えた場合の確認　分離できない規約文までWorkに戻らず、規約文の改名制限もプログラムへ移らないか。

## SC17-017 × SC17-111　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L95-L96) と [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L558-L560)

ある投稿者が複数の窓口を経由する。受付先で初めて通知が出るのは送信後だった。

- 前者が変える後者の根拠　`before it is submitted`
- 後者が変える前者の根拠　`the notice of the place of submission`
- 両方を変えた場合の確認　署名に含む通知と、Contributionに必要な事前表示を分けたまま読めるか。

## SC17-036 × SC17-080　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L207-L209) と [§7.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L424-L425)

代理店を経て製品を借りた人が、所有権を得ずに元の約束を援用する。

- 前者が変える後者の根拠　`against anyone who obtains, directly or indirectly`
- 後者が変える前者の根拠　`obtaining, directly or indirectly`
- 両方を変えた場合の確認　取得者への不行使と受益者の二つの経路で借主を同じように扱えるか。

## SC17-058 × SC17-085　[§5.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L314-L315) と [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L452-L454)

方式の不備を献呈者が主張したが、第三者は形式の有無を保証していない。

- 前者が変える後者の根拠　`revocable or ineffective`
- 後者が変える前者の根拠　`neither of those Sections warrants that any Section is effective`
- 両方を変えた場合の確認　主張しない約束を残しつつ、有効性が保証されたとの推論を避けられるか。

## SC17-078 × SC17-079　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L417-L418) と [§7.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L420-L422)

特定の財産だけに管財人が就き、何も通知しないまま手続が続く。

- 前者が変える後者の根拠　`any trustee, receiver, or similar officer`
- 後者が変える前者の根拠　`an insolvency, dissolution or similar proceeding`
- 両方を変えた場合の確認　管財人の資格を示す文と、手続の開始だけによる停止を排除する文が相互に前提を要求していないか。

## SC17-082 × SC17-090　[§7.6](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L438-L440) と [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L472-L473)

登録簿の求める署名を請求し、金銭賠償ではなく履行を求める。

- 前者が変える後者の根拠　`The Dedicator covenants to sign`
- 後者が変える前者の根拠　`an order to perform a covenant or undertaking`
- 両方を変えた場合の確認　請求時の費用負担がどこに掛かるか、まだ出ていない履行命令への制限がないか。

## SC17-120 × SC17-121　[§10.5](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L593-L595) と [§10.6](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L598-L599)

前任者が正式版を公表した後に地位を移し、後任者が同じ番号を使う。

- 前者が変える後者の根拠　`the Steward or a former Steward`
- 後者が変える前者の根拠　`the role's last assignee`
- 両方を変えた場合の確認　現職の決定を履歴から追え、番号の照合が歴代の正式版に及ぶか。

## 検証範囲

SC17-001〜124の短縮案で、置換後に併読先の引用件数が1以外になる有向関係52件を抽出した。逆方向の関係もある14件を重複なく7組にした。別案は含めていない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
