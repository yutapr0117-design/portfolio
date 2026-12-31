# OSD 10｜ネット接続のない読取機で通知先を開けない場合の判定を分ける

**反映先案**　ACD-1.4 の OSD 10 反論表と、その根拠欄。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[反論表の該当行](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L156-L156) ・ [外部サービスとの通信](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L456-L456)

媒体に識別子しかなく、装置がWebを閲覧できない。適用されたこと、本文を取得できること、受領側で許諾が発生することの三つを分けないと、ネット接続が条件のように読める。

## 英文案

Assume a valid dedication and an offline device carrying the specified identifier with the covered firmware. Section 16.2 makes the accompanying full text unnecessary on those facts. No callback, signature or click is required of the recipient. Availability of the exact text for an independent audit is still a practical concern. An unrecognised internal part number is a different case.

## 反例と判定

指定識別子を含む読取専用媒体のネット接続を切っても、受領者に追加操作は要らない。社内管理番号だけに替えた場合は §16.2 の識別子による十分性を推定しない。

**残る限界**　識別子が表示されているだけで適用者の権限や表示対象を証明しない。監査用の同梱を新しい配布条件にしない。

## 照合する字句

[1.4 §16.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L648-L661) ・ [1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L149-L152) ・ [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L226-L232)

- 1.4 §16.2 `whether or not a copy of this text accompanies that material`
- 1.4 §2.3 `without any act of acceptance by You`
- 1.4 §4.2 `by any means now known or later devised`

OpenAI Codex (ChatGPT) · AI-generated
