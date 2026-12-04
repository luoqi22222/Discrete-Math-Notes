# Collatz orbits and the time needed to meet a smaller start

[中文版本](collatz-zh.md) · [Python checks](check_collatz.py) · [Contents](README.md)

The orbit of 51 meets the orbit of 19 at 58, before it drops below 51. Could a fixed number of steps on each orbit always reveal a meeting with some smaller start? **Section 3 constructs infinitely many exceptions for every proposed step bound.** Each of these orbits still drops below its starting value within twice that bound.

We use two maps on positive integers. For even $x$, both $C(x)$ and $T(x)$ equal $x/2$. For odd $x$,

$$
C(x)=3x+1,\qquad T(x)=\frac{3x+1}{2}.
$$

The compressed map $T$ combines an odd step with the forced halving that follows. Both maps give the same answer to the question of reaching 1. Write $T^0(x)=x$. The Collatz conjecture asks whether every positive integer reaches 1. That question remains open here.

<a name="descent"></a>

## 1. Descent and a hypothetical least counterexample

Suppose $N$ is the smallest positive integer whose orbit never reaches 1. Every smaller start reaches 1, so the orbit of $N$ must stay at or above $N$ and avoid every smaller start's orbit. Conversely, if every $N>1$ meets some smaller start's orbit, strong induction proves the conjecture. The two orbits may take different numbers of steps.

**Odd inputs.** The starts below 10 reach 1 by direct iteration. More generally, take any $N\ge10$ whose first $k$ compressed steps stay at or above $N$. If $s$ of the $k$ inputs are odd, multiplying the step ratios gives

$$
1\le\frac{T^k(N)}N\le\frac{(3+1/N)^s}{2^k}\le\frac{3.1^s}{2^k}.
$$

Since $3.1^3<2^5$, this forces $s>3k/5$. A least counterexample would satisfy the inequality for every $k\ge1$.

