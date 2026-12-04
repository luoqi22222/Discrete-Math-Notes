# Two stopping rules for diagonal lattice paths

[中文版本](paths-zh.md) · [Python checks](check_paths.py) · [Contents](README.md)

Start with $n$ labelled counters, each equal to $n\ge1$. At each step select a nonempty subset of positive counters and decrease each by one. The order of the steps matters. Count paths until **all counters reach zero** for $A_n$, or until **any counter first reaches zero** for $B_n$.

When two counters are present, the first zero forces the rest of the path. With three counters, the state $(0,1,1)$ has three completions. This explains the first discrepancy in the table.

| $n$ | $A_n$ | $B_n$ |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 13 | 13 |
| 3 | 16,081 | 5,419 |
| 4 | 5,552,351,121 | 328,504,401 |

**Prior work.** OEIS credits Vaclav Kotesovec with the asymptotic forms and Vladeta Jovovic with a finite sum for the first-zero count. Le Duy Phuc gave a unified treatment and the exact constant for the first-zero case in 2026. Here $A_n$ denotes A262810 and $B_n$ denotes A263160. [A262810](https://oeis.org/A262810) · [A263160](https://oeis.org/A263160) · [Preprint](https://doi.org/10.5281/zenodo.24520339) · [Author's source](https://github.com/leduyphuc1702/oeis-a263160-asymptotics/blob/main/paper.tex)

<a name="formulas"></a>

## 1. The two leading terms

Write $\lambda=\ln 2$. The notation $\sim$ means that the ratio tends to one as $n\to\infty$.

$$
A_n\sim \frac{\sqrt{\pi}}{\lambda}e^{-1/12-\lambda^2/24}
\frac{n^{n^2-n/2+1}}{2^n\pi^{n/2}\lambda^{n^2}}.
$$

$$
B_n\sim \frac{2\sqrt{2\pi}}{\lambda}e^{5/12-\lambda^2/24}
\frac{n^{n^2-3n/2+1}}{\pi^{n/2}\lambda^{n(n-1)}}.
$$

The second prefactor is approximately $10.753662835613$. Taking logarithms gives $\ln(B_n)/n^2=\ln n-\ln\lambda+o(1)$, hence $B_n^{1/n^2}/n\to 1/\ln 2$.

<a name="counting"></a>

## 2. Inserting empty steps

Place the $k$ steps of a path in their original order in $t$ slots, leaving the others empty. Assign each placement weight $2^{-t-1}$. The weights for each path sum to one because

$$
\sum_{t\ge k}\binom{t}{k}2^{-t-1}
=\frac12\left.\frac{z^k}{(1-z)^{k+1}}\right|_{z=1/2}=1.
$$

To reach the origin, each counter independently chooses exactly $n$ slots. In an interior prefix, every counter is positive at the end, so each chooses at most $n-1$ slots. Write $I_n$ for the number of interior prefixes, including the empty one. Then

$$
A_n=\frac12\sum_{t\ge0}2^{-t}\binom{t}{n}^n,\qquad
I_n=\frac12\sum_{t\ge0}2^{-t}\left(\sum_{j=0}^{n-1}\binom{t}{j}\right)^n.
$$

For the first-zero rule, prefixes form a finite rooted tree. Each interior node has $2^n-1$ children. Counting edges by parents and by non-root vertices gives $(2^n-1)I_n=I_n+B_n-1$, so

$$
B_n=1+(2^n-2)I_n.
$$

<a name="estimate"></a>

## 3. A common estimate

For $m=n$ or $m=n-1$ and $n\ge2$, put $M=nm$, $u=t-(m-1)/2$, $u_0=M/\lambda$ and define

$$
S_{n,m}=\frac12\sum_{t\ge0}2^{-t}\binom{t}{m}^n.
$$

**Location of the mass.** On $u>0$ the function $f(u)=e^{-\lambda u}u^M$ increases up to $u_0$ and decreases thereafter. Its integral on the positive half-line is $M!/\lambda^{M+1}$. Comparing rectangles on the two monotone pieces shows that a sum over the positive points of any shifted unit grid differs from the integral by at most $2f(u_0)$. By Stirling's formula this is a relative error of $O(M^{-1/2})$.

Let $\eta=n^{-1/4}$ and define the central interval by $|u/u_0-1|\le\eta$. With $w=u/u_0$,

$$
\ln\frac{f(u)}{f(u_0)}=M(\ln w-w+1).
$$

At $w=1\pm\eta$ this is at most $-cn^{3/2}$ for some $c>0$. At either endpoint the derivative $\lambda(1/w-1)$ of $\ln f$ has magnitude at least $\lambda\eta/2$. By concavity the tails are bounded by geometric sums with ratio $e^{-\lambda\eta/2}$. Their combined mass is $O(\eta^{-1}e^{-cn^{3/2}}f(u_0))$. The bound still holds with a different $c$ if we halve the interval width.

**The falling factorial.** Write its factors as $u+\delta$, where $\delta=(m-1)/2-j$ for $0\le j<m$. Odd moments vanish and $\sum\delta^2=m(m^2-1)/12$. In the central interval $u$ is of order $n^2$, so $|\delta/u|=O(1/n)$. Taylor expansion gives uniformly

$$
n\ln\left(\frac{m!\binom{t}{m}}{u^m}\right)
=-\frac{nm(m^2-1)}{24u^2}
+O\left(\frac{nm^5}{u^4}\right)
=-\frac{\lambda^2}{24}+o(1).
$$

For $t\ge m$, the arithmetic–geometric mean inequality gives $m!\binom{t}{m}\le u^m$. Terms with $t<m$ vanish. The central interval lies inside $t\ge m$ for large $n$. Combining the tail estimate and $2^{-t}=2^{-(m-1)/2}e^{-\lambda u}$ yields

$$
S_{n,m}\sim\frac{2^{-(m-1)/2}}{2(m!)^n}
e^{-\lambda^2/24}\frac{M!}{\lambda^{M+1}}.
$$

<a name="constants"></a>

## 4. Recovering the constants

**All zero.** Set $m=n$ in the estimate for $A_n=S_{n,n}$ and use

$$
j!=\sqrt{2\pi j}(j/e)^j\exp\left(\frac1{12j}+O(j^{-3})\right).
$$

The correction in $(n!)^n$ is $e^{1/12+o(1)}$, while that in $(n^2)!$ tends to one. Collecting powers gives the first expression in Section 1.

**First zero.** Put $m=n-1$ and $H_m(t)=\sum_{j=0}^m\binom{t}{j}$. In the central interval the penultimate term divided by the last is $m/(t-m+1)=O(n^{-1})$. Earlier ratios are smaller, so a geometric bound gives

$$
\frac{H_m(t)}{\binom{t}{m}}=1+\frac{m}{t-m+1}+O(n^{-2}).
$$

Since $nm/(t-m+1)\to\lambda$ uniformly, this ratio raised to the power $n$ tends to $e^\lambda=2$. For the tails, insert the factors $\binom{m}{m-j}\ge1$ and apply Vandermonde's identity to get $H_m(t)\le\binom{t+m}{m}$. The previous bound now uses $e^{\lambda m}f(u+m)$ in place of $f(u)$. For large $n$, the shift $m=O(n)$ is less than $u_0\eta/2$. Outside the original interval the shifted points therefore lie outside the narrower interval. The exponential tail bound absorbs $e^{\lambda m}$, giving $I_n\sim 2S_{n,n-1}$.

Dividing the two estimates gives

$$
\frac{S_{n,n-1}}{S_{n,n}}\sim
\sqrt2\,\lambda^n n^n\frac{(n^2-n)!}{(n^2)!}
\sim\sqrt{2e}\left(\frac{\lambda}{n}\right)^n.
$$

The last step follows from $\sum_{j=0}^{n-1}\ln(1-j/n^2)=-1/2+O(1/n)$. Now $B_n\sim 2^{n+1}S_{n,n-1}$ gives the second formula in Section 1.

<a name="computation"></a>

## 5. Exact computation by finite differences

Suppose $G(t)$ counts schedules in $t$ slots, allowing empty slots. If $g_k$ counts paths of length $k$, then $G(t)=\sum_k\binom{t}{k}g_k$. Binomial inversion gives

$$
g_k=\Delta^kG(0)=\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}G(j).
$$

For $A_n$ take $G(t)=\binom{t}{n}^n$ and sum $g_k$ through $k=n^2$. For $I_n$ take $G(t)=H_{n-1}(t)^n$ and sum through $k=n(n-1)$. Each step consumes at least one unit, proving both cutoffs.

The program compares the difference method against direct enumeration of moves for $1\le n\le5$. It also divides each exact count by the corresponding leading term. The ratios below illustrate convergence. Section 3 supplies the estimates used in the proof. [Python verification code](check_paths.py)

| $n$ | $A_n$ / leading term | $B_n$ / leading term |
|---:|---:|---:|
| 4 | 1.00540253 | 0.88415855 |
| 8 | 1.00134767 | 1.00772534 |
| 12 | 1.00059873 | 1.01142263 |
| 16 | 1.00033674 | 1.00936477 |
| 20 | 1.00021550 | 1.00771223 |
| 24 | 1.00014965 | 1.00653090 |
