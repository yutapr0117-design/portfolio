# B5・独立した許諾 — 一般許諾が無効な場合に学習と抽出の許諾は残るか

**差し替え検討先**　[ACD-1.0.submission.md L470-483](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission.md#L470-L483)。取下げ条件の説明は 1.4 の独立した二つの条を数えている。1.8 では両方の行為が一つの条に入るため、条番号の置換だけでは残存範囲を過大に示す。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L222-L224) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L333-L336) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L380-L383) · [§15.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L609-L614)

The fallback analysis can still point to express computational and extraction provisions outside §4 if the defect is local to §4. It expressly stops short of treating them as a general substitute.

**Trial 1.8**　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240-L245) · [§9.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L492)

Suppose all of §2.2 fails locally after reformation has been considered. Both of those express copyright-side routes now sit inside the failed clause. Assess surrender, the covenant and the patent licence separately. Independence cannot restore a deleted permission.

## 判定を分ける事実

§2.2 末尾の一部だけが分離可能な場合と、§2.2 全体が失効する場合を分ける。前者で学習・抽出を一律に消さず、後者で独立の明文許諾として数え直さない。

## 反対の読みと採否

同じ瑕疵が他の条にも及ぶ場合はさらに狭まる。一般許諾の欠落を特許許諾や不行使だけで補えるとの説明を退け、§E.2 の判断を再開する。

---

基準の main から語が動いた参照条は §2.3、§2.7、§9.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 4.1 9135729b4b70536c691b3a85b93f04b684d83b159af4af36bce6ed62474b4aa6 -->
<!-- source 1.4 6.1 26df7b2c65f7df4994c12092098b59f45a3636a8eb861127082595343ce7bf80 -->
<!-- source 1.4 7.2 8de342628204a5fe76eeed1c748706e974ae015f7181c8248b4f040a289b506f -->
<!-- source 1.4 15.2 dd680a498d97a8793b8f9688e4ea3ab212b68038497cb890c58ff7f761ae3d5d -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
<!-- source 1.8 2.5 7f464a5bbf59951a25ec333c2c38f2971d2fb74b0733bba5fd2d5649df947e23 -->
<!-- source 1.8 2.7 c6c30cac8a52dd55f1db8c63d60238726e1a46274daf7f8fbd796fd1b010114a -->
<!-- source 1.8 9.2 170be28705bd5467ed203afbaafe92acde39f4c1e0821728779b6cafe6d56cba -->
