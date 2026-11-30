# How many clauses and internal reference occurrences are there?

A reviewer sees the number 82 attached to ACD-1.0. To determine what it counts, run the repository’s existing measurement script against the frozen texts. From the repository root:

```sh
python3 .github/scripts/measure_section4c.py 1.0
python3 .github/scripts/measure_section4c.py 1.4
```

| Frozen version | Numbered clauses | Detected reference occurrences | Distinct target clauses | Missing targets |
|---|---:|---:|---:|---:|
| ACD-1.0 | 82 | 57 | 30 | 0 |
| ACD-1.4 | 80 | 83 | 34 | 0 |

The script parses numbered clauses and separately matches section references. Repeated references to the same clause increase the occurrence count but not the number of distinct targets. A zero missing-target count shows that detected targets exist. It cannot establish that each citation points to the rule the drafter meant.

Sources

- [Measurement and matching code](https://github.com/yutapr0117-design/portfolio/blob/c4b459e25824c71d67527f09c902e91b301543d4/.github/scripts/measure_section4c.py#L70-L106)
- [Frozen ACD-1.0](https://github.com/yutapr0117-design/portfolio/blob/c4b459e25824c71d67527f09c902e91b301543d4/LICENSES/ACD-1.0.txt#L30-L41)
- [ACD-1.4 operative terms](https://github.com/yutapr0117-design/portfolio/blob/c4b459e25824c71d67527f09c902e91b301543d4/LICENSES/ACD-1.4.txt#L60-L78)
