## 899. ACD 1.7 英文再構成 899 —— §2.4の直接許諾の文を分割して短縮する

- 前 *"Each person holds these licences directly from the Dedicator, whoever supplied Covered Material, from when the Dedicator applies this Dedication, even without prior receipt or action by that person."* → 後 *"Each person holds both licences directly from the Dedicator from when the Dedicator applies this Dedication, regardless of supplier. Neither prior receipt nor action is required."*

比較元は [1.6 草案 §2.4](https://github.com/yutapr0117-design/portfolio/blob/20b0eb260f41d41cc865d9392277c5e0a9c8df29/LICENSES/ACD-1.6-DRAFT.txt)。

### 判断を分ける場面

試作008の反例2件（再配布者が消滅しても直接の許諾を主張できる／後で追加されたファイルに遡って許諾があったとは扱わない）は改善形でそのまま成り立つ。§1.12の素材別時点の規律は後形でも変わらない。

**見送りの条件**　試作形をそのまま採るが、根拠をLH-31の引用更新に依拠しない形に置く（Q-001のLH-111の扱いと同じ）。根拠は草案内部の構造（§2.4が§2.2・§2.3の両許諾の条件を定める条であること）とする。「regardless of supplier」の漠然さは弱点として残し、供給者がCovered Material以外の供給者まで含む読みで結論が変わるなら戻すことを見送り条件とする。

**台帳の扱い**　根拠は次の範囲に置く。草案内部の文面対照に依拠する。外部の法的主張はしない。

語数：対象文29語→対象2文26語（−3語、本ランで数え直し）。公式測定器の実走は送信時に確定番号ファイルで行う。

~~~sh
python3 -I .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/899-direct-entitlement-muse.md --version 1.6 --select 899
~~~

本案は ChatGPT（Codex名義）の試作008の材料を基に、一次資料で裏を取り直し、弱点を直した改善形である。未採用の比較案。人・法律家による起草やOSIの判断を示さない。

作成者: Muse
