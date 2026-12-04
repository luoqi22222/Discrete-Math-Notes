# Six short proofs in number theory and combinatorics

[中文版](elementary-zh.md) · [Finite checks in Python](check_elementary.py) · [Contents](README.md)

The first four notes treat integer sequences. The last two examine what happens when an Egyptian fraction has a prescribed denominator or a union-closed family contains a small set. Each proof states the assumptions it uses. The linked sources identify earlier results and the questions that motivated the notes.

<a name="rounding"></a>

## 1. How far can Fibonacci rounding shift?

Let $F_0=0$, $F_1=1$, $F_{n+1}=F_n+F_{n-1}$ for $n\ge1$, and $\varphi=(1+\sqrt5)/2$.

**Claim.** The identity $F_n=\lfloor\varphi F_{n-1}+c\rfloor$ holds for every $n\ge3$ exactly when

$$
2-\varphi\le c<4-2\varphi.
$$

**Proof.** Put $e_n=F_n-\varphi F_{n-1}$. The recurrence and $\varphi^2=\varphi+1$ give $e_{n+1}=(1-\varphi)e_n$. Since $e_1=1$, we have $e_n=(1-\varphi)^{n-1}$. The signs alternate and the magnitudes decrease. For $n\ge3$ the maximum is $e_3=2-\varphi$ and the minimum is $e_4=3-2\varphi$.

The floor identity is equivalent to $e_n\le c<1+e_n$. Intersecting these intervals gives the claim. At the left endpoint equality is allowed. At the right endpoint the floor already overshoots at $n=4$. Ordinary rounding uses $c=1/2$ and lies in the interval.

