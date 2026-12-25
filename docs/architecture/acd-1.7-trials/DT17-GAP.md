# DT17-122　既存の四ライセンスで足りる条件を先に試す

作成: OpenAI Codex ｜ 議題137・内部比較用の未採用資料。法律意見でも提出文面でもない。

## 先に既存の許諾を試す

仮例。メーカーが組込み機器向けライブラリを提供し、別会社が改変した実行形式を再配布する。必要と仮定するのは次の三点。利用実績を示す例ではない。

1. 再配布にライセンス名や通知の添付を求めない。
2. 提供者が許諾できる特許のうち対象となる組合せについて、製造委託まで明文で追える。
3. 提供者が後から利用規約で作品の商用利用を禁じないと約束する。サービス利用料の禁止までは求めない。

| 比較先 | この例で先に試すこと | 残る差と、前提を弱めるなら採れる道 |
| --- | --- | --- |
| [0BSD](https://opensource.org/license/0bsd) | 有償も含む利用、複製、変更、配布に絞る | 2と3の明文が不要なら、短い許可で足りる可能性がある。黙示の特許許諾については結論を置かない。 |
| [MIT-0](https://opensource.org/license/mit-0) | 販売と再許諾を明示し、表示の承継を求めない | 販売・再許諾だけを差として挙げない。2と3を別契約で確保できるなら、下流までその効力が届くか調べる。 |
| [UPL 1.0](https://opensource.org/license/UPL-1.0) | 対象の機器を Larger Work として列挙できるか、製造委託と特許の記述を確認する | 著作権表示と許諾文又は参照を残せるなら1の障害は弱まる。組合せを事前に列挙できるなら、特許の明記だけを差としない。 |
| [Apache 2.0](https://opensource.org/license/apache-2.0) | §3の必要侵害と寄稿先との組合せ、訴訟の扱いを一件ずつ調べる | §4の文書・変更表示等を実装できる場合は1を再評価する。特許訴訟の扱いを変えたいだけなら独立した要望として記録する。 |

## 試案にも同じ反例を当てる

- 1 は [§4.2](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L268-L280) の通常の受領者について読む。寄稿の除外を表示する [§10.4](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L565-L577) の主体まで「誰も何も表示しない」とは言えない。
- 2 は [§2.3](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L149-L174) の支配、行為、因果関係を満たす場合に限定する。寄稿だけの適用者には結合先の限定がある。後発の機器を当然に含めて比較しない。
- 3 は [§5.1](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L294-L298) に [§§5.4–5.6](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L318-L360) を重ねる。別サービスの代金と、渡したコピーへの用途制限を分ける。

## 反証できる判断

当事者から三要件を同時に必要とする実例と、既存案を試して残った障害の記録を得る。別約束を含む既存案でも同じ範囲の人が同じ効果を得る場合、又は試案自身が必要な組合せに届かない場合、この例による必要性の主張を取り下げる。四件の比較だけでは[新規ライセンスの空白](https://opensource.org/licenses/review-process)の立証は終わらない。
