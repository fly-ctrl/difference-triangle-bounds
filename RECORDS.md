# Comparison with published results

Last checked on 19 December 2026 at 01:40 UTC. We use $n$ for the number of rulers and $k+1$ for the number of marks per ruler. All rulers start at zero. The positive differences within rulers are distinct across the entire family. The least possible maximum final mark is $m(n,k)$.

## Ten finite constructions

The **reference** is the upper bound in Table 1 of [Shehadeh, Kingsford and Kschischang, J. Combin. Des. 34 (2026), 37–50](https://doi.org/10.1002/jcd.22009), also [Table I on page 3 of arXiv:2502.19517v2](https://arxiv.org/pdf/2502.19517v2#page=3). No smaller or equal public upper bound than the corresponding construction below was located in this check. The precise claim is a reduction in each of those ten table entries. Optimality and global priority are open to further evidence.

Each row is a separate construction. $M$ is its maximum final mark, $S$ the sum of its final marks, and the saving equals the reference minus $M$. The differences column counts distinct positive differences in that row's family.

| $n$ | $k$ | Marks | Reference | $M$ | Saving | $S$ | Differences | Certificate |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10 | 5 | 6 | 163 | 161 | 2 | 1520 | 150 | [data](finite/rulers/n10-k5.txt) |
| 11 | 5 | 6 | 180 | 178 | 2 | 1848 | 165 | [data](finite/rulers/n11-k5.txt) |
| 12 | 5 | 6 | 196 | 194 | 2 | 2196 | 180 | [data](finite/rulers/n12-k5.txt) |
| 13 | 5 | 6 | 213 | 211 | 2 | 2587 | 195 | [data](finite/rulers/n13-k5.txt) |
| 14 | 5 | 6 | 230 | 228 | 2 | 3010 | 210 | [data](finite/rulers/n14-k5.txt) |
| 15 | 5 | 6 | 249 | 246 | 3 | 3480 | 225 | [data](finite/rulers/n15-k5.txt) |
| 12 | 6 | 7 | 298 | 297 | 1 | 3432 | 252 | [data](finite/rulers/n12-k6.txt) |
| 14 | 6 | 7 | 351 | 349 | 2 | 4704 | 294 | [data](finite/rulers/n14-k6.txt) |
| 15 | 6 | 7 | 373 | 372 | 1 | 5370 | 315 | [data](finite/rulers/n15-k6.txt) |
| 12 | 7 | 8 | 430 | 429 | 1 | 5016 | 336 | [data](finite/rulers/n12-k7.txt) |

The related six-mark results of [Pau Garcia-Milà, 15 December 2026](https://doi.org/10.5281/zenodo.25249402) give $m(7,5)=109$, $m(8,5)=124$ and $m(9,5)\le143$. Those three parameters are outside the table. The [finite note](finite/paper.pdf) cites the related outer-mark decompositions, including [Yuhao Liu's six-ruler analysis](https://doi.org/10.5281/zenodo.22079671). The contribution claimed here is the set of ten explicit witnesses.

## Optimal scopes at odd orders with five marks

For $j\ge1$ and $n=(5^j-1)/4$, the [second note](odd/paper.pdf) constructs scope $10n+1$ with one omitted distance, $5n+1$. For odd $j$, parity proves $m(n,4)=10n+1$. The examples $m(31,4)=311$ and $m(781,4)=7811$ come from $j=3,5$. The claim at $n=1$ is classical. The construction also works for even exponents, without a claim of optimality there. The total length $9n^2+2n$ is a property of the construction.

The following comparisons distinguish the orders and the objectives.

- [Shehadeh, Kschischang, Sukmadji and Kingsford, §VI-D](https://arxiv.org/abs/2312.13415v5) discuss the two objectives and the five-mark lower bounds. [Liu, Feng, Wang and Zhang, §6.2](https://arxiv.org/abs/2510.20446) provide background on centered difference matrices.
- [Tyler Satchel Orden, version 9, §8](https://doi.org/10.5281/zenodo.25180008) describes the status of orders beyond 30 and the decomposition used in the proof. The revised manuscript is dated 14 December 2026.
- [Craig Vander Galien, version 1.7, including the earlier data](https://doi.org/10.5281/zenodo.25180047) and [Matthew Ayers](https://aixiv.online/abs/2612.04427) give results at smaller orders. [Pau Garcia-Milà](https://doi.org/10.5281/zenodo.25168208) attains the scope bound throughout $5\le n\le30$.
- [Ayers' simultaneous-minima theorem](https://aixiv.online/abs/2612.04734) gives exact equality for both objectives at $10\cdot41^a61^b$ and an asymptotic result for all orders. Those exact orders are even. The odd-exponent result here is a finite equality at each specified odd order.

## Limits of the comparison

A targeted update checked the cited records, recent Zenodo and DataCite entries, aiXiv papers, public GitHub repository descriptions and web results for the relevant ruler counts, numbers of marks and five-mark families. It located no matching odd-order theorem or matching or stronger construction at the ten finite parameters. Indexing delays, different terminology and unpublished work can affect this assessment. The proofs use the supplied integers and the stated induction, independently of this literature comparison.
