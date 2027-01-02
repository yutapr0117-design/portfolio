# ACD-1.8 trial LENS41-140: Rust crateのfeature flag・build script・optional dependencyによる構成差を検証する

**状態:** 未採択のパッケージエコシステム検証。法的レビュー前。本文変更なし。
**作成:** OpenAI Codex (ChatGPT) · AI-generated

## 1. 問い

Cargo feature・build script・target-specific dependencyでcrate構成が変わるとき、公開ソースのライセンス表示と実際のビルド成果物の依存範囲が一致しているか。

## 2. 関係条項

§1.2, §1.3, §1.8, §4.3

パッケージ管理システムの単位・メタデータの単位と、Work・権利者・通知の適用単位が一致するとは限らない。

## 3. 試験シナリオ

ACD対象のRust crateがoptional dependencyとplatform-specific featureを持ち、利用者ごとに異なるコード・バイナリが生成される。

## 4. 検証手順

1. Cargo.toml、Cargo.lock、feature graph、build.rs、target cfg、生成コード、最終バイナリを構成別に記録する。
2. 実際に公開・インストールされるアーカイブを調べる。
3. ソース・生成物・依存物・メタデータを別々に記録し、ビルド構成差を確認する。
4. 自動スキャン結果と実ファイルの目視確認を区別する。

## 5. 対応案

- **A:** 本文を維持し、パッケージメタデータ・通知の配布手順で対応する。
- **B:** エコシステム固有の非規範的な実装例を追加する。
- **C:** 規範上の意味が不明確と確認された場合のみ条文改訂を検討する。

## 6. 受入条件

crateのルートLICENSEだけで、全optional dependency・生成物・target固有依存まで同じ扱いと推定しない。

## 7. 逆側のリスク

全feature組合せを常に検査する要件にすると、組合せ爆発により確認コストが非現実的になる。

## 8. 証拠・記録

ソース、manifest、lockfile、ビルド設定、出力アーカイブ、依存物一覧、通知、各ファイルの出所、未確認事項を保存する。

## 9. 限界

この資料は各言語パッケージの法的互換性・全ビルド構成の権利を保証しない。1.7ゲート、1.4提出対象、適用版は変更しない。
