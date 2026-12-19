# Difference triangle bounds · Two notes with complete certificates

This edition contains two mathematical notes, complete integer evidence, editable sources and offline verification programs.

**Ten upper bounds for difference triangle sets.** The ten constructions reduce the corresponding scope entries in [Shehadeh, Kingsford and Kschischang, Table 1](https://doi.org/10.1002/jcd.22009) by one to three units. The largest saving is from 249 to 246 for fifteen six-mark rulers. The note prints all 128 rulers. These are upper bounds, with no claim of global priority.

**Optimal scopes at odd orders with five marks.** For every positive odd integer $j$, put $n=(5^j-1)/4$. The construction proves $m(n,4)=10n+1$. In particular, 31 rulers attain scope 311 and 781 rulers attain scope 7811. The note includes the induction, the parity lower bound and all 31 rulers of the first nontrivial odd example.

## Reproduce

Download `difference-triangle-bounds-v1.0.0.zip` and its matching `.sha256` file. Check the ZIP with `shasum -a 256 -c difference-triangle-bounds-v1.0.0.zip.sha256` or `sha256sum -c difference-triangle-bounds-v1.0.0.zip.sha256`. Extract the archive and run `python3 -B verify.py` from its top directory. Python 3.9 or newer suffices. No external library, network connection, search or proof assistant is required. A successful run ends with `PASS both notes`. The root `SHA256SUMS` covers the papers, source, documentation, certificates, checkers and both per-note manifests.

## Research contributions

**Project Organizer and Repository Maintainer** · [fly-ctrl](https://github.com/fly-ctrl)

GPT-6.3 Astra Persistent in OpenAI Codex carried out most of the mathematical research. Codex also prepared the notes and verification code. A human set the brief and the resource limits, selected the results for release preparation and defined the publication boundaries. No independent human review is claimed.

The manuscripts are dated 18 December 2026. The literature comparison was updated on 19 December 2026. See `RECORDS.md` for the comparison and its limits, `DISCLOSURE.md` for the contributions and verification scope, and `CITATION.md` for suggested references.

## Licenses

MIT covers code, CC BY 4.0 covers papers and documentation, and CC0 1.0 covers original integer constructions and mathematical certificates. These terms apply only to rights that can lawfully be granted or waived. No copyright is asserted in purely AI-generated material. See [the license guide](https://github.com/fly-ctrl/difference-triangle-bounds/blob/v1.0.0/LICENSE.md).
