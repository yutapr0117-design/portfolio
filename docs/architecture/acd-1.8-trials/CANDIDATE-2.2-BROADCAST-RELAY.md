# 1.8 試案 §2.2　放送を受けて同時再送信する者の行為を明示する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L145-L149) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

定義に放送の権利を含めても、実際に許す行為の列挙では最初の放送しか目に入りにくい。再送信事業者が公衆伝達の範囲を独自判断する必要がある。

OSD 10・伝送経路による解釈の差。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L145-L149)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> perform, display, broadcast, communicate to the public, publish, distribute

この範囲だけを次の文言に替える。

> perform, display, broadcast, retransmit, communicate to the public, publish, distribute

区切り線より下を空白で数えると、置換部分は 9 語から 10 語（+1）。単独で採用すると本文は 5,250 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 放送に関する権利も持つ適用者が公開した音声つき教材を別回線で中継する。
- 教材の台本だけに権利を持つ人の適用では、第三者が制作した番組の再送信まで扱えない。

## 採否の判断

動詞を一つ足すと列挙外の送信方式が除外されたように見える危険がある。

§1.12 の例示規則を維持し、§1.6 の既存の権利に対する行為の明示にとどまる場合に採る。
