# Research contributions and verification limits

## Contribution statement

**Project Organizer and Repository Maintainer** · [fly-ctrl](https://github.com/fly-ctrl)

GPT-6.3 Astra Persistent, used through OpenAI Codex, carried out most of the mathematical research. It developed the ten constructions and the signed-gap recursion, supplied the mathematical arguments and produced the certificates. Codex wrote the verification programs and drafted the two notes.

The human project organizer set the research brief and resource limits, selected these two results for release preparation and specified the disclosure and publication boundaries. No human derivation of the constructions or independent human verification of the proofs is claimed.

## Model and dates

- **Research configuration.** The client recorded model `gpt-6.3-astra` with effort `persistent` at the start of the research and on resumption. “GPT-6.3 Astra Persistent” describes that configuration. This documents the model setting for the original research. It does not establish a particular internal model build or routing decision.
- **Research period.** 13–14 December 2026, UTC. The first recorded checks of the 31-ruler example and the six-mark witnesses are dated 13 December. The seven- and eight-mark witnesses have successful checks dated 14 December.
- **Manuscript edition.** 18 December 2026, UTC. The dates in the papers identify the manuscript edition and establish no public priority.
- **Literature comparison.** Updated on 19 December 2026 at 01:40 UTC.

## What the checks establish

The verification programs were implemented separately from the original discovery programs. The evidence can be checked offline from the supplied integers. Computational independence here concerns the implementation. The work has not been independently certified by another research group, formally verified in a proof assistant or peer reviewed.

1. The finite verifier represents each distance as a sum of consecutive gaps. The top-level check also computes positive differences by direct subtraction and compares the results with the [published-bound table](RECORDS.md). Each family is checked separately. These are upper bounds.
2. The five-mark verifier checks all ten column pairs of the fixed matrix, the explicit 31-ruler certificate, and the signed multiset identities and resulting difference profiles for exponents 1 through 5. The induction and parity argument in the paper establish the statement for all positive odd exponents.
3. The reference values are transcribed from the cited publications. The programs check consistency with the stated values. Assessing the completeness of a literature search requires reading the sources. File hashes identify the bytes tested.

The supplied materials contain proof inputs and checkers. Repeating the original search, accessing model sessions or using an AI service is unnecessary.
