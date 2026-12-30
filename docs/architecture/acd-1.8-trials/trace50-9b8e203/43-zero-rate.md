# §5.5　取得速度の例外から取得を恒久的に遮断する条件を外す

ACD 1.8 試案の検討資料 · 例外の限定 · 単独で +10 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L356–357](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L356-L357)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

提供すると表示したコピーについて、毎期ゼロ件の上限を更新する。速度という名目だけで §5.5(b) の例外に入ると取得の禁止との境界が消える。

## 英文の置換候補

置換前

```text
except a
            term limiting only the rate of obtaining it.
```

置換後

```text
except a term limiting only the rate of obtaining it and allowing it to be obtained within a finite time.
```

## 二つの事例

1. 転送に時間がかかっても、提示された条件の下で有限時間内にそのコピーを最後まで取得できるなら速度の例外を検討できる。
2. 上限ゼロが期限なく更新されて取得が完了し得ない条件はこの例外だけでは正当化できない。

## 費用と採否

**影響を受ける人**　事業者が取得可能性を説明する負担が増す。サービスを存続させる義務が §8.1 に反して生じないよう、既に提供するコピーの条件に限る。

**現行を残す理由**　極端に長い有限時間でも通る欠点がある。閾値を本文に固定するより現行を保ち、実質的な禁止を運用例に記す余地もある。

## 照合先

[ACD-1.8-DRAFT.txt L349–362](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L362) · [ACD-1.8-DRAFT.txt L462–465](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L462-L465) · [OSD 10・取得方法の中立性](https://opensource.org/osd)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
