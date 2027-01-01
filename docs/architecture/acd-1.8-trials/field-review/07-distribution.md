# Must a vendor ship patches alongside a rebuilt binary?

ACD 1.4 → 1.8 trial · OSD 4 · Editorial reading only

Input `/permissions/distribution` = `true`

**Keep** · Test the adapted object file as the distributed item.

The vendor changes an allocator and ships the resulting executable. Section 4.2 of 1.4 names adaptations and object form together. Trial §2.2 likewise covers the form and the act of distributing the adaptation. Neither passage makes a separate patch a prerequisite.

Shipping an untouched tree with a patch is another route. Check actual source availability separately under OSD 2 even when the modified executable may be distributed.

## Evidence

- [1.4 §4.2](../../../../LICENSES/ACD-1.4.txt#L228-L232) · `adapt, translate, modify, create derivative and collective works from, publicly display, publicly perform, communicate to the public, publish, distribute, lend, rent, sell, and sublicense the Work and any adaptation of it, in source form, in object form, or in any other form, in any medium, and by any means now known or later devised.`
- [1.8 §2.2](../ACD-1.8-DRAFT.txt#L142-L144) · `Licence. The Dedicator grants You a licence to exercise all Covered Rights for any purpose, in any form (including source and object code), by any present or future means. The licence includes any Computational`
- [1.8 §2.2](../ACD-1.8-DRAFT.txt#L146-L149) · `reproduce, extract, re-utilise, adapt, modify, translate, arrange, prepare derivative and collective works of, perform, display, broadcast, communicate to the public, publish, distribute, lend, rent, sell, and sublicense the Work and any adaptation of it.`

OpenAI Codex (ChatGPT) · AI-generated · ACD-FIELDMAP18-07
