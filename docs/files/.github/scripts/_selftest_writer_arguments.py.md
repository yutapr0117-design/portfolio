---
file: .github/scripts/_selftest_writer_arguments.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_ci_verify.py
---

# 書込道具の引数の自己対照

## What

7つの書込道具の実 main を一時資料で呼び、未知の確認指定を無視して保存しないことを対照する。

## Why

既知の指定だけを拾う実装では、--dry-run や --check の誤記を添えても書込処理へ進む。入口で全体を解釈しなければ、確認意図と実処理が食い違う。

## How

python3 .github/scripts/_selftest_writer_arguments.py --self-test

Check 489 から64対照を実行する。正常な保存・比較、オプションの位置、未知指定、余分な位置引数、値不足を比べる。既存の資料生成・条番号更新28対照と併せて同じPRの原因を守る。

## Constraints

- HTTPは合成応答、待ちは省略する。取得元の真正性・全月取得・読了の証明ではない。
- 保存先とhomeは一時dirに束縛する。正式なcache・基準線・固定資料に書かない。SPDXの正常対照は保存本文とXMLの一時コピーだけを使い、生成後の全bytesが一致することを確かめる。
- errataの子プロセスとsafe_mergeのGit/ghは代替境界に記録する。remote mergeやPR作成は実行しない。safe_mergeの手元の衝突fileだけは実際のresolverで書き換える。
- 数の同期と法的な問いの対照では、無関係な入力の計測を小さな既知値に置換する。実mainの引数判断、apply_sites、基準線の保存を実行する。
- --helpだけは元からある__main__のガードも通すため実CLIで呼ぶ。正常な本処理の出力内容や終了状態を、この入口の修正で緩めない。

## Change impact

引数の意味や保存処理を変える場合は、対応する正常対照と拒否対照を同じ実mainへ通す。取得・読了・remote実行の証明範囲を広げない。

## Audience-specific notes

### AI agents

- 修正前後で同じ対照を実行し、拒否だけでなく正常な書込も維持する。

### Human engineers

- 未対応の確認指定はエラーになる。各道具が説明する比較方法を使う。

### Auditors

- 合成対照の成功は、正式な読みや外部取得の実績ではない。remote操作は一度も実行しない。
