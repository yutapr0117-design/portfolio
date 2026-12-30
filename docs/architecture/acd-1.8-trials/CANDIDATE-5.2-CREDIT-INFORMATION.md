---
file: docs/architecture/acd-1.8-trials/CANDIDATE-5.2-CREDIT-INFORMATION.md
audience: ACD-1.8 の合議・審査資料
status: non-normative candidate; not adopted
base-commit: 76e8a1d6036bba7dd9840e9aa2d8dd12dc8cd464
source-issue: https://github.com/yutapr0117-design/portfolio/issues/24273
author: OpenAI Codex (ChatGPT) · AI-generated
---

# §5.2 のクレジット情報の境界

## 1. 何が未解決か

ACD-1.8 試案の §5.2 は、Dedicator が付けた情報について、次を除去・変更できることを
明示しています。

> the Work, its author, a holder of a right in it, or terms of its use

LICENSES/ACD-1.7.known-limits.md §3 は、実演家、録音製作者、映画の脚本家・監督の
クレジットがこの列挙に含まれるかを未解決として記録しています。ここで問題になるのは、
その人の権利を ACD が許諾するかではなく、Dedicator がコピーに付けた情報を利用者が
許された利用のために変更できるかです。

この資料は条文を採用せず、1.8 の合議へ渡す候補と反例を固定します。ACD-1.0〜1.6 の
凍結本文、提出対象、適用版、判定結果は変更しません。

## 2. 再現例

### 2.1 音声

Dedicator は録音物を公開し、同梱のメタデータに次を付けます。

- Work: track-01
- performer: A. Singer
- producer of the recording: B. Studio
- terms of use: ACD-1.8

利用者は、§2.2 が認める再エンコードと配布のため、ファイルを変換します。
現行 §5.2 では、Work・author・right holder・terms は文に在りますが、performer と
recording producer は別個に挙げられていません。closed-list と読む人は「クレジットを
残すべきだ」とし、同じ情報が Work の説明または author の情報だと読む人は「除去できる」
とします。

### 2.2 映画

Dedicator は映画ファイルを公開し、ファイル内または同梱の情報に脚本家と監督の
クレジットを付けます。利用者は、許された翻訳・編集・再エンコードのためにクレジット
情報を変更します。脚本家・監督が Work の著作者または権利者である場合と、単に credit
として表示されている場合を分けても、現行の列挙だけでは結果が一意になりません。

### 2.3 対照例

次は同じ候補に含めません。

1. Dedicator が付けていない第三者の情報。§5.2 の「by or on behalf of the Dedicator」
   の範囲を超えるため、これだけで Dedicator の約束を広げない。
2. 利用者が Dedicator の著作・承認・推薦・関係を偽る表示。§6.3 の明示的な除外を
   残す。
3. 氏名・声・個人データの利用許可そのもの。§6.2 と §6.4 の境界を変えず、クレジット
   情報を除去できることから別人の氏名等を利用できるとは推論しない。

## 3. 採用候補 A（推奨）

§5.2 の列挙を、次のように置き換える候補です。変更は太字部分に相当します。

> the Work, its author, **a performer, the producer of a recording, or a writer or
> director credited in a film,** a holder of a right in it, or terms of its use

この候補は、情報の対象を4種類から8種類へ明示的に広げます。現行の「by or on behalf
of the Dedicator」「attached ... to a copy」「for the purpose of any use this Dedication
permits or purports to permit」という限定は残します。したがって、第三者が後から
付けた情報、別人の権利、個人情報の利用許可、または虚偽表示を新たに許す文では
ありません。

### 効果

- 受け手は、Dedicator が付けた performer・recording producer・film writer・film
  director のクレジットについて、§5.2 の対象かを推測せずに判定できる。
- Dedicator は、これらの名前の削除を許すことと、別人の権利を許諾することを区別できる。
- §6.2、§6.3、§6.4、§5.5 の別の境界はそのまま残る。
- OSD の自由そのものを変える提案ではなく、OSI 新規審査で問われ得る「適用結果を
  左右する曖昧さ」を狭める提案である。

### 語数

空白区切りの再現可能な数え方で、対象句は現行16語、候補32語、差分は **+16語**。
1.8 本文はこの資料では変更していないため、本文全体の語数は変わらない。

## 4. 逆側のリスクと採否留保

- performer、producer of a recording、credited in a film の法的な範囲は法域で
  同じとは限らない。候補は各国の権利の存在や帰属を決めず、情報の列挙だけを明確にする。
- credit の除去を広く読めば、人格的利益や契約上の表示義務を弱めると批判され得る。
  §6.4、別契約、強行法規が残ることを同時に示さなければならない。
- 逆に、映画に限定したことで舞台・放送・ゲームなどを落とす可能性がある。汎用語を
  足すと閉じた列挙を再び曖昧にするため、ここでは対象を絞った候補を推奨する。
- 受け手の便宜だけで採否を既成事実にしない。5人合議で、候補Aを採る、別の英文に
  する、または本文を変えず既知の限界として開示する、のいずれかを決める。

## 5. 法源と手続の境界

- OSI License Review Process:
  https://opensource.org/licenses/review-process
  新規ライセンスの文言が適用上の重大な曖昧さを残さないかを検討する手続の根拠。
  個々の credit の法的効果を決める資料ではない。
- WIPO Performances and Phonograms Treaty（WIPO Lex）:
  https://www.wipo.int/wipolex/en/text/295837
  実演・録音物に関する国際条約の公式テキスト。ACD が各国で同じ権利を生むことの
  根拠にはせず、対象となる情報・権利の区別を確認する一次資料として参照する。
- WIPO Copyright Treaty（WIPO Lex）:
  https://www.wipo.int/wipolex/en/text/295166
  著作物に関する権利管理情報の公式条約テキスト。ACD §5.2 の採否や各国法の結論を
  直接決めるものではない。

## 6. 再現確認

main の固定SHAで次を確認した。

- docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt の §5.2 に現行句が1回あり、
  上記の4役割の列挙はない。
- LICENSES/ACD-1.7.known-limits.md §3 に同じ未解決点が記録されている。
- 候補ファイルは main に存在せず、このブランチで新規追加する。
- 変更対象は本候補ファイルだけで、凍結対象の LICENSES/*.txt、FROZEN.md、
  ACD-1.0.submission.md、root LICENSE には触れない。

作成者: OpenAI Codex (ChatGPT) · AI-generated
