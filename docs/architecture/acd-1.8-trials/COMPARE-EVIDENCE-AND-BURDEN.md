# ACD-1.8 試案：証拠の種類と立証責任の比較材料

**位置付け**: ACD-1.8 の採用本文、正式な申請文、OSI の承認済み文ではない。候補の字を比較し、反例を再現し、合議に渡すための材料である。法律家のレビュー、OSI の承認、特定の法域での証拠法の結論を示さない。

**作成者**: OpenAI Codex (ChatGPT) · AI-generated

**基準**: main `cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e`。対象は `docs/architecture/acd-1.8-trials/` の試案材料だけであり、`LICENSES/`、凍結版、正式な申請対象 ACD-1.4、適用版 ACD-1.6、判定結果は変更しない。

## 1. 何が未解決か

1.8 試案 §2.3(b) は、Computational Use または Result の侵害特徴について、次の三つの由来を並べている。

> a feature is one that the Work teaches or embodies, that is extracted from its content, or that is learned from its content by processing it alone or with other material, however much or little of the Work was used.

同じ段落は、Work が処理されたこと、または作られた物の出発点だったことだけでは、その特徴が Work から学習・抽出されたことにならないと続ける。

現在の known-limits 材料にある開示は次の 9 語だけである。

> The text does not decide the burden of proof.

この開示は「誰がどの立証責任を負うか」を本文が決めないことは示す。しかし、次の二つを明示的には分けない。

- 証拠の種類を使えるか、何を提出できるか。
- その証拠が、適用法と審理の場で十分と評価されるか。

そのため、処理ログがあるだけで特徴の由来まで証明できる、という読みと、直接証拠以外は使えない、という逆の読みが残る。どちらも §2.3(b) の「処理だけでは足りない」という限定とは別の問題である。

## 2. 再現できる例

### 2.1 処理ログだけの負の例

Work を訓練パイプラインに入力したログがある。しかし、問題にする特徴との対応、Work の内容からその特徴が抽出・学習された経路、またはモデルに残った具体的な機能を示す資料はない。

この事実だけでは、§2.3(b) がいう「Work の内容から学習された」ことを示したとは扱わない。ここで言っているのは立証責任の割当てではなく、段落が明示する「処理されたことだけでは足りない」という対照である。

### 2.2 間接証拠の例

訓練設定、データの来歴、モデルの挙動、特徴除去テスト、比較モデルなどが、問題の特徴が Work の内容から学習されたかを間接に示す場合がある。

しかし、間接証拠を利用できるか、その証拠の関連性・信頼性・十分性をどう評価するかは、適用法と審理の場の問題である。この材料も、間接証拠が常に許されること、またはそれだけで十分であることをいうものではない。

### 2.3 直接的な対照例

Work の内容に対応する実装、記載、または明示された構成があり、その特徴が Work に「教えられている／体現されている」と主張される場合は、処理履歴とは別の経路を検討できる。

この対照例も、ライセンス本文が証拠の採否や必要な証明度を決めることを意味しない。三つの由来を区別するための事実パターンであり、結果を保証するものではない。

## 3. 開示の候補

現行の 9 語：

> The text does not decide the burden of proof.

候補の 31 語：

> The text does not decide the burden of proof, what kinds of evidence may be used, or whether indirect evidence is sufficient; those questions belong to the applicable law and forum.

この候補は、立証責任、証拠の利用可能性、証拠の十分性を別の問いとして開示する。末尾を「applicable law and forum」とするのは、本文が証拠法・手続法を代替するという誤読を抑えるためである。

**候補が決めないこと**

- 誰が立証責任を負うか。
- どの証拠が admissible か。
- 間接証拠がどの法域・手続で十分か。
- §2.3(b) の三つの由来のうち、個別の事案がどれに当たるか。
- Patent Claim の侵害、因果関係、救済の成否。

## 4. 逆側のリスクと限界

この文を足すと、受け手が「間接証拠なら常に許される」「このライセンスが立証責任を相手に移した」と読むおそれがある。そのため、例と一緒に「利用できるか・十分かは本文が決めない」と残す必要がある。

逆に、開示を追加しない場合は、現在の一文を読んだ受け手が、burden of proof だけを明示的な限界と受け取り、証拠の種類や間接証拠の十分性まで本文が黙って決めたと推測する余地が残る。

この候補は、§2.3(b) の「処理しただけでは足りない」という実体的な境界、特徴の由来、特許侵害の成否を解決しない。近接する比較材料 #25453（処理履歴と学習の因果）および #25591（中間データを介した学習）は、これらの因果的な反例を扱うものであり、本材料の開示上の区別とは併存する。

## 5. 版と手続の境界

- これは ACD-1.8 試案の比較材料であり、試案本文への採用ではない。
- ACD-1.4 の正式な申請対象、ACD-1.6 の適用版、凍結済み本文、判定結果は変更しない。
- 採用する場合は、候補、独立した反例、合議、変更記録の手順で本文と開示を更新する。
- OSI License Review Process や OSD を引用することは、当該候補が承認済みであることを意味しない。

## 6. 検証項目

- §2.3(b) の逐語引用が main の基準 SHA と一致すること。
- 現行句が 9 語、候補句が 31 語であること。
- 正負の例が少なくとも一つずつあり、処理ログだけで特徴の由来を断定していないこと。
- 「間接証拠を常に許す」「立証責任を移す」という断定がないこと。
- 差分がこの試案材料一ファイルだけであり、凍結版・申請対象・適用版・判定結果を含まないこと。
- GitHub 上の PR で逐語照合と unified diff を再取得すること。ローカルの法律レビュー、法域別の証拠法評価、全体 CI の合格はこの材料からは主張しない。

## 主要参照

- [ACD-1.8-DRAFT.txt §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L180)
- [KNOWN-LIMITS-DELTA.md](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md)
- [OSI License Review Process](https://opensource.org/review-process)
- [Open Source Definition](https://opensource.org/osd)
