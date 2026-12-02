# Applying ACD to one directory

Consider a hypothetical distribution containing an author's own parser in `parser/` and a third-party dependency in `vendor/`. The author wants to apply ACD-1.4 only to the parser. A scope notice could read:

> ACD-1.4 applies to the files in parser/. The third-party files in vendor/ retain their existing licences.

A reviewer can check the named paths against the actual release tree and inspect the dependency's notice independently. The notice identifies the material under §16.2. Section 2.7 limits what the author can grant in incorporated material. A copied third-party file inside `parser/` still needs its own rights analysis.

[ACD-1.4 text](../ACD-1.4.txt)
