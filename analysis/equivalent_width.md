# 等效宽度

一条吸收线又深又窄，另一条又浅又宽。哪条线更强？先把各自的连续谱归一化到 1，再比较两个凹口的面积。

把凹口换成一个深度为 1、面积相等的矩形。这个矩形沿波长轴的宽度，就是谱线的**等效宽度**（equivalent width，EW）。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/Definition_of_equivalent_width.jpg/500px-Definition_of_equivalent_width.jpg" alt="等效宽度示意图，红色吸收线与连续谱之间的面积等于斜线矩形的面积" width="430"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:Definition_of_equivalent_width.jpg">Szdori，等效宽度的定义</a> · <a href="https://creativecommons.org/licenses/by/2.5/">CC BY 2.5</a></sub>
</p>

蓝色双箭头标出等效宽度。面积相等的条件只限定矩形的宽度，两条竖边不必穿过红线的半深处。

## 定义

用 $F_\lambda$ 表示观测流量密度， $F_{\mathrm{c},\lambda}$ 表示同一波长处估计的连续谱流量密度。选一段覆盖整条谱线的波长区间，对吸收深度积分：

$$
W_\lambda =
\int_{\lambda_1}^{\lambda_2}
\left(1-\frac{F_\lambda}{F_{\mathrm{c},\lambda}}\right)
\ \mathrm{d}\lambda .
$$

括号里的量是无量纲的吸收深度，所以等效宽度的单位与波长相同，常用 Å 或 mÅ。

> [!NOTE]
> 按上式的约定，纯吸收线的等效宽度为正，纯发射线为负。有些文献采用相反的约定，比较测量值之前先核对符号。

## 谱线变浅，等效宽度会变小吗？

假设一条吸收线呈三角形，底宽 0.04 nm，中心深度为 0.20。三角形的面积是

$$
W_\lambda = \frac{1}{2} \times 0.04\ \mathrm{nm} \times 0.20
= 0.004\ \mathrm{nm}.
$$

把三角形的底宽加倍、深度减半，面积不变，等效宽度仍是 **40 mÅ**。在一半深度处量得的宽度叫作半高全宽（full width at half maximum，FWHM）。它倒是从 0.02 nm 翻到了 0.04 nm。

换一台分辨率较低的仪器观测，也可能看到更宽、更浅的吸收线。假设这条线附近的连续谱平坦，没有其他谱线混入，仪器展宽又可以用积分为 1 的卷积核描述。只要积分时把展宽后的线翼也算全，等效宽度就不变。

[动手算一算：五个采样点的等效宽度](../tutorials/README.md)

## 实测时容易漏掉什么？

1. **连续谱位置。** 在积分区间固定时，连续谱估得偏高，吸收就显得偏深，测得的等效宽度也偏大。
2. **积分边界。** 窗口太窄会漏掉线翼，太宽又可能把邻近谱线算进来。
3. **谱线饱和。** 固定大气模型和跃迁参数时，弱线的等效宽度与元素丰度近似成正比。线芯饱和后，丰度翻倍，等效宽度通常达不到原来的两倍。

> **参考：** Gray 的 [*The Observation and Analysis of Stellar Photospheres*](https://www.cambridge.org/highereducation/books/the-observation-and-analysis-of-stellar-photospheres/67B340445C56F4421BCBA0AFFAAFDEE0)，可查阅谱线轮廓与生长曲线（curve of growth）；Jofré、Heiter 和 Soubiran (2019) 的 [*Accuracy and Precision of Industrial Stellar Abundances*](https://doi.org/10.1146/annurev-astro-091918-104509)，则可用于了解等效宽度法与光谱拟合在丰度测量中的应用。

[从面积推断丰度](abundance.md) · [拟合整条轮廓](fitting.md) · [分析方法](README.md) · [首页](../README.md)
