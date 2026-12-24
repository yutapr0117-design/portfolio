# ACD 1.7　試案の参照行一覧

AX 503〜1,024番の補足資料　｜　[採決前の試案（PR #17454）](https://github.com/yutapr0117-design/portfolio/pull/17454)

ZIP内の522組のうち464組で、比較に使った原句と変更後の句がどちらも試案と完全には一致しません。該当する42案について、比較時に読み直す行を示します。既存の提案を確認するための資料です。追加の起票は不要です。

## 読み方

例として、AX401-134では左の401で適用範囲を、右の134で翻訳時の氏名省略を確認します。各リンクは試案の同じコミットに固定しています。対象の組数は左右で重なるため、合算できません。

## 左の番号で確認する適用範囲

| 案 | 論点 | 試案の該当行 | 確認すること | 該当組数 |
|---:|---|---|---|---:|
| 401 | 媒体を変えた複製 | [§1.2　28〜30行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L28-L30) | 文字の一致を確かめ、読取りで誤りが生じた例は改変の検討へ分ける。 | 16 |
| 601 | 単体で取り出した関数 | [§1.2　28〜30行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L28-L30) | 切り出す前後の関数本体を突き合わせ、外側の新しいコードを除く。 | 16 |
| 102 | 共同制作の範囲 | [§1.3　34〜35行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L34-L35) | 作者ごとに対象一覧を作り、共同配布物の中にXがある事実とは別に扱う。 | 16 |
| 803 | 連名公開の独立性 | [§1.3　35〜37行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L35-L37) | 丙の欄を隠し、甲単独の根拠から復元できる範囲を記録する。 | 16 |
| 115 | 投稿先の公開範囲 | [§1.11　93〜95行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L93-L95) | 招待した人への実際の提供と、募集の告知だけがある状態を分ける。 | 17 |
| 116 | 手続だけの投稿規定 | [§1.11　100〜102行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L100-L102) | 手続の規定を外した版でも、代わりの利用条件が残るかを見る。 | 16 |
| 206 | 取込みの意図 | [§1.11　91〜94行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L91-L94) | 受領側の後日の行動を伏せ、甲が送った時点の依頼文だけで意図を照合する。 | 16 |
| 217 | 投稿先の選択 | [§1.11　99〜102行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L99-L102) | サイト内の区画と投稿内容の対応を特定し、他の区画だけにある条件を切り離す。 | 16 |
| 306 | 事前の特許表示 | [§1.11　95〜98行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L95-L98) | 送信確定前に実際に表示した文と送信後の受領証を時刻順に並べる。 | 16 |
| 414 | 初参加者の招待 | [§1.11　93〜96行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L93-L96) | 投稿者の過去の参加歴と、招待客が対象を入手できたかを別欄にする。 | 16 |
| 691 | 番号だけの通知 | [§10.1　497〜499行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L497-L499) | 適用日の最新版を推測せず、実際に記された識別子か名称と版の組を探す。 | 16 |
| 187 | 非公開の投稿経路 | [§10.2　517〜518行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L517-L518) | 一般公開の時刻を伏せ、送信記録と守秘義務の有無を先に確認する。 | 16 |
| 190 | 別ファイルの指定 | [§10.2　528〜532行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L528-L532) | 対象の特定に成功した例と、何も特定しない例を別に試す。 | 16 |
| 489 | 複合ファイルの境界 | [§10.2　530〜535行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L530-L535) | 移動の前後で印の内側にある行を書き出し、Xとの共通部分を確認する。 | 16 |
| 491 | 識別子の大小文字 | [§10.2　543行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L543) | 版番号を一桁変えた例も用意し、大小文字の差と同じ扱いをしない。 | 16 |
| 693 | 本文なしの配布 | [§10.2　518〜520行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L518-L520) | 通知でXと版を特定できることを先に固定し、同梱物の有無だけを替える。 | 16 |
| 884 | 全文欠落と通知欠落 | [§10.2　518〜520行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L518-L520) | 全文を省いた例から通知だけをさらに外し、二段階のどこで根拠を失うか調べる。 | 17 |
| 887 | 区間指定と無指定 | [§10.2　529〜532行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L529-L532) | 無指定のときの範囲と、印が指す区間とを別々に図示する。 | 17 |
| 194 | 投稿記録の不適用表明 | [§10.4　552〜555行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L552-L555) | 声明を公表した時刻と投稿への結び付きを確認し、後付けの記述は除く。 | 17 |
| 203 | 他人の通知の転送 | [§10.4　549〜552行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L549-L552) | 元の通知の名義を残し、送信者名から元の権利者との関係を補わない。 | 16 |
| 308 | 一部留保の波及 | [§10.4　555〜558行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L555-L558) | 声明の対象者を固定し、留保した項目以外だけを甲から得られるとの読みも試す。 | 16 |

## 右の番号で確認する効果

| 案 | 論点 | 試案の該当行 | 確認すること | 該当組数 |
|---:|---|---|---|---:|
| 623 | 未知の形式での改変 | [§2.2　135〜139行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L135-L139) | 同じ変換を旧式機器で行う。機器の世代だけで結果が変われば手段を限定した句を探す。 | 16 |
| 128 | 受領前の直接許諾 | [§2.4　180〜183行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L180-L183) | 甲の適用、配布者の消滅、乙の受領を時系列に置く。承諾を要する場合には§4.2も読む。 | 16 |
| 823 | 対象権利の復活 | [§2.4　178〜180行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L178-L180) | 当初の対象に含まれた権利を一つ選ぶ。対象外の権利まで同時に復活させる読みを除く。 | 17 |
| 130 | 間接取得者への不行使 | [§2.5　207〜209行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L207-L209) | 同じ現物を直接取得に切り替えてから、乙が新たに製造した二台目と比べる。 | 16 |
| 132 | 不当利得の請求 | [§2.5　218〜224行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L218-L224) | 請求の保有者と支配者を固定する。別に合意した役務代金に切り替えて§5.4(c)を確認する。 | 16 |
| 134 | 翻訳時の氏名省略 | [§2.6　230〜234行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L230-L234) | 翻訳だけ、氏名省略だけ、両方の三通りを比べ、二つを同時に行うことが条件になっていないかを見る。 | 16 |
| 136 | 第三者の留保信号 | [§3.1　246〜249行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L246-L249) | 信号の文言を固定して設置者を入れ替える。運営者が別途持つ権利の判断は切り離す。 | 16 |
| 137 | 撤回できない留保 | [§3.1　249〜251行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L249-L251) | 二つの信号のうち一つだけを撤回できるとする。残った信号への依拠と、撤回できない事実を別々に記録する。 | 16 |
| 139 | 後から認められた権利 | [§3.2　256〜258行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L256-L258) | 同じ権利について判断の時期だけをずらす。権利の存在を保証する文を補わずに読めるかを試す。 | 16 |
| 646 | 通知を省いたバイナリ | [§4.2　268〜270行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L268-L270) | 変更履歴と通知を一つずつ戻す。再掲の要否とソースの入手経路を混ぜない。 | 17 |
| 647 | 承諾が必要な場合 | [§4.2　270〜273行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L270-L273) | 乙がまだ返答していない場面と、異なる条件を提案した場面を比較する。申込みの存続と成立を分ける。 | 17 |
| 648 | 行為による承諾 | [§4.2　272〜273行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L272-L273) | 通知の到達だけを変える。承諾になり得ることを当然の契約成立に置き換えていないかを見る。 | 16 |
| 651 | 商用の大規模処理 | [§4.2　278〜280行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L278-L280) | 小規模の商用処理を中間例にして、目的の変更と処理量の変更を分ける。 | 17 |
| 653 | 同梱ソフトの独自条件 | [§4.3　283〜286行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L283-L286) | 別ソフトを取り除いた後でもXについて同じ許可に戻れるかを試す。配布者が自分で与える部分を明示する。 | 17 |
| 654 | 強い引用依頼 | [§4.4　288〜290行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L288-L290) | 依頼を命令形に書き換え、別の許諾や合意は追加しない。希望から義務を作る読みを調べる。 | 17 |
| 148 | 登録画面の利用条件 | [§5.1　294〜298行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L294-L298) | 登録の対象を別サービスへのログインに切り替える。手元の写しの利用にも登録が要るかを聞く。 | 16 |
| 159 | 別素材に残る複製 | [§5.6　349〜352行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L349-L352) | 取り出した部分に隣接する別素材を一行足す。どこまでがXの複製かを先に確定する。 | 17 |
| 168 | 後日の制限 | [§7.1　394〜397行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L394-L397) | 告知を外して沈黙だけの期間を調べる。次に告知を戻し、同じ写しについて結果を比較する。 | 16 |
| 172 | 管財人による停止要求 | [§7.3　420〜422行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L420-L422) | 手続開始時と管財人の要求後を比較する。終了しないまま一時停止する読みも個別に調べる。 | 16 |
| 174 | 特許出願の移転 | [§7.5　433〜436行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L433-L436) | 同じ出願で将来成立し得る請求項を一つ仮定し、§2.5(b)に届く場合と届かない場合を比較する。 | 16 |
| 177 | 公開停止後の利用 | [§8.1　452〜455行](https://github.com/yutapr0117-design/portfolio/blob/792a5b558937f91c8cf951661db3dc95b5edb97d/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L452-L455) | 保存済みの写しを使う場合と新たに配布を求める場合で、§7.1と§8.1の役割を区別する。 | 16 |

参照先は採決前の試案です。行の対応は文言を再検討するための手掛かりで、法的効果の同一性やOSIの承認を示しません。

AI-generated by OpenAI Codex.
