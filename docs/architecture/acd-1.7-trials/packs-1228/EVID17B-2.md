# EVID17B の手書きの冊 2/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `f5d7a2b4ef64239d…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `EVID17-NNNN` で、前に受けた別の zip と重なる。この置き場では `EVID17B` と呼ぶ。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

### 26　管理者交代を、既存の複製許可の撤回と読ませない

P1 ・ §10.7 ・ +11語 ｜ N1・N2・N8 ｜ Issue ・ PR ・ 個別差分

テキストの著者が与えた複製許可と、後任管理者が版番号を付けられることが別々に書かれている。　管理者が交代した後に、以前の原文を同梱する人と、文言を変えて同じ識別子で出す人を比べる。

差し替え案　L639–639

```text
       which the authors of this text give. A change of Steward does not by
       itself alter those permissions.
```

**判断材料**　既に与えた許可を役職交代だけでは変えない。同じライセンス名を使える例外を広げず、第三者の権利取得を作り出さない。

**確かめ方**　原文の複製は維持し、改変版の名称規則を維持する。自作ソフトの名前に規則を持ち込まない。

[§10.7 L639–639](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L639) ・ [開示 L131](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L131) ・ [1.7-58](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L527)

### 27　同梱しただけの別プログラムを波及範囲から明示的に外す

P0 ・ §1.13 ・ +16語 ｜ OSD 1・8・9 / N5 ｜ Issue ・ PR ・ 個別差分

派生物の範囲が未定義で、同じ媒体や製品の中にあるだけの独立物にまで約束が及ぶと主張され得る。　有償の開発環境の媒体に、独立して動くコンパイラとACD対象のサンプルを並べる。

差し替え案　L148–148

```text
       Result. Distributing an independent program alongside Covered Material
       does not by itself make that program Covered Material.
```

**判断材料**　単なる同梱を除く。実際に派生したもの、対象物の複製、Resultの扱いは変えない。§2.3(a)の特許の組合せテストも別に残す。

**確かめ方**　同一媒体、媒体から抽出、実際に改変を加えた複製の三形態で判定する。独立プログラムへライセンス選択を強制しない。

[§1.13 L148–148](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L148) ・ [開示 L127](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L127) ・ [1.7-29](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L307) ・ [1.7-34](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L340)

### 28　外部規約による追加制限の禁止を主語の近くに移す

P1 ・ §5.1 ・ -11語 ｜ OSD 5・6・7・10 / N4 ｜ Issue ・ PR ・ 個別差分

長い列挙の間で、追加してはいけない対象と禁止される条件が離れ、Resultであることだけを理由にする限りが他の対象にも掛かり得る。　作者が登録規約で改変ソフトの商用利用を禁止する一方、自分の別サービスの利用枠を販売する。

差し替え案　L327–331

```text
  5.1  The Dedicator covenants not to impose any additional condition,
       obligation or restriction by contract, registration, terms of access
       or any other collateral means. This applies to the Work, anything
       derived from it, and any Result by reason of its being a Result.
```

**判断材料**　同じ範囲を狙った短縮。規約の例を減らすため利用規約や登録がなお入るか反対の読みを試す。§5.4と§5.5を維持する。

**確かめ方**　契約、登録、利用規約、アクセス時の条件を別々に当て、単にResultであるという理由以外の独立した取引と区別する。

