# DT17-123　試読の0を不許可と誤読しないための反証例を置く

作成: OpenAI Codex ｜ 議題137・内部比較用の未採用資料。法律意見でも提出文面でもない。

## 0 と 1 が指すもの

各表の 1 は見出しの問いに対する試読上の肯定。0 はその問いへの否定。式を変えて答えが変わったときに確認すべき語を探すための資料である。1 を審査の合格、0 を権利の消滅として集計しない。

| 入力例 | 確認できること | 続けて確かめること |
| --- | --- | --- |
| DT17-011 の 101 | §2.3の行為・原因を満たし、定義上の Patent Claim に該当せずとも行使権限がある場合、試読では§2.5(b)の別経路が残る | [権利を行使しない約束](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L203-L214)から[特許を許諾する権限](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L149-L155)を推定できない。 |
| DT17-035 の 10 | サービスから渡したコピーに対する頻度以外の制限は、サービス例外のこの経路から外れる | [§5.5(b)と§5.6](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L344-L356)に戻り、コピーに対する制限か、別のサービスに対する制限かを特定する。 |
| DT17-111 の 1100 | 二つの形式の許可を示しても、変更に適したソースの入手経路を示せていない | [OSD 2](https://opensource.org/osd)に照らす配布例としては証拠不足。実物の入手経路を確認する。本文から配布の事実は導けない。 |
| DT17-116 の 1100 | 許諾は届くが、まだ受領も取得もしていない。二つの経路を同時に示す問いには0 | [§2.4](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L176-L183)の直接許諾については独立に説明できる。[§7.4](https://github.com/yutapr0117-design/portfolio/blob/7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L424-L427)の列挙にないことだけで他の法的根拠は排除しない。 |

### 実例の数として数えない行

DT17-117 の A は対象の明示、B は対象の指定がない場合の付随。通知を一つに固定するなら、両方が1となる行は実例にならない。全列挙は式の検算に使い、反例を提出するときは両立する事実に限定する。DT17-090 で同じ版番号を過去の複数の管理者が使ったという設定にも、その履歴の証拠が要る。

### 反例を残す単位

版と行、対象の人・素材・時、成立し得る入力、試読に反する結論、その根拠となる語を一緒に残す。法域によって答えが変わる部分は未決として分ける。式や正答を直す前に、隣接する一条件だけを変えた例も読み直す。
