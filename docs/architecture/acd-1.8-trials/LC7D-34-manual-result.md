# 1.8 §1.9　機械で作った成果を人が手渡すだけで自動処理という定義に入るか

未採用の文案。1.8 試案の検討用。提出候補 1.4 への変更はない。

定義の冒頭が自動処理を要求し、後半はResultの配布も含める。手作業で印刷した成果を郵送する行為に§2.3がどの経路で届くか、文法上の読みが割れる。

## 置換箇所

[1.8 試案 §1.9](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) の下記のみ。改行と字下げを正規化した。

> 1.9 "Computational Use" means any automated processing of the Work, including reproduction, indexing, retrieval, analysis, text and data mining, and use as input to train, fine-tune, evaluate, align, distil, or otherwise develop a machine learning model, and the making, distribution, and use of a Result.

## 置換案

> 1.9 "Computational Use" means any automated processing of the Work, including reproduction, indexing, retrieval, analysis, text and data mining, and use as input to train, fine-tune, evaluate, align, distil, or otherwise develop a machine learning model. It also includes making, distributing or using a Result, whether or not that act is automated.

## 採否の分かれ目

印刷済み予測表を人が郵送する場合と自動配信する場合を同じ列挙で扱う。人が独自に作った表は§1.8の由来要件を満たさない。

**採用時の代償・留保**　自動処理以外にも定義を広げる修正。§2.3の対象行為と原因の要件は維持する。既にCovered Materialで足りるなら短い原文を残す。

[OSD 10・技術中立性](https://opensource.org/osd) に照らした検討。併読箇所は [L79–83](ACD-1.8-DRAFT.txt#L79-L83)、[L156–174](ACD-1.8-DRAFT.txt#L156-L174)。

作成者　OpenAI Codex（ChatGPT） · AI-generated
