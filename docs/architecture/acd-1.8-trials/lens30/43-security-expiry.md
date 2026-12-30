# 担保解除後に残った取立権と失った権限を区別する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 担保解除後も過去に一度行使できた銀行はどこまで拘束されるか

§7.2(b) は is or becomes entitled と書く。担保を解除した後、銀行が解除前の侵害の回収権だけを残す例で、全拘束が消える読みと、将来の無関係な権利まで拘束する読みを分ける必要がある。

[ACD-1.8 試案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L425) ・ [§7.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSI 新規基準 2・担保関係の終了](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§7.2 の次の一箇所を置き換える。単独で 7 語から 18 語（差 +11 語）。本文は 5,169 語から 5,180 語になる。

**Before**

> or recover for its infringement against others;

**After**

> or recover for its infringement against others, but only as to rights or powers retained in that capacity;

## 採否を分ける二例

1. 過去分の回収権を銀行が残す限り、その権限に対応する範囲で拘束を残す。
2. 解除後に別個に取得した無関係な特許へは、この担保だけを根拠に義務を延ばさない。

## 受け手への影響と残る問題

保有中に生じた違反の責任まで消す読みが出ないか要検討。既に与えた直接許諾を解除で終わらせない。

**現状を残す場合**　残存権限に絞る句が譲受人一般にも掛かるなら、担保の終了例は開示だけにして §7.5 との境界を示す。
