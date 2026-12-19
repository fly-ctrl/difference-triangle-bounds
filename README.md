# Difference triangle bounds

Two mathematical notes with certificates and verifiers · [v1.0.0 · 19 December 2026](https://github.com/fly-ctrl/difference-triangle-bounds/releases/tag/v1.0.0)

**Project Organizer and Repository Maintainer** · [fly-ctrl](https://github.com/fly-ctrl)

In an $(n,k)$ difference triangle set, each of $n$ rulers has $k+1$ increasing integer marks starting at zero. Every positive difference on any ruler must be unique across the family. Its **scope** is the largest final mark. Write $m(n,k)$ for the smallest possible scope.

| Paper | Result | Reproduction |
|---|---|---|
| [Ten upper bounds for difference triangle sets](finite/paper.pdf) · 4 pages | Ten entries in [Shehadeh, Kingsford and Kschischang, Table 1](https://doi.org/10.1002/jcd.22009) decrease by one to three. All 128 rulers are printed. | [Certificates](finite/rulers/) · [Verifier](finite/verify.py) · [Guide](finite/README.md) |
| [Optimal scopes at odd orders with five marks](odd/paper.pdf) · 2 pages | For $n=(5^j-1)/4$ with $j$ positive and odd, $m(n,4)=10n+1$. Examples include $m(31,4)=311$ and $m(781,4)=7811$. | [31 rulers](odd/n31.txt) · [Generator and verifier](odd/verify.py) · [Guide](odd/README.md) |

The first paper proves upper bounds. The second proves optimality for the indicated odd orders by construction and parity. The [comparison table](RECORDS.md) links every finite claim to its certificate and identifies the published results used for comparison.

## Verify both papers

Run this command from the top of the extracted archive or repository with Python 3.9 or later.

```sh
python3 -B verify.py
```

The default check uses the Python standard library and works offline. It checks the [file digests](SHA256SUMS), runs each verifier in a separate process, compares its output with the supplied transcript, and recomputes every entry in the finite comparison by direct subtraction. A failure gives a nonzero exit status. The last line on success is `PASS both notes`.

To see the actual numbers for one paper, run `python3 -B finite/verify.py` or `python3 -B odd/verify.py`. To print the 31-ruler construction, run `python3 -B odd/verify.py 3`. The general odd-order theorem is proved by induction in the paper. The verifier checks the fixed input and the first five steps.

## Optional typesetting check

Both papers include Typst source. The finite paper uses a Python script for its printed appendix. With the Python packages `typst==0.14.2`, `reportlab==4.4.9` and `pypdf==6.21.4` installed, run `python3 -B verify.py --rebuild-pdfs` to rebuild both PDFs in a temporary directory and compare their bytes. Exact typesetting can depend on fonts and platform. The ordinary mathematical checks do not import these packages.

## Provenance and citations

GPT-6.3 Astra Persistent in OpenAI Codex carried out most of the research. A human set the brief and resource limits, selected the results and specified the publication boundaries. The checkers were written independently of the discovery programs. No independent human review is claimed.

[Contributions, dates and verification limits](DISCLOSURE.md) · [Literature and record comparison](RECORDS.md) · [Suggested citations](CITATION.md) · [Release notes](RELEASE_NOTES.md)

## Licenses

The verification and typesetting code uses MIT, the papers and documentation use CC BY 4.0, and the original integer constructions and mathematical certificates use CC0 1.0. These terms apply only to rights that can lawfully be granted or waived. No copyright is asserted in purely AI-generated material. See [licenses by file](LICENSE.md).
