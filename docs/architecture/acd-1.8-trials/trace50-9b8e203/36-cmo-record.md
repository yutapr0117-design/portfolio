# §2.5　管理団体への委託の継続を識別義務の基準日に照合する

ACD 1.8 試案の検討資料 · 履行範囲変更 · 単独で +1 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L204–206](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L204-L206)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

条項前半は従前の委託が続く間に限る。後半の so assigned or entrusted が既に終わった履歴まで含むなら、全権利が戻ったソフトの配布でも過去の団体名を探す負担が残る。

## 英文の置換候補

置換前

```text
the
            organisation, the material, and the rights it so assigned or
            entrusted,
```

置換後

```text
the organisation, the material, and the rights that remain so assigned or entrusted
```

## 二つの事例

1. 適用時に委託が存続している楽曲を同梱する場合、団体・楽曲・権利を特定する。
2. 適用より前に委託を完全に終了し、団体が扱う権利も残らない場合は過去の委託だけで表示させない。

## 費用と採否

**影響を受ける人**　受領者は過去の利用についてどこに確認すべきかを失う。精算中の既発生分について権利が残るかを調べる必要もある。

**現行を残す理由**　委託履歴の開示も目的なら現行を残す。識別の遅延で義務を逃れられないよう、直後の適用又は組込み時の期限は維持する。

## 照合先

[ACD-1.8-DRAFT.txt L196–208](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L196-L208) · [ACD-1.8-DRAFT.txt L270–275](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [新規基準6・履行可能性](https://opensource.org/licenses/review-process)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
