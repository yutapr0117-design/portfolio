# ACD 1.8 修文を重ねたときに変わる判断

作成者 OpenAI Codex（ChatGPT） · AI-generated

検討対象は [ACD-1.8-DRAFT.txt L1–25](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L1-L25) の試案。採決、適用、提出、法律家による確認はいずれも行っていない。
各案を単独で読んだ後に、**片方だけを採った場合と、両方を採った場合で結論が変わる人**を探す。

## 先に保留する組合せ

### 出願を支配するための条件が許諾の範囲に戻ってくる

[PRISM-22](https://github.com/yutapr0117-design/portfolio/pull/23505)・[PRISM-27](https://github.com/yutapr0117-design/portfolio/pull/23552) ／ [ACD-1.8-DRAFT.txt L67–77](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77)・[ACD-1.8-DRAFT.txt L156–162](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L162)・[ACD-1.8-DRAFT.txt L183–189](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L189)・[ACD-1.8-DRAFT.txt L210–221](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L210-L221)

出願人から、成立後の請求項を一地域だけで無償許諾する権限を得た者を考える。その者は出願も特許も所有せず、第三者を拘束する権限もその地域を越えないとする。

- 22 だけなら §2.4 の worldwide を満たせるかが、出願の支配を認める前の問いになる。
- 27 も入れると、権限の及ぶ範囲で worldwide を満たせるから支配し、その支配が及ぶから許諾範囲が定まる、という循環が生じ得る。請求項の支配を要しない §2.5(b) にも、Patent Claim に入るかどうかを通じて差が出る。

**判断案**　27 の一般化は保留する。著作権側の §2.2 にだけ限定を置く対案と比較し、§1.7 の支配を、結論となる許諾範囲を使わずに判定できるまで二案を一緒には採らない。

## 別々の判断を維持できるか

### 一つの出力に二つの原因がある

[PRISM-23](https://github.com/yutapr0117-design/portfolio/pull/23515)・[PRISM-26](https://github.com/yutapr0117-design/portfolio/pull/23544) ／ [ACD-1.8-DRAFT.txt L79–89](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L89)・[ACD-1.8-DRAFT.txt L156–174](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L174)

出力ファイルが原文から複製された関数と、新たに算出した数値を含む。まず、関数だけが侵害原因の事例を置く。次に、関数を取り去っても残る、原文から学習した特徴だけが侵害原因の事例を置く。

23 は複製部分と残部を区別する。26 は行為を整理する。前者の事例では Work の使用について §2.3(a) を、後者では特徴の由来について §2.3(b) をそれぞれ検討する。両方の経路が問題になる余地も残す。配布が use に含まれるという理由だけで、後者の由来の証明を省けるなら、26 の限定が効いていない。**採否の基準**は、ファイル全体を一語で分類せず、行為と侵害原因を分けて結論を書けること。

### 借り手が約束を援用できても、求めた命令が出るとは限らない

[PRISM-29](https://github.com/yutapr0117-design/portfolio/pull/23570)・[PRISM-33](https://github.com/yutapr0117-design/portfolio/pull/23618) ／ [ACD-1.8-DRAFT.txt L435–438](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438)・[ACD-1.8-DRAFT.txt L448–452](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452)・[ACD-1.8-DRAFT.txt L467–483](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467-L483)

機器を借りた者が、自分の許諾の登録に必要な書面の署名を求める。別の場合には、同じ人が約束に反する権利行使の予防を求める。29 で受益者の入口を満たすと読めても、前者では本人の許諾、登録簿の要求と非公開の身元に関する例外を確認する。後者では対象となる約束と違反のおそれを特定する。

33 が §8.2 の制限を外しても、命令の成立要件や裁判所の判断まで定めない。**見送り条件**は、借りたという一事で署名義務や差止めを導く読みが残ること。まず受益者、次に義務の発生、最後に救済の順で判断する。

## 語数の費用

PRISM-21〜35 の全15候補について、区切り線の下から末尾までを空白で区切り、空白を一つに揃えて各旧句の出現が一度だけであることを確認して順に置換した。表題・識別子を含む 5,249 語が 5,365 語となる（+116 語）。二つの短縮案だけで 21 語減り、残る13案で 137 語増える。これは同時採用の推奨や公式な版の計測ではない。上の事例で読者の結論が改善しない増補は先に外す。
