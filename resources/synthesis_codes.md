# 合成同一段光谱，程序之间有什么区别？

先看想要的输出。给定铁丰度，算出每个波长处的流量，就能把理论轮廓与观测轮廓叠在一起。给定一组测得的等效宽度，反求每条线对应的丰度，则需要另一种计算流程。两者都要用到[模型大气](atmospheres.md)和[跃迁数据](line_lists.md)。

## 从一个具体问题选起

| 场景 | 可查阅的程序 | 复算时先核对 |
| --- | --- | --- |
| 想从等效宽度求丰度，也想对照合成轮廓 | [MOOG](https://www.as.utexas.edu/~chris/moog.html) | 用的是逐线丰度计算还是光谱合成？混合线怎样处理？ |
| 想沿用 iSpec 里的短波段合成流程 | [SPECTRUM](https://github.com/marblestation/iSpec#atmospheric-parameters-and-chemical-abundances) | 传给程序的元素丰度、分子数据和阻尼参数是否与原研究相同？ |
| 想复现基准星库中的一段合成光谱 | [Turbospectrum](https://github.com/bertrandplez/Turbospectrum2019) | 核对版本、几何假设和分子线表。若采用 NLTE，还要查具体元素的模型原子与偏离系数 |
| 想复现采用 Kurucz 程序的研究 | [SYNTHE 与 WIDTH9](https://doi.org/10.1093/mnras/stz549) | SYNTHE 用于合成光谱；读到 WIDTH9 时，查找输入的等效宽度和逐线丰度 |
| 想在脚本里逐一改变元素丰度 | [Korg](https://ajwheeler.github.io/Korg.jl/stable/) | 采用一维局部热动平衡（LTE）模型；检查线表格式和太阳参考丰度 |

## 文献中的对照说明了什么？

[Blanco-Cuaresma (2019)](https://doi.org/10.1093/mnras/stz549) 用 iSpec 比较了多种辐射转移程序和参数测定方法。统一分析方法、仔细筛选谱线后，多数程序间的系统差异有所减小，仍有部分差异随所选谱线和目标星而变。该研究没有纳入 Korg。

读到“同样使用 MARCS”时，先问两个程序是否读入了同一份大气结构文件。即使恒星参数相同，分别插值也可能产生不同的温度和压强分层。再看实际读入的跃迁数、连续吸收和展宽设置。最后才比较拟合丰度。

> **参考：** Turbospectrum 的 NLTE 计算见 [Gerber et al. (2023)](https://doi.org/10.1051/0004-6361/202243673)，*Non-LTE radiative transfer with Turbospectrum*。软件入口核对日期：2026 年 12 月 26 日。

[下一步：更换合成程序的实验方案](../tutorials/synthesis_codes.md) · [工具与数据](README.md) · [首页](../README.md)
