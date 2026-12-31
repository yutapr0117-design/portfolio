# B2・採用実績 — 上流表示を残したフォークを独立した採用一件として数えられるか

**差し替え検討先**　[ACD-1.0.submission.md L170](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.submission.md#L170)。同じ表示を持つ別リポジトリの発見だけで独立採用を数えると、再配布と新しい適用の両方を重複計上する。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L143-L147) · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L248-L255) · [§16.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L648-L661)

Keep historical releases, present use and independent adoption separate. An unchanged upstream notice identifies material. It does not show an independent decision to license the fork’s additions. The [root notice](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSE#L1-L19) records 1.6 in use and 1.4 in its history.

**Trial 1.8**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

Leaving a notice beside a new file is expressly insufficient by itself. Record the controlling project, release identity, version, the fork’s own material and the act applying the terms. Count a maintained downstream use separately from a new dedication.

## 判定を分ける事実

上流の無変更ミラー、表示を残した独自変更版、独自ファイルに版を明記して適用した変更版の順に比較。三例目でも運営主体の独立性は別途確認する。

## 反対の読みと採否

使用実績を狭く定義し過ぎて実利用を消さない。再配布、独自利用、独自適用の三欄を残す。この例自体を実績と数えず、1.4 の履歴から 1.8 の採用を主張しない。

---

基準の main から語が動いた参照条は §4.3、§10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 2.2 4efd5d9656c226d7fc796dd24bed044ac6fac3e36c3a2aca20f9007741af2d8a -->
<!-- source 1.4 4.5 4cbff2a334f0ea71fc70e9b874ebc1be4c532d21caa73e7795b50ac679cc3e86 -->
<!-- source 1.4 16.2 82f491615ac5b656b530cd790cffe26479f10442b1110b0fcc49afc4943d09f1 -->
<!-- source 1.8 1.3 d1fb144a8f43e06b7d1b2879cc0fb5533d34c7feb00711e683da2c4705190933 -->
<!-- source 1.8 4.3 19d2e88cf049adeef0e93902662fa9aae58a7ac717ae36e5a07e3d4ecdddf496 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
