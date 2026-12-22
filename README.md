# Product measurements characterize the Scrooge ensemble

Zirun Nie · Qiuzhen College, Tsinghua University · 6 December 2026 · Version 1.0

[Read the paper](paper.pdf) · [TeX source](paper.tex) · [Verification script](verify.py) · [Paper page](https://ghoulrabbit.github.io/gap-product-measurements/)

## Can product-basis heredity determine the GAP law? How stable is it?

A single repeated local Fourier measurement suffices on every separable complex Hilbert space. Barycentre error b, covariance error c and heredity error h give bounded-Lipschitz error at most h + 3c + b + 3√b. In finite dimension the fixed-basis test for all occupation-invariant inputs works exactly when its letter graph is connected.

The unrestricted uniqueness question of Goldstein, Lebowitz, Tumulka and Zanghì was addressed in an earlier manuscript by Jinfu Gu. The new statements treat restricted measurements and stability. [Goldstein et al., §6.2](https://arxiv.org/abs/quant-ph/0309021) · [Open Quantum Problems F20](https://openquantumproblems.com/p/F20) · [Historical review of Gu's prior claim](https://github.com/jpbruneton/open_quantum_problems/blob/9c62ab0/docs/reviews/2026-11-30-literature-update.md)

## 只测量环境的乘积基，能确定 GAP 热平衡波函数分布吗？三个条件各有误差时偏差多大？

固定一种局部傅里叶基即可。在有界 Lipschitz 距离下得到与维数无关的误差上界，并刻画有限维中能通过这一检验的全部局部基。

## Verification

The standard-library script checked 2,163 sector, outcome and letter identities with rational arithmetic. It covers flat, connected non-flat and disconnected measurements. The bounds and limiting arguments are proved in the paper. No Lean formalization or external peer review is claimed for this version.

PDF SHA-256 `a9c031e5534118ef87144f636d26fd42aa10dcf9c7ddc13619613b9cb2baa781`.

## Citation

Zirun Nie. Product measurements characterize the Scrooge ensemble. Preprint, version 1.0, 6 December 2026. https://ghoulrabbit.github.io/gap-product-measurements/
