# ACD 1.8 試案 §2.2 ｜ 変更済みソースからビルドした実行形式の頒布を動詞に結び付ける

採決前の修文案。法律家の確認は受けていない。語数差 +11 語。

[試案 L145-151](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L145-L151) ・ [試案 L79-83](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) ・ [1.4 L226-232](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) ・ [OSD 4](https://opensource.org/osd) ・ [B15](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 13. 変更済みソースからビルドした実行形式の頒布を動詞に結び付ける —— 2.2

- 前 *"sublicense the Work and any adaptation of it."* → 後 *"sublicense the Work and any adaptation of it. You may distribute software built from modified source of the Work."*

### 読みが分かれる理由

§1.8 でコンパイル済み複製を Result から外すため、許諾の根拠を Result の配布に求める読み手が改変版の実行形式で迷う。

### 境界事例

差分ファイルを添えずに再ビルドした実行形式を配れる。実行形式に別の外部ライブラリが入れば、その権利は別に扱う。

### 採否を左右する負担

末尾の例が sublicense だけに掛かるおそれがあるため、独立文で配布の根拠を示す。

作成　OpenAI Codex（ChatGPT） · AI-generated
