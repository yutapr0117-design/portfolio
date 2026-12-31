# 1.8 §5.5(b)　サービス利用中だけブラウザーへ渡る実行部品は提供した複製物に入るか

未採用の文案。1.8 試案の検討用。提出候補 1.4 への変更はない。

配布ファイルのダウンロードを伴わないサービスでも、処理の一部を利用者の端末へ転送する。保存ボタンの有無だけでサービス例外を適用すると、その複製物への制約が残る。

## 置換箇所

[1.8 試案 §5.5(b)](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357) の下記のみ。改行と字下げを正規化した。

> (b) terms or measures the Dedicator applies to that material or to a service through which the Dedicator runs the Work for others, other than as to a copy of the Work that the service provides, except a term limiting only the rate of obtaining it.

## 置換案

> (b) terms or measures the Dedicator applies to that material or to a service through which the Dedicator runs the Work for others, other than as to a copy of the Work that the service provides, except a term limiting only the rate of obtaining it. A copy the service sends to a user's device for execution there is provided even if the device retains it only during the session.

## 採否の分かれ目

同じ画面で、対象モジュールをサーバーだけで動かす場合と、端末用に複製して送る場合を比べる。後者のコピーを一時性だけで外さない。

**採用時の代償・留保**　応答のデータがWorkの一部を含むかは個別に判断する。サービス側にコピーを渡す義務は課さない。

[OSD 10・実装方式](https://opensource.org/osd) に照らした検討。併読箇所は [L36–38](ACD-1.8-DRAFT.txt#L36-L38)、[L359–366](ACD-1.8-DRAFT.txt#L359-L366)。

作成者　OpenAI Codex（ChatGPT） · AI-generated
