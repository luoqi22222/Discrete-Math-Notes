# Discrete Math Notes · 离散数学笔记

These bilingual notes cover eight problems in number theory and combinatorics and a study of when Collatz orbits meet. Each section links to a Python program for checking examples.

这里收录八道数论与组合数学题，以及一组关于冰雹轨道相遇的阶段性结果。每组笔记都有中英文推导和可在本地运行的核验程序。

| Topic · 专题 | Read in English | 中文阅读 | Python |
|---|---|---|---|
| Six short proofs · 六道短证明 | [Number theory and combinatorics](elementary-en.md) | [数列、分数与集合](elementary-zh.md) | [Check examples](check_elementary.py) |
| Two stopping rules · 两种终止规则 | [Diagonal lattice paths](paths-en.md) | [高维格路径](paths-zh.md) | [Compare counts](check_paths.py) |
| Collatz orbits · 冰雹轨道 | [Meeting a smaller start](collatz-en.md) | [和较小起点相遇](collatz-zh.md) | [Check orbits](check_collatz.py) |

## Where to start

- **Partition lengths, §3.** When does the difference between two sums of partition lengths equal $n-2$? The allowed inputs are the odd primes and the products $pq$ of odd primes with $p\le q<2p$. The primes may coincide. [Proof and examples](elementary-en.md#partitions) · [OEIS A284475](https://oeis.org/A284475)
- **Matrix compositions, §4.** For fixed $k$, the shortest eventual homogeneous linear recurrence with constant coefficients has order $k(k+1)/2$. The proof locates every pole of the generating function. A corollary computes the growth rate of each column. [Proof and corollary](elementary-en.md#matrices) · [OEIS A261781](https://oeis.org/A261781)
- **Lattice paths, §§1–5.** From $(3,3,3)$ there are 16,081 paths to the origin and 5,419 paths that stop at the first zero. A shared estimate recovers the known asymptotic constants. [Derivation and computation](paths-en.md#formulas)
- **Collatz orbits, §3.** For every integer $L\ge1$, infinitely many starts avoid every smaller orbit within the first $L$ steps of both trajectories, yet fall below their starting value by step $2L$ under the compressed map. Convergence for every positive integer remains open. [Construction](collatz-en.md#bound)

## 从哪一题读起

- **第 3 题，整数拆分。** 两类拆分的项数总和相差 $n-2$，为什么 $15=3\times5$ 符合条件， $21=3\times7$ 却不符合？证明用最大真约数把所有情况归为两类。[阅读推导](elementary-zh.md#partitions)
- **第 4 题，矩阵递推。** 已有文献给出递推式。这里通过生成函数的极点证明其阶数最小，并补充推导各列的增长率和相邻增长率之差的极限。[阅读推导](elementary-zh.md#matrices)
- **第 7、8 题，格路径。** 从 $(3,3,3)$ 出发，走到全零有 16,081 条路径，首次触零就停有 5,419 条。笔记复现已有渐近结果，程序用两种方法独立计数。[阅读推导](paths-zh.md#formulas)
- **冰雹轨道第 3 节。** 51 和 19 在 58 相遇。若给两条轨道各规定相同的步数上限，能否对每个起点都找到较小的相遇起点？无论上限多大，都有无穷多个起点无法在规定步数内相遇。冰雹猜想本身仍待解决。[阅读推导](collatz-zh.md#bound)

## Reproduce the examples · 复算示例

Use Python 3.12 and its standard library. Download the repository, open a terminal in the extracted folder and run any of these commands. Each script works independently.

使用 Python 3.12 标准库即可。下载并解压仓库，在文件所在目录打开终端，以下三条命令可以分别运行。

```sh
python check_elementary.py
python check_paths.py
python check_collatz.py
```

The scripts check finite examples. The notes give the arguments for general statements and link to prior work. OpenAI Codex helped edit the notes, translate the proofs, add the matrix growth corollary and prepare the verification code. These notes make no priority claim. Readers are welcome to report a correction with the section number, formula or input that reproduces the issue.

程序核验有限范围内的例子，普遍结论的论证和文献链接见各篇正文。OpenAI Codex 参与了笔记整理、翻译、矩阵增长率推论的补充和程序编写。本文不主张首证优先权。欢迎在 Issues 中附上章节、公式或可复现的输入，指出需要修订之处。
