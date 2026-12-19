#import "style.typ": *
#show: note.with("Optimal scopes at odd orders with five marks", "Odd orders")
#set text(size:12pt)
#set par(leading:0.58em,spacing:0.88em)
#abstract[For $n=(5^j-1)/4$, a signed-gap recursion gives $n$ five-mark rulers using every distance in $[1,10n+1]$ except $5n+1$, once each. When $j$ is odd the scope is minimum. In particular $m(31,4)=311$ and $m(781,4)=7811$.]

= 1. Two missing entries before translation

An $(n,4)$ difference triangle set consists of $n$ rulers, each with five strictly increasing integer marks starting at zero. The $10n$ positive within-ruler differences must be globally distinct. Let $m(n,4)$ denote the least possible largest final mark. Counting gives a lower bound of $10n$. For odd $n$ the sum $1+dots.c+10n=5n(10n+1)$ is odd, whereas each ruler $(0,u,v,w,d)$ contributes $4d+2w-2u$. Thus $m(n,4) >= 10n+1$ for odd $n$ \[1, 2\].

*Theorem.* For every integer $j >= 1$, the family described in the abstract exists and has total length $9n^2+2n$. For odd $j$, its scope is optimal.

*Proof.* Work first with lists of gaps $(a,p,q,b)$, permitting signed $p,q$. Following the split into six and four distances in \[2\], keep three separate multisets per row,
$ G={a,b}, quad Y={p,p+a,q,q+b}, quad T=p+q+{0,a,b,a+b}. $
Here a scalar added to a set translates all its entries. For $n$ rows put $I_n=[-2n,2n] inter ZZ$. Require the three aggregate multisets, in order, to equal
$ [1,2n] inter ZZ, quad I_n without {n}, quad I_n without {2n}, $
with multiplicity one in each list. This holds for the empty family at $n=0$.

*Step.* Take $N=5n+1$. For each old row, multiply the four gaps by five and add the four successive column differences of each row of the following offset matrix, obtaining five rows. Append just one extra row $(1,5n-2,5n,2)$ to the whole family.
$ D=mat(0,-2,-2,-1,0; 0,-1,0,-2,-2; 0,0,2,2,1; 0,1,-1,1,-1; 0,2,1,0,2). $

For every pair of columns the difference runs once through $[-2,2]$, as direct subtraction verifies. This is the centered difference-matrix property \[3\]. Each listed entry is a consecutive sum of gaps, so each old value $z$ fills the block $[5z-2,5z+2]$. Consecutive blocks meet without overlap or gaps. The expanded $G$ fills $[3,2N]$. The other two lists fill $I_N$ except for the blocks centered at $5n$ and $10n$, respectively.

The extra row supplies $1,2$ in $G$, the offsets $thin {-2,-1,0,2}$ about $5n$ in $Y$, and $thin {-2,-1,0,1}$ about $10n$ in $T$. The surviving holes are $N$ and $2N$. This proves the recurrence.

For example, the first step starts with no rows. Its appended tuple $(1,-2,0,2)$ has $Y={-2,-1,0,2}$ and $T={-2,-1,0,1}$. The two missing values are 1 and 2.

#pagebreak()
= 2. Translation and the order 31

After $j$ steps, $n=(5^j-1)/4$. Add $H=4n+1$ to both interior gaps of every row. They become positive since both belonged to $I_n$. Use zero and the four successive partial sums as the marks. The three lists are now exactly the ten distances per row, distributed as
$ [1,2n], quad [2n+1,6n+1] without {5n+1}, quad [6n+2,10n+2] without {10n+2}. $
Indeed, $G$ is fixed, $Y$ shifts by $H$, and $T$ by $2H$. All intervals here contain integers only. This proves the scope and leave claims. The first two lists sum to twice the total length $S$, since each translated row contributes each of its four gaps twice when the six entries are expanded. Hence
$ 2S = (6n+1)(6n+2)/2 - (5n+1) = 18n^2 + 4n. $
Finally $n=1+5+dots.c+5^(j-1)$ has the parity of $j$. For odd $j$ the bound is attained. #h(1fr) $square$

#v(6pt)
#caption[*The third step.* Each row below is a ruler. The two panels form one family. The 310 distances omit only 156 in $[1,311]$, and $S=8711$.]
#let rows = read("n31.txt").trim().split("\n").slice(1)
#let panel(lines) = {
  set text(size:10.9pt)
  table(columns:(1fr,1fr,1fr,1fr,1fr),inset:(y:2.75pt),top,
    ..lines.map(s =>s.split(" ")).flatten(),top)
}
#grid(columns:(1fr,1fr),gutter:25pt,panel(rows.slice(0,16)),panel(rows.slice(16)))

#v(4pt)
Garcia-Milà \[4\] attains the scope bound for $5 <= n <= 30$. Orden \[2, §8\] discusses the range beyond 30. The perfect families of Ayers \[5\] at $10 dot 41^a dot 61^b$ attain both finite bounds at even orders. Here the assertion for odd orders concerns scope. The total length exceeds the integer lower bound $ceil(9n^2+3n/2)$ by $(n-1)/2$ for odd $n$.

#v(5pt)
= References
#ref[\[1\] M. Shehadeh, F. R. Kschischang, A. Y. Sukmadji and W. Kingsford. Higher-Order Staircase Codes. _IEEE Trans. Inform. Theory_ *71* (2025), §VI-D. #link("https://arxiv.org/abs/2312.13415")[arXiv:2312.13415].]
#ref[\[2\] T. S. Orden. A structured search for $(n,4)$ difference triangle sets, and optimal sets for $16 <= n <= 22$ and $n=24$. Version 9 (2026). #link("https://doi.org/10.5281/zenodo.25180008")[doi:10.5281/zenodo.25180008].]
#ref[\[3\] H. Liu, T. Feng, X. Wang and M. Zhang. Perfect difference families, perfect systems of difference sets and their applications. §6.2. #link("https://arxiv.org/abs/2510.20446")[arXiv:2510.20446].]
#ref[\[4\] P. Garcia-Milà. Five marks and one missing distance (2026). #link("https://doi.org/10.5281/zenodo.25168208")[doi:10.5281/zenodo.25168208].]
#ref[\[5\] M. Ayers. Simultaneous minima for five-mark difference triangle sets (2026). #link("https://aixiv.online/abs/2612.04734")[aiXiv:2612.04734].]
#disclosure[GPT-6.3 Astra Persistent in Codex developed the recursion and proof. Codex wrote the verifier and drafted this note. A human set the research brief and selected the result. No independent human review is claimed.]
