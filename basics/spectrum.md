# 恒星光谱

把恒星的光按波长分开，记录各个波长处的光强，就得到了一条**恒星光谱**（stellar spectrum）。在彩色光带上，暗线看起来像一条细缝；以波长为横坐标、光强为纵坐标作图，同一条暗线就表现为流量曲线上的凹口。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/5/59/UVES_spectrum_of_the_Sun_%28eso9854d%29.jpg/500px-UVES_spectrum_of_the_Sun_%28eso9854d%29.jpg" alt="UVES 太阳测试光谱，横轴约为 6700 至 6720 Å，吸收线表现为向下的凹口" width="460"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:UVES_spectrum_of_the_Sun_%28eso9854d%29.jpg">ESO，UVES 太阳测试光谱的一维曲线</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></sub>
</p>

图中最深的凹口在 6718 Å 附近，下方的 Ca I 表示中性钙。读横轴时留意单位：这张 UVES 光谱仪的太阳测试谱用 Å，钠双线练习的 HARPS 数据用 nm。

## 横轴和纵轴分别是什么？

横轴常用波长（wavelength），单位可以是纳米（nm）或埃（Å）。以氢的 $\mathrm{H}\alpha$ 线为例，它在空气中的静止波长约为

$$
\lambda_0 \approx 656.28\ \mathrm{nm} = 6562.8\ \text{Å}.
$$

> [!TIP]
> 对照两张谱图时，先统一单位，再看两张图用的是空气波长（air wavelength）还是真空波长（vacuum wavelength）。同一条谱线在这两种标度下的波长略有差别。

纵轴标的是什么，得看光谱处理到了哪一步。

| 纵轴标记        | 怎么读                                                                        |
| --------------- | ----------------------------------------------------------------------------- |
| Counts          | 探测器记录的计数，受曝光时间和仪器响应等因素影响。                            |
| Flux density    | 流量密度。看清单位，确认给出的是每单位波长还是每单位频率的流量。              |
| Normalized flux | 归一化流量。若以局部连续谱为基准，读数 0.8 表示该处流量比估计的连续谱低 20%。 |

## 为什么会有吸收线？

在一小段波长范围内，恒星光谱的背景通常随波长平滑变化。我们称这个背景为**连续谱**（continuum）。在某些波长处，原子或离子能吸收光子，跃迁到更高的能级。

以太阳的可见光谱为例。在许多吸收线的线心波长处，太阳大气比邻近的连续谱波段更不透明。深层发出的光更难直接穿过上方的气体，所以我们能看到的层次就浅一些。光球里这些较高的区域通常也较冷，发出的光较弱，画在谱图上就是一个凹口。

## 从一个凹口能读出什么？

- **位置**：与静止波长比较，可以估计视向速度。先确认两者采用相同的波长标度和合适的参考系。
- **宽度**：热运动、自转和仪器响应都可能使谱线变宽。详见[谱线物理](../physics/README.md)。
- **面积**：把相对于连续谱的线深沿波长积分，就得到[等效宽度](../analysis/equivalent_width.md)。

要用吸收线估计[元素丰度](../parameters/elemental_abundances.md)，得先认出是哪种元素产生了这条线。即使确定是铁线，也得考虑温度和电离状态对线强的影响。

> **参考：** [Gaia FGK Benchmark Stars](https://www.blancocuaresma.com/s/benchmarkstars)，可以挑一颗基准星，对照同一波段的观测光谱与合成光谱；Gray 的 [*The Observation and Analysis of Stellar Photospheres*](https://www.cambridge.org/highereducation/books/the-observation-and-analysis-of-stellar-photospheres/67B340445C56F4421BCBA0AFFAAFDEE0)，可进一步了解连续谱和谱线的形成。

参见：[辨认谱线](identification.md) · 栏目：[光谱基础](README.md) · [首页](../README.md)
