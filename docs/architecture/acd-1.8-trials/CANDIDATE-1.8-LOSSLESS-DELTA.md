# 1.8 試案 §1.8　差分圧縮した更新データが原作の複製を運ぶ場合を明確にする

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L81-L83) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

旧版を基準に圧縮し新版の複製を復元する配布方法がある。差分配信しただけで Result に分類されると複製を扱う経路から外れ得る。

OSD 8・分割配信した更新の同一性。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L81-L83)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> including object code compiled from it and a copy contained in a Result,

この範囲だけを次の文言に替える。

> including object code compiled from it, a copy contained in a Result, and a lossless encoding recoverable with a specified base copy,

区切り線より下を空白で数えると、置換部分は 13 語から 22 語（+9）。単独で採用すると本文は 5,258 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 特定の旧版と受信データから献呈済みの新版が一意に復元される。符号化だけを理由に別の成果物としない。
- 特徴量の比較報告だけを送り、指定の旧版と合わせても新版を復元できない場合は含めない。

## 採否の判断

受領者には Result として §2.3(b) を根拠にする読みが狭くなる可能性がある。§1.9 は処理自体も扱う。

復元される素材の範囲に限り採る。独自に書いた修正パッチ全体まで複製とみなす反例が残れば一般語を残す。
