# 1.8 試案 §2.5　集中管理の委託が地域や期間で分かれる場合に表示対象を絞る

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L204-L208) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

同じ録音の同じ権利を時期や地域で異なる団体が管理すると、団体名・素材・権利名からは一つの販売に両者の請求が及ぶか判断できない。

OSD 1・配布者が負担し得る費用の特定。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L204-L208)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> the organisation, the material, and the rights it so assigned or entrusted,

この範囲だけを次の文言に替える。

> the organisation, the material, the rights it so assigned or entrusted, and any limits of territory or time on that mandate,

区切り線より下を空白で数えると、置換部分は 12 語から 21 語（+9）。単独で採用すると本文は 5,258 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- ある地域で年末までの委託と翌年からの委託を分け、対象の販売日を対応付けられる。
- 制限のない委託に新しく区域や終了日を設定させない。販売ごとの申告も求めない。

## 採否の判断

受領者の照合は容易になるが、受領者が献呈者にもなる場合、非公開の契約条件が履行を妨げ得る。

§4.1 の役割の区別と §2.5(a) の既存の識別時点を維持する。守秘義務に反する場合は採用せず適用者向けの例示にとどめる。
