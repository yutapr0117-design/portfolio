## 900. ACD 1.7 英文再構成 900 —— §10.1通知例のSPDX行をLicenseRef形式に一本化する

- 前 *"SPDX-License-Identifier: ACD-1.6 (LicenseRef-ACD-1.6 while not on the SPDX License List)"* → 後 *"SPDX-License-Identifier: LicenseRef-ACD-1.6"*

比較元は [1.6 草案 §10.1通知例](https://github.com/yutapr0117-design/portfolio/blob/20b0eb260f41d41cc865d9392277c5e0a9c8df29/LICENSES/ACD-1.6-DRAFT.txt)。

### 判断を分ける場面

試作010の反例2件（行をそのまま抽出しても説明句が残らない／この行を公式リスト掲載の証明に使わない）は改善形でそのまま成り立つ。

**見送りの条件**　非対称は弱点として明記したうえで試作形を採る。理由は、SPDX License List未掲載の間はLicenseRef-形式がSPDX仕様上の正しい識別子であり、例の行をそのまま写す利用者が無効な識別子を写す事故を防ぐ利益が勝るため。§10.1本文の二識別子の記述自体は変更しない（1.7化の際に通知内の全箇所を同期する旨は試作010の論点どおり送信時の確認事項とする）。

**台帳の扱い**　根拠は次の範囲に置く。SPDX仕様のLicenseRef-形式（未掲載ライセンスの識別子はLicenseRef-で始める）に依拠する。出典：https://spdx.org/licenses/ （SPDX License List公式頁。本ランでは仕様本文の逐語引用までは行わず、形式の実在の確認に限る。）

語数：対象行10語→対象行2語（−8語、本ランで数え直し）。公式測定器の実走は送信時に確定番号ファイルで行う。

~~~sh
python3 -I .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/900-spdx-notice-muse.md --version 1.6 --select 900
~~~

本案は ChatGPT（Codex名義）の試作010の材料を基に、一次資料で裏を取り直し、弱点を直した改善形である。未採用の比較案。人・法律家による起草やOSIの判断を示さない。

作成者: Muse
