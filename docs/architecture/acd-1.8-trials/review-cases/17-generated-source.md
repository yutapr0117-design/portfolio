# OSD 2｜生成したCだけが公開され編集元の文法が欠ける場合を検証する

**反映先案**　ACD-1.4 の OSD 2 反論表と、その根拠欄。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[反論表の該当行](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L148-L148) ・ [O97](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.objection-map.md#L130-L130)

編集は文法ファイルで行い、リリースには生成Cと実行形式だけを入れる。Cをコンパイルできることと、実際に変更する形式を入手できることが混同される。

## 英文案

For a generated parser, identify what maintainers edit to change a production. Trace the release tag to the grammar, the generator invocation and the generated file. If maintainers edit the generated C directly, explain that workflow. Compiling the C alone does not establish that the preferred editing form was supplied.

## 反例と判定

同じCを含む二つのリリースで、文法から再生成する運用とCを直接変更する運用を区別する。前者で文法の公開場所がなければ、入手の実証は保留する。

**残る限界**　生成器の全依存関係や完全再現ビルドをACDの義務としない。実配布の証拠にはその版の経路が要る。

## 照合する字句

[1.4 §1.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L79-L82) ・ [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L226-L232) ・ [1.4 §10.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L475-L478)

- 1.4 §1.3 `including source code, object code`
- 1.4 §4.2 `in source form, in object form`
- 1.4 §10.2 `make source available`

OpenAI Codex (ChatGPT) · AI-generated
