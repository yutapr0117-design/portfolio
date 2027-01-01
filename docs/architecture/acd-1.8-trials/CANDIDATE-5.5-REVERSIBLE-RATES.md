# 1.8 試案 §5.5　生涯一回だけの取得を速度制限の例外に入れない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

毎月一回と生涯一回の双方を期間当たりの取得率と読める。後者では媒体故障後に取得機会が戻らない。

OSD 7・取得回数の恒久上限と配信量の調整。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> except a term limiting only the rate of obtaining it.

この範囲だけを次の文言に替える。

> except a term limiting only the rate of obtaining it, with capacity replenished continuously or periodically.

区切り線より下を空白で数えると、置換部分は 10 語から 16 語（+6）。単独で採用すると本文は 5,255 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 毎月の取得枠や連続的に回復する帯域はほかに制約がなければ例外の候補に残る。
- 生涯を一期間として取得枠を再付与しない条項はこの速度例外に依拠できない。

## 採否の判断

受領者が利用できる配信サービスが減り得る。長期間ごとにわずかしか回復しない枠はこの修正でも防げない。

§8.1 に反して再配信の義務を設ける意図はない。事実上使えない補充周期をどう扱うか、別の読みを得るまで保留する。
