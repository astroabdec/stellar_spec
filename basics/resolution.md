# 分辨本领、采样与信噪比

同一台仪器、同一次太阳观测，怎么会有两种线深？
从基准星光谱库下载下面两个版本，在 615.132–615.192 nm 画出同一条铁线。

<div align="center">

| HARPS 太阳光谱 | 最低采样点的归一化流量 | 等值宽度 |
| --- | ---: | ---: |
| [原分辨率 RmaxNorm](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_RmaxNorm.txt.gz) | 0.691 | 48.0 mÅ |
| [降至 R42KNorm](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.txt.gz) | 0.772 | 48.1 mÅ |

</div>

两份文件都按[同一窗口、同一算法](../tutorials/README.md#换成太阳光谱)积分。
第二条线变浅了，面积却几乎没变。
两份光谱来自同一次曝光，差别出在光谱库对数据的处理上。

<p align="center">
  <img src="../assets/figures/resolution_fe_line.png" alt="太阳 Fe I 615.162 nm 吸收线在两个分辨率版本中的对比：原分辨率最低流量 0.691，R=42,000 版本最低流量 0.772，等值宽度分别为 48.0 和 48.1 mÅ" width="760"><br>
  <sub>数据来源：<a href="../references.md#太阳练习的数据来源">Gaia FGK 基准星光谱库</a>；本仓库自绘</sub>
</p>

图上两条曲线的最低点相差 0.081，积分得到的等值宽度却只差 0.1 mÅ。

## 能分开多近的两条线？

即使送入光谱仪的是单色光，记录下来的谱线也有一定的宽度。
这条谱线的形状称为**仪器轮廓**（instrumental profile）。
在一维光谱中，我们用**线扩散函数**（line spread function，LSF）描述单色光的信号沿波长轴的分布。
把这个函数画出来，看到的就是仪器轮廓。

我们常用仪器轮廓的半峰全宽 $\Delta\lambda$ 估计一个分辨单元的宽度。

$$
R=\frac{\lambda}{\Delta\lambda},\qquad \Delta v \simeq \frac{c}{R}.
$$

**分辨本领**（resolving power） $R$ 是波长与仪器线宽之比。
读到“谱分辨率”（spectral resolution）时，先看给的是无量纲的 $R$，还是有波长单位的 $\Delta\lambda$。
在同一波长处， $R$ 越大， $\Delta\lambda$ 越小。
按[低速多普勒关系](../parameters/radial_velocity.md)，把相对线宽 $\Delta\lambda\,\lambda^{-1}=R^{-1}$ 乘以光速 $c$，就得到速度宽度 $\Delta v$。
在 615 nm 处， $R=42\ 000$ 对应约 0.0146 nm，折合 $7.1\ \mathrm{km\ s^{-1}}$。
相隔 0.005 nm 的两条窄线很容易混在一起。
能否看出两个谷底，还取决于线强比、线形和噪声。

<details>
<summary>怎样把两份光谱调到相同分辨率？</summary>

用平滑来匹配两份光谱的分辨率，只能把高分辨率的那份降到低分辨率的水平。

若两份光谱的仪器轮廓都近似高斯形，从 $R_1$ 降到 $R_2$ 时，按[卷积时方差相加](../physics/broadening.md)的规则，所需平滑核的速度半峰全宽为

<div align="center">

$\displaystyle W_{\mathrm{add}}=c\sqrt{R_2^{-2}-R_1^{-2}}.$

</div>

例如，把分辨本领从 84 000 降至 42 000，两者的速度宽度分别约为 $3.57\ \mathrm{km\ s^{-1}}$ 和 $7.14\ \mathrm{km\ s^{-1}}$。
代入未舍入的数值，得 $W_{\mathrm{add}}\simeq6.18\ \mathrm{km\ s^{-1}}$。
例中的 84 000 是假设值，`RmaxNorm` 的分辨本领取决于原始观测。

若把 42 000 代入 $R_1$、84 000 代入 $R_2$，根号内就成了负数。
平滑无法恢复低分辨率光谱中已经丢失的细节。

若分辨本领随波长变化，要分段计算。
测一条线的[位置精度](../analysis/velocity_precision.md)则可以优于一个分辨单元。

</details>

## 一个分辨单元里有多少个采样点？

文件里相邻点相隔 0.001 nm，一个分辨单元约跨 15 个采样间隔。
把曲线插值到两倍点数，独立信息量并没有翻倍。
反过来，采样太稀，连最深处都可能恰好落在两点之间。

## 如何区分弱吸收线与噪声？

**信噪比**（signal-to-noise ratio，S/N，也写作 SNR）是信号与噪声标准差之比。
连续谱归一化后，在流量约为 1 处，若单点标准差为 0.01，单点 S/N 约为 100。
一个低了 2% 的点只偏离约两倍标准差。
先看相邻点能否勾出合理的线形，再查另一份曝光。

同一份光谱的 S/N 随波段而变，按像素和按分辨单元计算的结果也不同。
只有各点噪声独立、方差相近，且信号水平大致相同时，合并 $n$ 个点才大致带来 $\sqrt n$ 倍的提升。
经过平滑或重采样的点往往彼此相关。

> **参考：** [Blanco-Cuaresma et al. (2014a)](https://doi.org/10.1051/0004-6361/201323153)，*The Gaia FGK benchmark stars: High resolution spectral library*

谱线的本征宽度取决于[恒星大气](../physics/atmosphere.md)中的热运动、碰撞等[展宽机制](../physics/broadening.md)。

参见：[谱线展宽](../physics/broadening.md) · 栏目：[光谱基础](README.md) · [首页](../README.md)
