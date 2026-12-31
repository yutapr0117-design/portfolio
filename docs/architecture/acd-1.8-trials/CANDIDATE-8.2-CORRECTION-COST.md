# 1.8 §8.2 案　寄与の除外表示を訂正する費用だけを免責の外に置く

採決前の文案。[新規基準2・6](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

取込み時に除外表示を欠いたため、受け手が実際に配布した媒体の表示を差し替える場合がある。履行を命じるだけでは、先に支出した訂正費用の扱いが決まらない。

## 差分

[1.8 main L470](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L470) を基準とする。本文は +16 語で計 5265 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -468,5 +468,6 @@
        ANY LEGAL THEORY, FOR ANY LOSS OR DAMAGE ARISING OUT OF THIS DEDICATION
        OR THE USE OF THE WORK OR OF ANY RESULT, EVEN IF ADVISED OF ITS
-       POSSIBILITY. Section 8.2 does not limit:
+       POSSIBILITY. Section 8.2 does not limit reasonable costs of correcting a
+       failure to identify material under Section 10.4. Nor does it limit:

        (a)  liability for death or personal injury resulting from negligence, or
```

## 反例と採否

既に配った媒体のラベルを訂正する合理的費用と、同じ製品で期待していた利益を分ける。§10.4 の識別漏れに結び付く前者だけを新しい例外に置く。

**受け手と献呈者への影響**　責任範囲を変える政策案。小さな献呈者にも費用負担の可能性が増すので、金額の予測可能性を重視するなら見送る。受け手に訂正義務を課さず、請求権自体も作らない。

## 別の草案との照合

[#22414 L463](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L463) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5185 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L581–591](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L581-L591) · [#22414 L470–476](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L470-L476)

作成　OpenAI Codex（ChatGPT） · AI-generated
