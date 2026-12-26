# 恒星大气

在可见光照片上，太阳的边缘清晰可辨。
换到某些紫外谱线，还能看到伸出日面边缘的弧状结构。
我们平常说的太阳“表面”在哪儿？

**恒星大气**（stellar atmosphere）是恒星外部辐射逐渐逃逸到空间的区域。
对太阳这类恒星，观测不同波段和跃迁，可以探查温度、密度差异很大的气体。

<div align="center">

| 区域 | 在太阳上看什么？ | 为什么选它？ |
| --- | --- | --- |
| 光球 Photosphere | 可见光连续谱、许多弱金属吸收线 | 大部分可见光从这里逸出，适合测光球丰度 |
| 色球 Chromosphere | Hα、Ca II H 和 K 强线的线心 | 这些波长的不透明度很高，线心能反映较高层的活动 |
| 日冕 Corona | 高电离态离子的极紫外和 X 射线发射 | 百万开尔文量级的稀薄气体中存在高度电离的元素 |

</div>

## 为什么太阳边缘偏暗？

从大气外沿视线往里看，**光深**（optical depth，也称光学深度）记录一路上吸收和散射累积的消光。
同一波长下，气体的[不透明度](transfer.md)越大，穿过同样多的柱质量，光深就增加得越多。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Limb_darkening_layers.svg/500px-Limb_darkening_layers.svg.png" alt="临边昏暗示意图，指向观测者的两条光路分别从较深的 A 点和较浅的 B 点出发" width="400"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:Limb_darkening_layers.svg">PAR 原图，Pbroks13 重绘，临边昏暗示意图</a> · 公有领域</sub>
</p>

图中观测者在右侧。
看日面中心时，视线近乎垂直地穿过光球，能看到较深、较热的 A 点附近。
看日面边缘时，视线斜穿光球，在较浅的气层中就达到了同样大的光深。
此时可见光连续辐射主要来自 B 点附近较冷的气体，边缘就显得暗些。
这种从日面中心向边缘逐渐变暗的现象叫**临边昏暗**（limb darkening）。

这也解释了为什么太阳图谱有时特意写着 *disk centre*。
日面中心的强度谱只沿一个方向看，整颗太阳的光谱还包括斜着看过去的区域。
研究同一条铁线，先核对用的是哪种观测。

## 模型里的一层

翻开一份[模型大气](../resources/atmospheres.md)，各层常按光深或柱质量排列。
每层有自己的温度、气体压强和电子密度。
光球向外通常变冷，进入色球后平均温度又会上升。
参数表里的[有效温度](../parameters/temperature.md)则指能辐射出与恒星表面平均总流量相同的黑体温度。

“形成于某一层”是一种简写。
不同深度的光都可能到达我们这里，只是贡献大小不同。
连同一条强线的线翼和线心，主要贡献也可能来自不同高度。

<details>
<summary>怎样把高度换成压强和光深？</summary>

设高度 $z$ 向外增加，气体密度为 $\rho$，重力加速度大小为 $g$。
单位面积上方气体的总质量叫**柱质量** $m$。
向上走 $\mathrm dz$，头顶少了质量 $\rho\ \mathrm dz$，所以 $\mathrm dm=-\rho\ \mathrm dz$。
若上下表面的气体压强差恰好托住这一层的重量，就有**流体静力平衡**：

<div align="center">

$\displaystyle \frac{\mathrm dP}{\mathrm dz}=-\rho g,\qquad \frac{\mathrm dP}{\mathrm dm}=g .$

</div>

设 $\kappa_\lambda$ 是单位质量的消光截面，衡量吸收和散射移走原光束的能力。
垂直光深满足 $\mathrm d\tau_\lambda=\kappa_\lambda\ \mathrm dm$。
按链式法则，

<div align="center">

$\displaystyle \frac{\mathrm dP}{\mathrm d\tau_\lambda}=\frac{\mathrm dP}{\mathrm dm}\frac{\mathrm dm}{\mathrm d\tau_\lambda}=\frac{g}{\kappa_\lambda}.$

</div>

若 $g$ 和 $\kappa_\lambda$ 近似不变、顶部压强可忽略，在 $\tau_\lambda=1$ 处就有 $P\simeq g\kappa_\lambda^{-1}$。
这解释了为什么比较重力时还要控制不透明度。

再假定重力加速度恒定、气体等温、 $\bar m$ 近似不随高度改变，并服从理想气体关系 $P=\rho kT\bar m^{-1}$。
其中 $\bar m$ 是平均每个粒子的质量， $k$ 是玻尔兹曼常数， $T$ 是气体温度。
代入静力平衡方程，得 $\mathrm dP/P=-(\bar m g/kT)\,\mathrm dz$。
从高度 0 积到 $z$，得到

<div align="center">

$\displaystyle P(z)=P(0)\exp\!\left(-\frac{z}{H}\right),\qquad H=\frac{kT}{\bar m g}.$

</div>

其中 $H$ 叫**压强标高**，即压强降到原来约 37% 所需上升的高度。
强星风或辐射力显著时，要重新写受力方程。

</details>

> **参考：** [Rutten, *Radiative Transfer in Stellar Atmospheres*](https://robrutten.nl/Radiative_Transfer.html) · [Puls, *Radiative Transfer, Stellar Atmospheres and Winds*](https://homepages.usm.uni-muenchen.de/puls/stellar_at/stellaratm_imprs19_lecture.pdf)

参见：[吸收、发射与辐射转移](transfer.md) · 栏目：[谱线物理](README.md) · [首页](../README.md)
