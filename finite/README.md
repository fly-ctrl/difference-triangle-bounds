# Ten upper bounds for difference triangle sets

The proposition and all 128 rulers appear in [the note](paper.pdf). The comparison is to Table 1 of [Shehadeh, Kingsford and Kschischang](https://doi.org/10.1002/jcd.22009), also [Table I of their preprint](https://arxiv.org/pdf/2502.19517#page=3). No optimality or priority is asserted.

## Check the constructions

With Python 3.9 or newer, run the following from this directory.

```sh
python3 -B verify.py
```

The verifier reads only the ten local text files under `rulers/`. It uses exact integers and no third-party packages. A nonzero exit indicates failure. Successful output ends with `PASS: 10 constructions`. Compare with [the full transcript](expected.txt), including all unused distances. Reproduction consists of checking the witnesses. No discovery search is needed.

A file `nN-kK.txt` starts with the row count N. Each later line is one ruler of K+1 strictly increasing decimal integers, starting at zero. The checker fixes the parameters in code, counts all contiguous sums of gaps, and rejects collisions both within and between rows. It checks the actual maximum, the sum of the final marks, and the two outer distance intervals. The displayed Python function in the note is a shorter alternative for integer row lists.

## Files

- `paper.pdf` contains the complete mathematical note.
- `paper.typ` and `style.typ` typeset the first two pages. For the printable appendix and combined PDF, run `python3 appendix.py` with the optional Python packages `typst` (0.14.2), `reportlab` and `pypdf`. They are unnecessary for checking the mathematics.
- `SHA256SUMS` identifies the files in this edition. It can be checked with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`. Hashes check file identity only.

## Research contributions

GPT-6.3 Astra Persistent in OpenAI Codex carried out most of this research on 13–14 December 2026 (UTC). Codex wrote the checks and drafted the note. A human set the brief and limits, selected the result and specified publication boundaries. No independent human review is claimed.

**Project Organizer and Repository Maintainer** · [fly-ctrl](https://github.com/fly-ctrl) · [Licenses for the paper, code and data](../LICENSE.md)
