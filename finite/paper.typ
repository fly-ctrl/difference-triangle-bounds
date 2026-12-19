#import "style.typ": *
#show: note.with("Ten upper bounds for difference triangle sets", "Finite constructions")
#set text(size:12pt)
#set par(leading:0.59em,spacing:0.9em)
#set table(inset:(x:5pt,y:5.5pt))
#abstract[Ten explicit families of six-, seven- and eight-mark rulers reduce the corresponding scope bounds in Table 1 of Shehadeh, Kingsford and Kschischang \[1\] by one to three units. The largest reduction is from 249 to 246 for fifteen six-mark rulers. Every coordinate is listed in the appendix.]

= 1. Scope bounds

An $(n,k)$ difference triangle set consists of $n$ integer rulers with marks $0=x_0 < x_1 < dots.c < x_k$. All $n binom(k+1,2)$ positive within-ruler differences must be distinct over the entire family. Its _scope_ $M$ is the largest $x_k$, and its total length $S$ is the sum of the $x_k$. Write $m(n,k)$ for the least possible scope.

*Proposition.* In each row of Table 1 there is an $(n,k)$ difference triangle set of scope $M$ and total length $S$. In particular $m(n,k) <= M$ in each case.

#caption[*Table 1.* The column headed SKK is the reported upper bound in \[1\]. The last two columns count distinct positive distances and unused integers in $[1,M]$.]
#align(center)[
#table(columns:(0.66fr,0.66fr,1fr,1fr,1fr,1.1fr,1.22fr,1.15fr),
  top, [$n$],[$k$],[SKK],[$M$],[Saving],[$S$],[Distinct],[Unused],mid,
  [10],[5],[163],[*161*],[2],[1520],[150],[11],
  [11],[5],[180],[*178*],[2],[1848],[165],[13],
  [12],[5],[196],[*194*],[2],[2196],[180],[14],
  [13],[5],[213],[*211*],[2],[2587],[195],[16],
  [14],[5],[230],[*228*],[2],[3010],[210],[18],
  [15],[5],[249],[*246*],[3],[3480],[225],[21],mid,
  [12],[6],[298],[*297*],[1],[3432],[252],[45],
  [14],[6],[351],[*349*],[2],[4704],[294],[55],
  [15],[6],[373],[*372*],[1],[5370],[315],[57],mid,
  [12],[7],[430],[*429*],[1],[5016],[336],[93],top)]
*Proof.* For each panel in the appendix, start with an empty set $D$. Check the number of rows, their initial zeros, their widths and their strict increase. For every row insert $x_j-x_i$ in $D$ for every $0 <= i < j <= k$. Taking the maximum and sum of the final marks gives $M$ and $S$ in Table 1. Counting the elements of $D$ gives the column headed Distinct, equal in every case to $n binom(k+1,2)$. No two insertions can therefore coincide. #h(1fr) $square$

#v(4pt)
*Example.* The first row of panel $(10,5)$ is $(0,16,54,77,141,161)$. Its fifteen distances in increasing order are
$ 16,20,23,38,54,61,64,77,84,87,107,125,141,145,161. $
The other nine rows supply another 135 distinct distances. Over the whole panel, the eleven unused distances are
$ 50,70,71,83,88,105,106,113,117,118,121. $

*Scope of the claim.* The ten bounds need not be optimal. The comparison excludes $n=7,8,9$ for $k=5$, where Garcia-Milà \[2\] gives scopes 109, 124 and 143, respectively.

#pagebreak()
= 2. Four fixed marks in every row

Write the first two and last two marks as $0,a,d-b,d$. The six distances between these marks split into
$ G = {a,b}, quad T = {d-a-b,d-a,d-b,d}. $
All ten panels have the same property. Across each panel the sets $G$ partition $[1,2n]$, and the sets $T$ partition $[M-4n+1,M]$. This explains the sums in Table 1. Adding the four entries of $T$ gives $4d-2(a+b)$, whence
$ 4S = sum_(i=M-4n+1)^M i + 2 sum_(i=1)^(2n) i = 4n(M-n+1). $

For each of the $k-3$ interior marks $u$ between $a$ and $d-b$, the four distances to these fixed marks are $u,u-a,d-b-u,d-u$. The remaining distances are all pairwise differences among interior marks, taken positively. Thus a row with two, three or four interior marks requires respectively 9, 15 or 22 further distances. To complete the rows, we fixed some initial choices, regenerated the available tuples for the remaining rows and selected mutually disjoint distance sets. The coordinates alone prove existence.

Orden \[3, Problem 8.4\] asks about extending a five-mark decomposition. Liu \[4, p. 6\] isolates the same four long distances for six marks. Garcia-Milà \[2, §4\] also uses four fixed marks and two interior marks. The numerical contribution here is the ten complete families.

= 3. Reproduction

Run `python3 verify.py` in the companion directory. The verifier forms sums of consecutive gaps, recording each distance in a single dictionary per family. It checks the two interval partitions as well as the proposition. The file `expected.txt` gives every missing distance. For a direct check using only a transcribed list `R` of rows and the values `n, k, M, S` from Table 1, the following Python function suffices.

#block(fill:rgb("#f0f5f5"),width:100%, inset:9pt)[
```python
def valid(R, n, k, M, S):
    if len(R) != n or any(len(r) != k+1 or r[0] != 0 or
            sorted(set(r)) != r for r in R):
        return False
    D = {y-x for r in R for x in r for y in r if x < y}
    return (len(D) == n*k*(k+1)//2 and max(D) == M
            and sum(r[-1] for r in R) == S)
```
]

= References
#ref[\[1\] M. Shehadeh, W. Kingsford and F. R. Kschischang. New Difference Triangle Sets by a Field-Programmable Gate Array-Based Search Technique. _J. Combin. Des._ *34* (2026), 37-50. #link("https://doi.org/10.1002/jcd.22009")[doi:10.1002/jcd.22009]. See also #link("https://arxiv.org/pdf/2502.19517#page=3")[arXiv:2502.19517, Table I].]
#ref[\[2\] P. Garcia-Milà. Optimal (7,5) and (8,5) difference triangle sets. Version 1.0, 15 December 2026. #link("https://doi.org/10.5281/zenodo.25249402")[doi:10.5281/zenodo.25249402].]
#ref[\[3\] T. S. Orden. A structured search for $(n,4)$ difference triangle sets, and optimal sets for $16 <= n <= 22$ and $n=24$. Version 9, 14 December 2026. #link("https://doi.org/10.5281/zenodo.25180008")[doi:10.5281/zenodo.25180008].]
#ref[\[4\] Y. Liu. A Computer-Assisted Lower Bound and an Explicit Scope-95 Witness for $m(6,5)$. 24 August 2026. #link("https://doi.org/10.5281/zenodo.22079671")[doi:10.5281/zenodo.22079671].]
#disclosure[GPT-6.3 Astra Persistent in Codex constructed these families. Codex wrote the verifier and drafted this note. A human set the research brief and selected the result. No independent human review is claimed.]
