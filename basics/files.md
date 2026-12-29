# 光谱文件与坐标

下载页面上有两份文件，一份每行写着恒星的名字，另一份连着二十万行都是数字。
要画一颗星的光谱，先问：一行代表一颗星、一次曝光，还是一个波长采样点？

## 先认数据产品

| 数据产品 | 文件内容 | 如何处理？ |
| --- | --- | --- |
| Catalogue | 每个目标或每次观测的摘要 | 记下目标和观测编号，再找对应光谱 |
| Raw exposure | 探测器上的二维计数 | 找已提取、已定标的版本，或按仪器说明做[数据归算](../analysis/quality.md) |
| Extracted spectrum | 沿色散方向跟踪谱迹，在每个波长沿交叉色散方向求和或加权提取，得到各谱级的一维光谱 | 检查波长定标、谱级重叠和缺口 |
| Merged / combined spectrum | 合并了谱级或多次曝光的光谱 | 查清合并了什么。研究速度随时间变化时，要保留单次观测 |

`.gz` 表示文件经过压缩。
`.fits` 是天文数据常用的**普适图像传输系统**（Flexible Image Transport System，FITS）格式，
可以存放图像、数组或表格。
文件头用关键词描述数据内容。
光看扩展名，无法判断连续谱是否已经归一化。

## 不写程序，怎样查看 FITS 文件？

用 NASA 的 [fv 图形查看器](https://heasarc.gsfc.nasa.gov/ftools/fv/)打开文件。
在 `Summary` 窗口找到主数组所在的第一行，点 `Header` 查看文件头，点 `Table` 查看数组里的数值。
两个按钮的位置见 [fv 官方图解](https://heasarc.gsfc.nasa.gov/docs/software/ftools/fv/tutorial/node4.html)。

可以先打开[织女星的强度谱](../resources/archives.md#在-cadc-找织女星)，在文件头里搜索 `COL1` 和 `COL2`。
这两项分别说明第 1 行是波长、第 2 行是归一化强度。
下面的太阳光谱只存了一行流量，波长要从文件头算出来。

## 如何从文件头还原波长轴？

打开[练习用太阳光谱的 FITS 版](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.fits.gz)，主数组里只有一排流量。
横轴藏在文件头里。

<div align="center">

| 关键词 | 本例的值 | 读法 |
| --- | --- | --- |
| `CTYPE1`、`CUNIT1` | `AWAV`、`NM` | 空气波长，单位 nm |
| `CRPIX1`、`CRVAL1` | 1、480 | 第 1 个采样点对应 480 nm |
| `CDELT1` | 约 0.001 | 每前进一个采样点，波长增加约 0.001 nm |
| `NAXIS1` | 200000 | 一共有 20 万个采样点 |

</div>

原文件把单位写成了 `NM`。
若读取器不识别这个写法，先用文本版核对单位，再在文件头副本中改为 `nm`，保留原文件。
也要看读取器的输出单位：首点若以米表示，应为 $4.8\times10^{-7}\ \mathrm{m}$。

这个文件采用线性波长轴。
从 1 开始数，第 $p$ 个点的波长为

$$
\lambda_p = [480+(p-1)\times0.001]\ \mathrm{nm}.
$$

所以第 2 个点是 480.001 nm，最后一个是 679.999 nm。
拿[文本版](README.md)的 `waveobs` 列核对一下。
换成对数波长、非线性定标或单独存放波长列的文件，就要按相应数据说明读轴。

## 流量列的物理含义

先看每列的单位和处理记录。
探测器计数随曝光时间变化。
按波长给出的能量流量密度表示单位时间、单位接收面积、单位波长间隔内收到的能量。
用它除以相应的连续谱流量密度，就得到无量纲的归一化流量。

归一化便于比较局部线深，却会抹去大部分连续谱形状。
要比较两颗星的颜色，得用经过流量定标、保留了连续谱形状的光谱。

> **参考：** [NASA, *A Primer on the FITS Data Format*](https://fits.gsfc.nasa.gov/fits_primer.html) · [Blanco-Cuaresma et al. (2014a)](https://doi.org/10.1051/0004-6361/201323153)，
> *The Gaia FGK benchmark stars: High resolution spectral library*

栏目：[光谱基础](README.md) · [首页](../README.md)
