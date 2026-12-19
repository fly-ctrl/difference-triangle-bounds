# Optimal scopes at odd orders with five marks

[The two-page proof](paper.pdf) gives the induction for every positive exponent. It includes all 31 rulers at exponent 3. The statement about optimal scope applies to odd exponents. It gives no minimum-total-length assertion.

## Verification

Run the following from this directory with standard Python 3.9 or newer.

```sh
python3 -B verify.py
```

The checker first tests the supplied [31 rulers](n31.txt) against the claimed scope 311, total length 8711 and sole omitted distance 156. It checks the ten column pairs of the offset matrix, the three signed multisets, the entire positive difference profile at levels 1 through 5, and equality of the generated and supplied level-3 rows up to permutation. Compare [expected.txt](expected.txt). Exit status zero means all checks passed.

For example, `python3 -B verify.py 3` prints the construction in generator order. The integer argument may be 1 through 5. The first line is the number of rulers. Each remaining line gives five marks from zero upwards. The argument limit controls output size only. The proof, independent of the size of the finite checks, uses the same five-row input at every step.

No third-party code, network access or search is needed for verification. The optional editable source is `paper.typ`, with `style.typ` and `n31.txt` alongside it. It was typeset using the Python package `typst` 0.14.2 (PDF creator string `Typst 0.14.0`). `SHA256SUMS` records file identity.

## Research contributions

GPT-6.3 Astra Persistent in OpenAI Codex carried out most of this research on 13–14 December 2026 (UTC). Codex wrote the checks and drafted the note. A human set the brief and limits, selected the result and specified publication boundaries. No independent human review is claimed.

**Project Organizer and Repository Maintainer** · [fly-ctrl](https://github.com/fly-ctrl) · [Licenses for the paper, code and data](../LICENSE.md)
