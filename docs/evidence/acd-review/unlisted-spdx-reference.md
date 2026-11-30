# How should an SPDX 2.3 inventory reference an unlisted ACD-1.4 text?

A producer applies frozen ACD-1.4 to a source file. An inventory generator recognises the text. The producer needs to identify it in an SPDX 2.3 document while the licence is unlisted.

Use a document-local identifier such as `LicenseRef-ACD-1.4` in the licence expression. Include a matching extracted-licence entry with the same identifier and the actual licence text. A scanner recognising a licence does not assign it a place on the SPDX License List.

Separately, check the producer’s application notice under §§16.1–16.2. Those provisions say which forms carry notice under ACD. Whether an identifier is a listed SPDX identifier is determined by the SPDX License List. Recording the two questions separately makes the inventory reproducible.

Sources

- [ACD-1.4 §§16.1–16.2](https://github.com/yutapr0117-design/portfolio/blob/c4b459e25824c71d67527f09c902e91b301543d4/LICENSES/ACD-1.4.txt#L634-L662)
- [SPDX 2.3.1 licence expressions](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/)
- [SPDX 2.3.1 other licensing information detected](https://spdx.github.io/spdx-spec/v2.3.1/other-licensing-information-detected/)
