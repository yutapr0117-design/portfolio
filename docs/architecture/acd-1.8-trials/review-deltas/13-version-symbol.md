# OSD 4 · 関数名に残る原作者名とリリース保証の表示を分ける

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 4 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L95-L99)

互換性のため変更できない公開シンボルに人名が含まれる。変更後も古い名前が残ることだけで、原作者が改変版を保証したと読めば実質的に改名を要求する。

## Test case

Keep the historical entry point Ada_parse_v1 after replacing its implementation. Ship the complete modified tree. No claim about Ada reviewing the replacement accompanies it.

**1.4**  Modification is permitted. The test in §11.3 concerns a false representation. Keeping a callable symbol is evidence of an interface, with no automatic inference about who approved the build.

**1.8 trial**  Section 6.2 leaves name rights outside the grant. Ask what the symbol conveys in context before applying the specific exceptions in §6.3. Do not assume a function name is itself a retained notice.

**Countercheck**  Add a false banner saying Ada certified this build. The representation changes while the symbol and executable stay identical. Removing the banner need not break the interface.

**再読の条件**　呼出規約を維持した改変版と、本人が検証したと偽る配布ページを別々に評価する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) | `modify` | `5f758734dafdbc01` |
| [1.4 §11.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L511-L517) | `endorsed` | `08b3d20501a0582d` |
| [1.4 §12.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L557-L560) | `false attribution` | `d1d55594d1b8e3a3` |
| [1.8 §6.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385) | `personal name` | `37f0014f171d1fb3` |
| [1.8 §6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) | `false representation` | `18e17a343b9bf99e` |
| [1.8 §2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) | `modify` | `d1a9d05d5cdeebdb` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