**Almost every start eventually descends.** The finite stopping-time theorem goes back to [Terras (1976)](https://doi.org/10.4064/aa-30-3-241-252) and [Everett (1977)](https://doi.org/10.1016/0001-8708%2877%2990087-1).

The parities of the first $k$ inputs correspond bijectively to residues modulo $2^k$. Indeed, starts differing by $2^j t$ agree in parity for the first $j$ inputs. After $h\le j$ steps their difference is $2^{j-h}3^u t$, where $u$ counts the odd inputs so far. For $t=1$, the difference at step $j$ is odd, so the two lifts of a residue modulo $2^j$ have opposite next parities. Induction from the empty word proves the bijection.

Thus a uniform residue has a binomial count of odd inputs with mean $k/2$ and variance $k/4$. Chebyshev's inequality bounds the fraction with $s>3k/5$ by $25/k$. For each fixed $k$, these residue classes and the finitely many small starts cover all starts that never descend. Their upper natural density is at most $25/k$ for every $k$, hence zero. This upper bound leaves open the possibility of exceptional starts.

<a name="meeting"></a>

## 2. Two ways to find a smaller start

For $0\le i\le m$, induction gives $T^i(2^m-1)=3^i2^{m-i}-1$. In particular, the first five compressed steps from 31 climb through $47,71,107,161,242$. A smaller orbit can provide information before descent.

All arrows in the next two displays are **ordinary** $C$ steps, with $k\ge0$.

$$
8k+3\to24k+10\to12k+5\to36k+16\to18k+8\to9k+4.
$$

The smaller start is exactly $k+1$ below the endpoint. For example, 27 reaches 31. This excludes the class $4\bmod 9$ from being a least counterexample.

$$
\begin{aligned}
16k+3&\to48k+10\to24k+5\to72k+16\to36k+8\to18k+4,\\
6k+1&\to18k+4.
\end{aligned}
$$

Here the starts meet above $16k+3$, excluding the class $3\bmod 16$. For $k=3$, 51 and 19 meet at 58. Every positive predecessor of 51 under repeated $C$ steps has the form $2^j\cdot51$, since multiples of 3 have only the even predecessor. Meeting downstream therefore adds something that searching for a smaller predecessor of 51 would miss.

<a name="bound"></a>

## 3. Why a fixed step bound fails

**Proposition.** For every integer $L\ge1$, infinitely many $N>1$ satisfy both

$$
T^i(N)\ne T^j(m)\quad(1\le m<N,\ 0\le i,j\le L),
\qquad T^{2L}(N)<N.
$$

**Construction.** Set $N=2^Lq-1$ and choose $q$ satisfying

$$
2^Lq\equiv1\pmod{3^L},\qquad 3^Lq\equiv1\pmod{2^L}.
$$

The Chinese remainder theorem gives a full residue class modulo $6^L$. The first congruence gives $3^L\mid N$. The first $L$ inputs are odd and $T^i(N)+1=(N+1)(3/2)^i$ for $0\le i\le L$. The second congruence permits $L$ consecutive halvings from $3^Lq-1$. Thus

$$
T^{2L}(N)=\frac{3^Lq-1}{2^L}<2^Lq-1
$$

for all sufficiently large $q$ in the class, since $3^L<4^L$. For $L=2$, $q=25$ gives $99\to149\to224\to112\to56$ under $T$.

**Excluding all earlier meetings.** Fix $0\le i\le L$. Start at $x=T^i(N)$ and take any legal sequence of at most $L$ reverse $T$ steps. It suffices to prove $x\ge N$ at every depth, since a meeting at times $i,j$ would give a reverse path of length $j$ to the other start.

Write $Y=x+1$ and initialize $Z=(3/2)^i$, so $Y=(N+1)Z$. When $x$ moves to $2x$ or to the integral odd predecessor $(2x-1)/3$, apply the corresponding map to both $Y$ and $Z$,

$$
u\mapsto 2u-1\qquad\text{or}\qquad u\mapsto 2u/3.
$$

The inequality $Y\ge(N+1)Z$ persists because $2(N+1)Z-1\ge(N+1)(2Z-1)$. It remains to show $Z\ge1$.

For the first $h\le i$ reverse steps, both maps send $u\ge1$ to at least $2u/3$. Induction gives $Z\ge(3/2)^{i-h}\ge1$. At a depth $i\le h\le L$, let $v$ count the uses of $u\mapsto2u/3$. Tracking the difference gives

$$
Y-Z=N\,2^{h-i}3^{i-v}.
$$

This is integral because $h\ge i$, $v\le L$ and $3^L\mid N$. As $Y$ is integral, so is $Z$ at every depth from $i$ onward. At depth $i$ it is positive, and both maps send positive integers to positive values. Integrality at each successive depth therefore keeps $Z\ge1$. We obtain $x=Y-1\ge N$, completing the proof.

<a name="suffix"></a>

## 4. Reaching every binary suffix

Reverse $T$ from all powers of 2, using $2y$ at every $y$ and also $(2y-1)/3$ when $y\equiv2\pmod3$. The resulting set consists exactly of the starts reaching 1. **Every residue class modulo $2^r$ contains infinitely many such starts**, for every $r\ge1$.

Choose a positive representative $a$ and write $b=T^r(a)$. If the first $r$ inputs include $s$ odd ones, the difference formula from Section 1 gives

$$
T^r(a+2^rt)=b+3^st\qquad(t\ge0).
$$

If $s=0$, the suffix consists of zeros and $2^{n+r}$ supplies infinitely many examples. Otherwise the first odd step yields 2 modulo 3, and all later steps preserve coprimality with 3. Hence $3\nmid b$.

The powers of 2 run through all units modulo $3^s$. Indeed, cubing $1+3^j d$ with $j\ge1$ and $3\nmid d$ increases the exponent of 3 in its difference from 1 by exactly one. Starting with $4-1=3$ gives $v_3(4^{3^j}-1)=j+1$. Euler's theorem then gives order $3^{s-1}$ for 4 modulo $3^s$, and order $2\cdot3^{s-1}$ for 2 since its order modulo 3 is even.

Choose successively larger $n$ with $2^n\equiv b\pmod{3^s}$ and $2^n\ge b$. Setting $t=(2^n-b)/3^s$ gives distinct starts with the desired suffix that reach $2^n$ after $r$ steps.

For example, $T^3(7+8t)=26+27t$. At $t=18$, this gives $151\to227\to341\to512$. The numbers 151 and 7 share their last three binary digits. To recover a particular $N<2^r$ from such a construction one would also need a representative in $[1,2^r)$. The argument leaves that size constraint open.

## Reproducing the examples

Run `python check_collatz.py` from the directory containing [the script](check_collatz.py) with Python 3.8 or later. It uses the standard library. The checks cover parity lengths 1–12, both families for $0\le k<1000$, three choices of $q$ for each $1\le L\le12$, and two witnesses for every binary suffix of lengths 1–8. Section 3 uses exhaustive reverse search for these examples and a separate forward search for $L\le3$.

For computational background see A.-S. Elsenhans, [Numerical verification of the Collatz conjecture for billion digit random numbers (2026)](https://doi.org/10.1007/s40993-026-00811-5).
