# 数据归算与质量检查

打开[练习用的文本光谱](../basics/README.md)，第 1 行是列名；第一条数据对应 480 nm，`flux` 和 `err` 都是 0。下一行就有信号了。第一个点能不能参加拟合？

**数据归算**（data reduction）把探测器记录的原始计数处理成可供分析的光谱。依次完成这些步骤的程序称为**管线**（pipeline）。遇到坏点或缺口，管线常用**掩膜**（mask）标记哪些点需要排除或单独检查。

## 从二维曝光到一维光谱

以常见的光学阶梯光栅光谱为例。探测器把不同谱级记录成一条条弯曲的光带。处理管线校正探测器的偏置和像素响应，估计背景，沿每条光带提取信号，再用已知波长的标定线把像素位置换成波长。相邻谱级有时重叠，有时留有缺口。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9a/UVES_spectrum_of_the_Sun_%28eso9854c%29.jpg/960px-UVES_spectrum_of_the_Sun_%28eso9854c%29.jpg" alt="UVES 探测器记录的太阳光谱，相邻谱级呈倾斜的亮带，带内有细暗线" width="480"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:UVES_spectrum_of_the_Sun_%28eso9854c%29.jpg">ESO，UVES 太阳测试光谱的二维图像</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></sub>
</p>

图中每条亮带对应一个谱级，带内的细暗线是吸收线。沿着亮带，每到一个波长位置，就把亮带宽度方向上的信号加权求和。这样便能把一条光带转换成[一维曲线](../basics/spectrum.md)。

如果下载的是已提取的光谱，先查产品说明，确认管线是否扣除了天空背景、合并了多次观测，以及波长采用哪个参考系。

## 哪些点该留，哪些点该遮掉？

| 观测现象 | 先查什么 | 对测量的影响 |
| --- | --- | --- |
| 一串零值、空值或突然断开 | 有效波长范围、掩膜和谱级缺口 | 跨过缺口直接连线会凭空补出面积 |
| 比仪器轮廓窄得多的尖峰 | 单次曝光、宇宙线标记、邻近像素 | 排除坏点后，检查剩余数据还能否约束线心 |
| 几颗不同速度的星在观测站系同一波长都有吸收 | 地球大气吸收（telluric absorption）和大气透过率 | 强吸收处即使做了校正也可能剩下很大噪声 |
| 谱级交界处基线上下跳动 | 分级光谱、响应校正和合并权重 | 先处理接缝，再拟合连续谱 |

**误差列的含义。** 标准差 $\sigma$ 衡量随机起伏的典型大小，和测量值有相同的单位。它的平方叫方差。若 `err` 给的是标准差，常用权重是 $\sigma^{-2}$。若 `ivar` 已经是方差的倒数，就直接使用正的有效值。

位掩膜（bitmask）用一个整数的各个二进制位分别记录不同的质量标记，具体含义要查该版本的数据字典。

回到第一个数据点。把缺失的误差当作零，会让逆方差权重发散。没有可靠误差估计的点可以暂时排除在加权拟合之外。若缺失的恰好是目标线的线心，再找一次观测通常比插值可靠。

> **参考：** [SDSS DR17 APOGEE spectral products](https://www.sdss4.org/dr17/irspec/spectro_data/) · [Blanco-Cuaresma et al. (2014b)](https://doi.org/10.1051/0004-6361/201323153)，*The Gaia FGK benchmark stars: High resolution spectral library*

[下一步：核对波长与参考系](frames.md) · [分析方法](README.md) · [首页](../README.md)
