# 工具与数据

## 从哪里找光谱？

第一次下载？跟着[太阳钠双线练习](../basics/README.md)画一条观测光谱。同页的波段表列出了从 X 射线到厘米波的常用仪器与数据入口。想对照模型，直接下载[同一波段的一对太阳光谱](benchmarks.md)。

- **基准星**（benchmark stars）：[Gaia FGK Benchmark Stars](https://www.blancocuaresma.com/s/benchmarkstars) 提供观测光谱、合成光谱和参考参数。初次练习可以选同一颗星、同一波段，先检查两份光谱的分辨率和波长标度。
- **巡天数据**（spectroscopic surveys）：[GALAH](https://www.galah-survey.org/)、[APOGEE](https://www.sdss4.org/surveys/apogee-2/) 和 [LAMOST](https://www.lamost.org/) 各有不同的波段、分辨率和数据产品。使用时记下数据发布版本和质量标记。

## 从观测光谱到合成光谱

| 需要什么？ | 它提供什么？ | 入口 |
| --- | --- | --- |
| 恒星大气模型 Model atmospheres | 不同深度的温度、压强等物理量 | [MARCS](https://marcs.astro.uu.se/) |
| 线表 Line lists | 跃迁波长、激发能、振子强度等 | [VALD](https://www.astro.uu.se/valdwiki/)、[NIST ASD](https://www.nist.gov/pml/atomic-spectra-database) |
| 分析软件 Software | 处理观测数据、计算合成光谱或拟合参数 | [iSpec](https://www.blancocuaresma.com/s/iSpec)、[PySME](https://github.com/SpectroscopyMadeEasy/PySME)、[Korg](https://github.com/ajwheeler/Korg.jl) |

## 选软件之前

手里有一整个弯曲的谱级？[AFS 的两次拟合](../analysis/afs.md)介绍怎样用上边界选连续谱点，并列出 [Xu 等人的 R 实现](https://github.com/xinxuyale/AFS)和 [Python 复现 pyAFS](https://github.com/fengshun124/pyAFS)。

做[三个入门练习](../tutorials/README.md)只需电子表格。要自己合成一条铁线，先[核对跃迁和邻线](line_lists.md)，再[选模型大气](atmospheres.md)。按任务选择软件：

- 从处理观测谱到测量恒星参数，可参考 iSpec 的分析流程。
- 用脚本反复合成和拟合选定波段，可参考 PySME 的示例。
- 用 Julia 批量生成合成谱，可查阅 Korg 的文档。

**合成引擎**（spectral synthesis engine）是读取模型大气和线表、求解辐射转移并算出预测光谱的程序。同一套分析软件可能调用不同的引擎。

换软件后结果不同，先固定模型文件、线表、丰度标度和展宽条件，只比较同一条线。保存软件和合成引擎的名称与版本、输入文件版本、拟合窗口、掩膜和自由参数。若用了 NLTE，再记下偏离系数网格。

## 处理一批光谱时，哪些步骤可以复用？

| 任务 | 工具或方法 | 用什么检查结果？ |
| --- | --- | --- |
| 把光谱换到另一组波长格点 | [specutils 的守恒重采样](https://specutils.readthedocs.io/en/stable/api/specutils.manipulation.FluxConservingResampler.html)按波长区间重新分配流量 | 在共同覆盖区比较流量积分。重采样只换格点，[匹配分辨率](../basics/resolution.md)还需处理仪器轮廓 |
| 计算太阳系质心修正 | [Astropy 的速度修正](https://docs.astropy.org/en/stable/api/astropy.coordinates.SkyCoord.html#astropy.coordinates.SkyCoord.radial_velocity_correction)用目标方向、观测时间和台址计算修正量 | 先查[波长参考系](../analysis/frames.md)，避免给已经修正的产品再加一次 |
| 比较模板和观测谱 | [specutils 的模板互相关](https://specutils.readthedocs.io/en/stable/api/specutils.analysis.template_correlate.html)和 [laspec 的测速代码](https://github.com/hypergravity/laspec/blob/master/laspec/ccf.py)采用不同的采样和相关计算方法 | 给模板加已知红移，检查返回的位移方向、峰位和归一化约定 |
| 同一颗星有多次曝光 | [SERVAL](https://github.com/mzechmeister/serval) 把多次观测对齐、叠加成高信噪比模板，再逐次拟合相对速度（[Zechmeister et al. (2018)](https://doi.org/10.1051/0004-6361/201731483)） | 分谱级检查速度随波长的变化，并单独确定绝对速度零点 |
| 多参数模型拟合 | [SciPy 的非线性最小二乘](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html)允许设置参数边界和[雅可比矩阵](../analysis/responses.md) | 换初值重算，检查是否停在边界，以及残差是否有规律 |
| 反复预测不同参数下的合成谱 | The Payne（[Ting et al. (2019)](https://doi.org/10.3847/1538-4357/ab2331)）用预先计算的合成谱训练插值模型，快速预测不同参数组合下的光谱 | 留出未参与训练的模型逐线比较，尤其检查参数范围边缘 |

<details>
<summary>互相关要试很多速度，怎样算得快一些？</summary>

在等间隔对数波长轴上，试一个整数位移就要把两排数错开、逐点相乘再求和。若两排各有 $N$ 点，遍历全部位移的运算量约随 $N^2$ 增长。**快速傅里叶变换**（fast Fourier transform，FFT）把每排数拆成不同频率的分量。在频率空间，将一份变换结果取复共轭（把虚部变号）再与另一份相乘，做逆变换就能一次得到各个位移的相关和，运算量约随 $N\log N$ 增长。

用 FFT 求线性互相关时，两排等长数据都要补零到至少 $2N-1$ 点，避免首尾绕回重叠。相关和只是[归一化互相关](../analysis/ccf.md)的分子，边缘、掩膜和分母还要单独处理。只试很少几个速度时，直接求和可能更快。可用 [SciPy 的直接法和 FFT 法](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html)对照同一段输入。

</details>

> [!IMPORTANT]
> **PySME 版本与非局部热动平衡计算**
>
> 根据 2026 年 12 月 22 日查阅的 [PySME 官方说明](https://github.com/SpectroscopyMadeEasy/PySME#pysme)，v0.4.151 至 v1.1.0 在 SMElib 丢弃不支持的电离级跃迁时，可能将 NLTE 偏离系数分配给错误的跃迁。维护者建议升级至 v1.1.1 或更高版本，重新运行受影响的 NLTE 计算。这个问题不影响 LTE 合成。

[延伸阅读](../references.md) · [研讨班资料](../slides/README.md) · [首页](../README.md)
