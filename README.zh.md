[English](README.md)　/　**简体中文**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.svg">
  <img width="100%" src="assets/cover.svg" alt="王震 · 最大度七 · 完全二部图的七色边染色示意">
</picture>

[![R208 preprint](assets/paper.svg)](paper/MAIN7_R208_preprint.pdf) [![Lean 4.34.0-rc1](assets/lean.svg)](lean-toolchain) [![Frozen R162 verification](assets/r162.svg)](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/actions/runs/47845982944) [![Code only · Apache-2.0](assets/license.svg)](NOTICE)

# Vizing 平均度猜想的最大度七情形

**王震（Zhen Wang）** · 中国矿业大学数学学院，江苏徐州 · [w1957474816@gmail.com](mailto:w1957474816@gmail.com)

[阅读 R208 论文](paper/MAIN7_R208_preprint.pdf) · [查看 Lean 定理](Main7A2/Lean1R143FinalCertified.lean) · [验证记录](VERIFICATION.zh.md) · [引用论文](paper/CITATION.bib) · [其他数学项目](https://github.com/Yichenyu19/math/blob/main/README.zh.md)

## 30 秒读懂

给图的每条边涂色，要求共用顶点的边颜色不同。如果七种颜色总差一点才够用，但随便删掉一条边就够了，这样的图至少要有多少条边？

对于最大度恰好为七的有限简单连通图，设顶点数为 $n$，边数为 $m$。在上述临界条件下，论文定理 1.1 给出

$$
m\ge 3n+2,\qquad \overline d\ge 6+\frac{4}{n}.
$$

由于 $2m$ 为偶数，这与猜想在最大度七时要求的 $2m\ge 6n+3$ 等价。其他最大度不在结论范围内。

## 3 分钟看思路

已知平均度至少为六，所以 $2m-6n$ 非负。反例的这个差值只可能是 **0 或 2**。论文先用放电法限制顶点附近可能出现的度数组合，再通过边的重新染色、邻点计数与匹配逐一排除。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/swap-dark.svg">
  <img width="100%" src="assets/swap.svg" alt="孤立交错路径上交换两种颜色，交换后相邻边仍然异色">
</picture>

*在一条孤立的交错路径上把两种颜色互换，相邻边仍然异色。横幅上的完全二部图本身可以七边染色，只用来展示七种颜色如何分配。[图示生成方式](tools/figures.py)。*

## 深入阅读

- **R208 论文**　[英文 PDF](paper/MAIN7_R208_preprint.pdf) · [TeX](paper/MAIN7_R208_preprint.tex) · [排版与校验](paper/README.zh.md)。正文 54 页，附录和参考文献 95 页。尚未经外部同行评审，优先权未确定。
- **压缩阅读版**　[中文 PDF](paper/compact-reading-edition/vizing-average-degree-maximum-degree-seven-zh-2026-12-12.pdf) · [英文 PDF](paper/compact-reading-edition/vizing-average-degree-maximum-degree-seven-en-2026-12-12.pdf)。2026 年 12 月 12 日历史阅读版，供快速了解定理和证明思路，不替代 R208 主稿或 R162 形式化源码。
- **R162 形式化**　[冻结提交](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/tree/8660a31d52ecf92c244337e878777f5004c37004) · [核验入口](Verify.lean)。定理 `Main7A2.Lean1R143.main7_verified` 从[七临界图的定义](Main7/Critical.lean)推出边数下界。
- **GitHub Actions**　[2026 年 12 月 7 日的验证](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/actions/runs/47845982944) 从空项目缓存重建 R162，并用零信任级别核验发布定理。它早于 R208 文稿，不能据此断言论文的每一段推导都已核验。
- [历史 R92 草稿](paper/archive/R92/)和[早期记录](audit/)保留供追溯。

## 复现冻结证明

安装 Git 和 [Elan](https://github.com/leanprover/elan)，在新目录检出 R162。该提交中尚无 R208 稿件。

```sh
git clone https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7.git
cd Vizing-Average-Degree-Delta7
git checkout --detach 8660a31d52ecf92c244337e878777f5004c37004
lake exe cache get
lake build +Main7A2.Lean1R143FinalCertified:olean
lake env lean --trust=0 Verify.lean
```

[Lean 4.34.0-rc1](lean-toolchain) · [Mathlib 固定版本](lake-manifest.json)　`3a2e014f23f1bd4a36997bfc2362fea92afd1571`

应指定上面的目标。[Main7](Main7/) 定义图和染色概念，[Main7A2](Main7A2/) 给出证明。[冻结清单](SOURCE_SHA256.json) 覆盖 1,167 个项目模块与 3 个依赖配置文件。[构建顺序](BUILD_ORDER.txt) 记录导入关系的遍历顺序。远程重建复用了 Mathlib 上游制品，共 4,218 项任务，含依赖。公理报告和限制见[核验说明](VERIFICATION.zh.md)与[发布记录](PUBLIC_RELEASE_REPORT.md)。

## 引用、授权与反馈

论文引用 Zhen Wang，*The Vizing average degree conjecture for maximum degree seven*，R208 预印本，2026 年 12 月 9 日。[论文 BibTeX](paper/CITATION.bib) 与 [R162 软件 CFF](CITATION.cff) 分为两份。引用形式化请注明[冻结提交](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/commit/8660a31d52ecf92c244337e878777f5004c37004)。

[Apache-2.0](LICENSE) 在作者享有权利的范围内适用于原创 Lean 证明源码及相应构建工具。[NOTICE](NOTICE) 排除现行和历史文稿，论文尚无单独授权。第三方材料保留原许可。

[提交证明疑问、候选反例、文献补充、勘误或复现问题](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/issues/new/choose)。

## AI 使用

ChatGPT（OpenAI）协助了数学探索、证明发展、计算实验、Lean 形式化、文稿起草与修订。作者对最终工作的准确性和完整性负责。
