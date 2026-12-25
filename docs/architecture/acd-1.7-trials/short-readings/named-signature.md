# ACD 1.7 SC17-151｜§10.2の署名者を名詞で残したまま2語減らす

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

[発議9](https://github.com/yutapr0117-design/portfolio/commit/bd26ebe1ec85d2e3a63aaf524df518f58ede6129)で署名者を明記した理由を保ちながら、法律による限度の部分だけを短くできるか。

署名者と通知の対象を同じ語で残し、適法性の限定を文頭に移して比較する。

## 置換対象

- [更新後の§10.2](https://github.com/yutapr0117-design/portfolio/blob/bd26ebe1ec85d2e3a63aaf524df518f58ede6129/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L520-L522)　`The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits.`
- 短縮案　`To the fullest lawful extent, the Dedicator adopts such a notice as the Dedicator's signature.`

## 三者の確認

1. 会社が自ら通知を置く。会社の署名として扱うとの意思を読む。
2. 会社の授権を得た担当者が掲示する。[同じ条の末尾](https://github.com/yutapr0117-design/portfolio/blob/bd26ebe1ec85d2e3a63aaf524df518f58ede6129/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L541-L543)を併読し、担当者本人の署名と取り違えない。
3. 受領者が既存の通知をそのまま転記する。転載だけを受領者自身の新しい署名としない。

## 見送り条件

*lawful extent* が法の許す効果の上限ではなく、通知自体の適法性を前提とする条件と読めれば原文を保つ。譲受人や掲示者に先行詞が移る代名詞は使わない。署名としての採用と、各地の形式要件を満たしたかの判断は分ける。

## 検証範囲

更新後の§10.2に原文は1回。空白を畳んだ逆置換は一致した。条番号を除いた条は355語から353語、全文は5,198語から5,196語。この置換をSC17-101と重ねない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文を更新後の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