[§5.1 L327–331](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [開示 L119](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L119) ・ [1.7-33](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L332) ・ [1.7-34](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L340)

### 29　譲渡、独占許諾、担保で行使権が必要な場合を分ける

P0 ・ §7.2 ・ -1語 ｜ N2・N3・N4 / OSD 7 ｜ Issue ・ PR ・ 個別差分

長い一文の最後の条件が譲受人にも掛かると、権利を取得しただけでは約束に拘束されない読みが生じ得る。　権利を取得した会社、損害回復だけが可能な独占的被許諾者、まだ行使できない担保権者を並べる。

差し替え案　L439–444

```text
       (b)  as to a right, claim or application described in Section 7.5, any
            person who, after this Dedication is applied, takes a transfer of
            it, takes an exclusive licence of it and is or becomes entitled
            to enforce it or recover for its infringement against others, or
            takes a security interest in it and becomes entitled to enforce
            it;
```

**判断材料**　三つの入口を区別する。譲受人に独立の行使要件を読んでいた場合は負担が増える。実際の対抗力は適用法に残す。

**確かめ方**　譲受人には取得、独占的被許諾者には行使または回復、担保権者には行使可能となることを対応させる。取得前の独自特許は含めない。

[§7.2 L439–444](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L439-L444) ・ [開示 L157](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L157) ・ [1.7-47](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L433) ・ [1.7-48](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L443) ・ [1.7-51](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L471)

### 30　提供者が変わっても許諾の範囲を維持する

P1 ・ §7.1 ・ +4語 ｜ OSD 7・8 / N3 ｜ Issue ・ PR ・ 個別差分

「提供された複製」の提供者を最初の献呈者に限る読みでは、ミラーから受け取った人にどの保護が残るか分かりにくい。　公開終了の翌日に独立したミラーから以前の版を入手する。作者は現在の配布ページにだけ非商用と記している。

差し替え案　L431–431

```text
       copy of the Work made available, whoever supplied that copy.
```

**判断材料**　適用済みのWorkに関して提供経路への依存を外す。未適用の私的な原稿へのアクセスや、別の権利者による提供の適法性を保証しない。

**確かめ方**　本人配布と再配布で§7.1を同じに扱う。初回の適用要件まで消えていないことを別に確認する。

[§7.1 L431–431](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L431) ・ [開示 L101](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L101) ・ [1.7-20](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L202) ・ [1.7-46](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L425)

### 31　識別子の大小文字と、説明文中の単なる言及を分ける

P1 ・ §10.2 ・ +10語 ｜ N4・N6 / OSD 10 ｜ Issue ・ PR ・ 個別差分

識別子は大文字小文字を問わない。より長い識別子の一部や互換性表の引用まで適用表示と誤認される余地がある。　ヘッダの小文字の識別子、末尾に別の版記号が付いた文字列、過去の対応表への引用を比較する。

差し替え案　L578–578

```text
       Section 10.1 identifiers match regardless of case, but a match within
       a longer identifier does not suffice.
```

**判断材料**　単独の識別子としての照合に絞り、名称と版を使う経路を残す。機械処理の識別子としての外部登録は意味しない。

**確かめ方**　小文字の完全一致は認め、より長い識別子の部分一致だけを外す。文中の言及は§10.2前段に戻って判断する。

[§10.2 L578–578](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L578) ・ [開示 L125](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L125) ・ [1.7-58](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L527) ・ [1.7-59](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L541)

### 32　学習の記録を提出しなくても許諾が失効しないと明示する

P1 ・ §2.3 ・ +13語 ｜ OSD 6・7・10 / N3・N7 ｜ Issue ・ PR ・ 個別差分

ある特徴の由来を立証する難しさと、処理履歴の保存が許諾条件であることとが混同されやすい。　複数の資料で学習し、元資料の教示は確認できるが訓練時のログがない。特徴が無関係な場合も比べる。

差し替え案　L198–198

```text
            the Work was processed, or was the starting point for what was
            made. This licence does not require You to create, keep or
            disclose processing records.
```

**判断材料**　記録の作成・保存・開示を条件にしない。立証責任の配分や特徴の出所に関する推定を足さない。§4.2と重複する点が費用。

**確かめ方**　証跡の有無だけで許諾を反転させない。根拠が乏しいときは不明とし、処理しただけで特徴の由来を推定しない。

[§2.3 L198–198](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L198) ・ [開示 L107](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L107) ・ [1.7-18](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L168) ・ [1.7-19](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L189)
