[English](VERIFICATION.md)　/　**简体中文**

# 七临界图形式化核验

[返回项目](README.zh.md) · [R162 核验入口](Verify.lean) · [冻结源码](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/tree/8660a31d52ecf92c244337e878777f5004c37004)

[GitHub Actions 运行 47845982944](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/actions/runs/47845982944) 于 2026 年 12 月 7 日 17:22 UTC 完成。GitHub 托管的 Ubuntu 环境核对了 1,170 份冻结文件，从空项目缓存重建，复用了 Mathlib 缓存。4,218 个构建任务中包括依赖。运行末期剩余磁盘空间曾降到 99 MB，所有核验步骤均完成。

核验命令为 `lake env lean --trust=0 Verify.lean`。关键输出如下。

```text
Build completed successfully (4218 jobs).
'main7_release_check' depends on axioms: [propext, Classical.choice, Quot.sound]
MAIN7 R162 endpoint PASS
```

发布定理封装调用 `Main7A2.Lean1R143.main7_verified`，在[七临界条件](Main7/Critical.lean)下推出 $m\ge3n+2$。传递公理依赖仅为以上三项。核验不含后续文档更新、上游依赖的独立源码重建、优先权评估或同行评审。

[当前 R208 预印本](paper/MAIN7_R208_preprint.pdf) 已取代[历史 R92 草稿](paper/archive/R92/)，后者没有与冻结定理同步。操作步骤见[中文导读](README.zh.md#复现冻结证明)。
