# 工具与数据

第一次做练习只要一份光谱。
等你能在图上指出线心、线翼和连续谱，再决定是否需要下载线表和模型。
想自己选样，先看[四份太阳光谱怎样组成一项对照实验](../tutorials/project.md)。

<div align="center">

| 你手里有什么？ | 从这里开始 |
| --- | --- |
| 一颗星的名字或坐标 | [查找历史观测光谱](archives.md) → [读 FITS 文件](../basics/files.md) → [检查数据质量](../analysis/quality.md) |
| 一个目标或一条谱线 | [找参考光谱](spectral_atlases.md) → [下载基准星数据](benchmarks.md) → [叠加三份太阳光谱](../tutorials/observed_synthetic.md) |
| 一份观测谱 | [选归一化方法](../analysis/normalization.md#如何选择归一化方法) → [选分析软件](software.md) → [安装 iSpec](ispec.md) |
| 一组恒星参数 | [选模型大气](atmospheres.md) → [查线表](line_lists.md) → [选合成程序](synthesis_codes.md) |

</div>

## 从哪里找光谱？

第一次下载？
跟着[太阳钠双线练习](../basics/README.md#怎样认出太阳光谱中的钠双线)画一条观测光谱。
同页的波段表列出了从 X 射线到厘米波的常用仪器与数据入口。
手里已有织女星的 `1116778i.fits`？用[图形工具或笔记本](../tutorials/archive_to_measurement.md)分别量两个谱级。
想对照模型，直接下载[同一波段的一对太阳光谱](benchmarks.md)。

- **观测档案**（observational archives）：[从 CADC 和 IRSA 下载光谱](archives.md)，核对观测编号、波长数组和质量标记。
- **基准星**（benchmark stars）：[Gaia FGK Benchmark Stars](https://www.blancocuaresma.com/s/benchmarkstars) 提供观测光谱、合成光谱和参考参数。
  初次练习可以选同一颗星、同一波段，先检查两份光谱的分辨率和波长标度。
- **巡天数据**（spectroscopic surveys）：[GALAH](https://www.galah-survey.org/)、[APOGEE](https://www.sdss4.org/surveys/apogee-2/) 和 [LAMOST](https://www.lamost.org/) 各有不同的波段、分辨率和数据产品。
  使用时记下数据发布版本和质量标记。

## 从观测光谱到合成光谱

<div align="center">

| 需要什么？ | 它提供什么？ | 入口 |
| --- | --- | --- |
| 恒星大气模型 Model atmospheres | 不同深度的温度、压强等物理量 | [MARCS](https://marcs.astro.uu.se/) |
| 线表 Line lists | 跃迁波长、激发能、振子强度等 | [VALD](https://www.astro.uu.se/valdwiki/)、[NIST ASD](https://www.nist.gov/pml/atomic-spectra-database) |
| 分析软件 Software | 处理观测数据、计算合成光谱或拟合参数 | [iSpec](ispec.md)、[PySME](https://pysme-astro.readthedocs.io/en/latest/)、[Korg](https://ajwheeler.github.io/Korg.jl/stable/) |

</div>

## 一个谱级内的连续谱为什么两端低、中间高？

阶梯光栅的衍射效率随波长变化。
先查[闪耀函数和谱级背景](../analysis/afs.md)，再按数据处理阶段[比较 AFS、ALSFS、滤波与样条拟合以及 RASSINE 的选点方法](../analysis/normalization.md#如何选择归一化方法)。

## 选软件之前

做[三个入门练习](../tutorials/README.md#入门练习)只需电子表格。
准备测丰度时，先读[分析软件与合成程序的区别](software.md)。
想复现不同程序之间的差异，可按[对照实验](../tutorials/README.md#对照实验)逐步检查。

## 处理一批光谱时，哪些步骤可以复用？

| 任务 | 工具或方法 | 用什么检查结果？ |
| --- | --- | --- |
| 逐谱级拟合连续谱 | 用 [pyAFS](https://fengshun124.github.io/pyAFS/zh-cn/) 的 `afs(..., mode="classic")` 检查选出的连续谱点 | 对照 [AFS 的太阳示例](../analysis/afs.md)，比较线翼和等值宽度 |
| 把光谱换到另一组波长格点 | [specutils 的守恒重采样](https://docs.astropy.org/projects/specutils/en/stable/api/specutils.manipulation.FluxConservingResampler.html)按波长区间重新分配流量 | 在共同覆盖区比较流量积分。重采样只换格点，[匹配分辨率](../basics/resolution.md)还需处理仪器轮廓 |
| 计算太阳系质心修正 | [Astropy 的速度修正](https://docs.astropy.org/en/stable/api/astropy.coordinates.SkyCoord.html#astropy.coordinates.SkyCoord.radial_velocity_correction)用目标方向、观测时间和台址计算修正量 | 先查[波长参考系](../analysis/frames.md)，避免给已经修正的产品再加一次 |
| 比较模板和观测谱 | [specutils 的模板互相关](https://docs.astropy.org/projects/specutils/en/stable/api/specutils.analysis.template_correlate.html)和 [laspec 的互相关接口](https://laspec.readthedocs.io/en/latest/api.html#module-laspec.ccf)采用不同的采样和相关计算方法 | 给模板加已知红移，检查返回的位移方向、峰位和归一化约定 |
| 同一颗星有多次曝光 | SERVAL 把多次观测对齐、叠加成高信噪比模板，再逐次拟合相对速度（[Zechmeister et al. 2018](https://doi.org/10.1051/0004-6361/201731483)） | 分谱级检查速度随波长的变化，并单独确定绝对速度零点 |
| 多参数模型拟合 | [SciPy 的非线性最小二乘](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html)允许设置参数边界和[雅可比矩阵](../analysis/responses.md) | 换初值重算，检查是否停在边界，以及残差是否有规律 |
| 反复预测不同参数下的合成光谱 | The Payne 用预先计算的合成光谱训练插值模型，快速预测不同参数组合下的光谱（[Ting et al. 2019](https://doi.org/10.3847/1538-4357/ab2331)） | 留出未参与训练的模型逐线比较，尤其检查参数范围边缘 |

[用 FFT 加速互相关](../analysis/ccf.md#怎样用快速傅里叶变换加速互相关计算) · [PySME 的 NLTE 版本警告](software.md#怎样看待版本和耗时)

总目：[全部词条与学习路线](../OUTLINE.md) · [首页](../README.md)