See [OEIS A000045](https://oeis.org/A000045).

<a name="tiling"></a>

## 2. An exact count for a tiling

Let $A_n$ count vertices within graph distance $n$ of a type V2 vertex in the planar *kre* tiling, including the starting vertex. The recorded initial terms are $1,6,17,34,57,85,118$. We use the recurrence recorded in A301719 for $n\ge7$,

$$
A_n=2A_{n-1}-A_{n-2}+A_{n-5}-2A_{n-6}+A_{n-7}.
$$

**Claim.** For every integer $n\ge0$,

$$
A_n=1+\left\lfloor\frac{14n(n+1)}5\right\rfloor.
$$

**Proof from the recurrence.** Write $D_n=A_{n+5}-A_n$. Substituting $n+7$ into the recurrence gives $D_{n+2}-2D_{n+1}+D_n=0$. As $D_0=84$ and $D_1=112$, we get $D_n=28n+84$.

The expression inside the floor increases by exactly $28n+84$ when $n$ increases by five. This integer increment passes through the floor. The formula matches the first five terms, so induction in each residue class modulo five proves it. In particular $A_n\sim14n^2/5$.

For the tiling and its recurrence, see [OEIS A301718](https://oeis.org/A301718), [OEIS A301719](https://oeis.org/A301719) and [Shutov and Maleev, *Coordination sequences of 2-uniform graphs*](https://doi.org/10.1515/zkri-2020-0002).

<a name="partitions"></a>

## 3. When does a difference of partition lengths equal n − 2?

For $n\ge1$, sum the lengths of all partitions into equal positive parts and subtract the sum of the lengths of all partitions into consecutive positive parts. Denote the result by $a_n$. Count each partition once, including the one-part partition in both sums. For $n=10$ the sums are 18 and 5, giving $a_{10}=13$.

**Claim.** We have $a_n=n-2$ exactly for odd primes and products $n=pq$ of odd primes satisfying $p\le q<2p$. The primes may coincide. For instance, $15=3\cdot5$ qualifies, whereas $21=3\cdot7$ fails the upper bound.

**Proof.** The lengths available for equal parts are the divisors of $n$. A run of length $\ell$ starting at $s$ satisfies $2n=\ell(2s+\ell-1)$. Its two factors have opposite parity and the second is larger. For every odd divisor $d$ of $n$, sort $d$ and $2n/d$ as $\ell<v$. Then $s=(v-\ell+1)/2$ is a positive integer. This gives a bijection and hence

$$
a_n=\sum_{d\mid n}d-\sum_{\substack{d\mid n\\d\text{ odd}}}\min(d,2n/d).
$$

For even $n$ the unpaired divisor $n$ contributes $n$ and all other net contributions are nonnegative. Also $a_1=0$. For odd $n\ge3$ the divisor $n$ contributes $n-2$. Equality holds precisely when every proper divisor satisfies $d^2\le2n$.

Let $p$ be the smallest prime factor. The largest proper divisor is $q=n/p$, so the condition reduces to $q\le2p$, or $q<2p$ by parity. If $q=1$ then $n$ is prime. Otherwise $q$ is prime too, since a composite $q$ would satisfy $q\ge p^2>2p$. Both stated forms satisfy the divisor condition, proving sufficiency.

**Connection with A082664.** For odd $n\ge3$, a run whose length divides $n$ has odd length $d$, and it exists exactly when $d^2<2n$. Thus A082647 counts precisely the divisors below this threshold. The divisor $n$ exceeds it and equality at the threshold is impossible by parity. Having exactly one excluded divisor is the defining condition of A082664. At $n=1$ it fails directly. This proves the observation in A284475 concerning the odd terms of A082664.

See [A284475](https://oeis.org/A284475), [A082647](https://oeis.org/A082647), [A082664](https://oeis.org/A082664) and the earlier interpretation of the consecutive-parts sum in [A204217](https://oeis.org/A204217).

<a name="matrices"></a>

## 4. The shortest recurrence for a column of A261781

Fix $k\ge1$. Let $T(n,k)$ count matrices with $k$ labelled rows, an ordered sequence of columns, nonnegative integer entries and total sum $n$. Each row and column has a positive sum. A column records the multiplicities in a weakly increasing word over the $k$ letters, and its sum is the corresponding part of a composition.

**Claim.** The least order of an eventual homogeneous linear recurrence with constant coefficients in $n$ is $k(k+1)/2$.

**Proof.** Allow zero rows temporarily. With $j$ rows a nonzero column has generating function $(1-x)^{-j}-1$. Summing over all sequences of columns, including the empty one, gives $C_j(x)=(1-x)^j/(2(1-x)^j-1)$. Inclusion-exclusion on the missing rows gives

$$
F_k(x)=\sum_{n\ge0}T(n,k)x^n=\sum_{j=0}^k(-1)^{k-j}\binom{k}{j} C_j(x).
$$

Here $C_0=1$. For $j\ge1$, every zero $z$ of $D_j(x)=2(1-x)^j-1$ satisfies $|1-z|=2^{-1/j}$. These radii are distinct for different $j$. Each zero is simple and the numerator there is $1/2$. Exactly one summand has a pole there, with nonzero coefficient. The reduced denominator is therefore $\prod_{j=1}^k D_j(x)$ of degree $1+\cdots+k$.

Multiplying by this denominator leaves a polynomial, so its coefficients give the eventual recurrence. Conversely, every eventual recurrence gives a polynomial multiplier with constant term 1 that clears the denominator. Its degree is at least that of the reduced denominator.

**Additional corollary for this edition.** For fixed $k$, the unique pole of smallest modulus is $r=1-2^{-1/k}$. Indeed, $|z|\ge1-|1-z|$, with equality at the nearest positive real point of each circle. Only the $j=k$ term contributes at $r$, and $D_k'(r)=-k2^{1/k}$. Its principal part is $c(k)/(1-x/r)$, so partial fractions give

$$
T(n,k)\sim c(k)d(k)^n,\qquad
c(k)=\frac{1}{2k(2^{1/k}-1)},\qquad d(k)=\frac{1}{1-2^{-1/k}}.
$$

Expanding $1/(1-e^{-u})=1/u+1/2+O(u)$ at $u=(\log 2)/k$ yields $d(k)=k/\log 2+1/2+O(1/k)$. Hence $d(k+1)-d(k)\to1/\log 2$.

Equation (31) and Proposition 25 give the generating function and a recurrence of the displayed order. The pole argument establishes minimality and the growth formulas. See [Munarini, Poneti and Rinaldi, *Matrix Compositions*, p. 16](https://www.maths.tcd.ie/EMIS/journals/JIS/VOL12/Rinaldi/rinaldi.pdf#page=16) and [OEIS A261781](https://oeis.org/A261781).

<a name="fractions"></a>

## 5. Three unit fractions with the constraint z = xy

For $n\ge2$, seek positive integers $x,y$ satisfying

$$
\frac4n=\frac1x+\frac1y+\frac1{xy}.
$$

**Classification.** Every even $n$ and every $n\equiv3\pmod4$ works. For $n\equiv1\pmod4$, a solution exists exactly when $n$ or $n+4$ has a prime factor congruent to $3$ modulo $4$.

**Proof.** Clearing denominators and completing the product gives

$$
(4x-n)(4y-n)=n(n+4).
$$

Both factors are positive because the original sum exceeds each summand. Conversely, for positive factors $uv=n(n+4)$ with $u\equiv v\equiv-n\pmod4$, take $x=(u+n)/4$ and $y=(v+n)/4$.

For $n=2h$, take $x=h$ and $y=h+1$. For $n\equiv3\pmod4$, choose $u=1$ and $v=n(n+4)$. For $n\equiv1\pmod4$, both factors must be $3$ modulo $4$. Such a factor has a prime divisor of that residue, which divides $n$ or $n+4$. Conversely, taking that prime for $u$ forces the complementary factor $v$ to be $3$ modulo $4$ as their product is $1$ modulo $4$.

At $n=13$ the restricted equation fails since 13 and 17 are primes congruent to 1 modulo 4. The unrestricted Erdős–Straus equation still has $4/13=1/4+1/26+1/52$. See the [2024 Spanish Informatics Olympiad problem](https://olimpiada-informatica.org/sites/default/files/OIE_2024_Clasificatorio_1_Enunciado_6.pdf).

<a name="union-closed"></a>

## 6. A pair inside a union-closed family

Let $\mathcal F$ be a finite family of distinct finite sets closed under binary unions. Call an element frequent if it belongs to at least half the members.

**The pair case.** If $P=\{a,b\}$ is a member, then $a$ or $b$ is frequent. Let $u,v,w$ count members containing zero, one and two elements of $P$, respectively. The map $S\mapsto S\cup P$ injects the first group into the third, since removing $P$ recovers $S$. Thus $w\ge u$. The two frequencies sum to $v+2w\ge u+v+w=|\mathcal F|$. The same injection for a singleton proves that its element is frequent.

**The boundary at three elements.** The following is a relabelling of the published 19-set example. Let $P=\{a,b,c\}$ and $Q=\{x,y,z,w\}$ be disjoint. Include $R\cup S$ for every choice in the table.

| Outer part $R$ | Allowed inner parts $S$ | Count |
|---|---|---:|
| $\varnothing$ | $\varnothing,P$ | 2 |
| $Q\setminus\{x\}$ | $\varnothing,\{a\},P$ | 3 |
| $Q\setminus\{y\}$ | $\varnothing,\{b\},P$ | 3 |
| $Q\setminus\{z\}$ | $\varnothing,\{c\},P$ | 3 |
| $Q$ | all subsets of $P$ | 8 |

Each row is closed under unions. Two distinct middle rows give outer part $Q$, where every inner part is allowed. The first row keeps the other inner part or replaces it by $P$, and the last row always gives outer part $Q$. This proves closure. The member $P$ has three elements of frequency $1+4+4=9$ each. Meanwhile $w$ belongs to 17 members. This refutes the stronger requirement that a frequent element belong to a specified triple. The family itself satisfies Frankl’s condition.

For the pair theorem, its history and the example, see [van der Hout and Roos (2026), Sections 3–4 and Figure 1](https://pure.tudelft.nl/ws/portalfiles/portal/282508754/JANO2026-1-2.pdf#page=4).
