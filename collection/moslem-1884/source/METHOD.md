# Moslem source preparation

The [source locators](../reference/source-locators.json) identify the native plate images. The patent plate was rendered at its native 2,560 × 3,300 pixels with pdftoppm. The source rows retain the registered boxes and transcriptions and the tracing manifest records the chosen impressions.

The patent contains thirteen descending alternate sorts. Central and Boston leaf 95 supplies the extended capital K. The two OpenType stylistic sets expose the alternates without assigning invented codepoints. The [extended sorts proof](../specimens/extended-sorts.png) shows both sets with their default forms.

From the collection root, with Potrace 1.16 on PATH, reproduce the CFF master with `PYTHONPATH=scripts python collection/moslem-1884/source/derive.py OUTPUT.otf`. The regular collection build uses the imported editable TTX master.
