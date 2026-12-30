# 换一种方法估计连续谱，等值宽度会差多少？

这次只用一份 HARPS 太阳光谱，分辨本领固定为 42 000，积分窗口仍取 615.132–615.192 nm。
先读光谱库给出的归一化结果，再自己用两种方法拟合连续谱，看看三次量出的等值宽度相差多少。

<div align="center">

| 连续谱怎样确定？ | 最低归一化流量 | 等值宽度（mÅ） |
| --- | ---: | ---: |
| 直接读光谱库的 `R42KNorm` | 0.772 | 48.1 |
| 在铁线两侧各选一个窗口，用直线连接两个窗口的平均流量 | 0.769 | 50.2 |
| 在 610–620 nm 内用 AFS 选点，做两次局部回归 | 0.768 | 50.8 |

</div>

> **数据来源：** [归一化前的太阳光谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42K.txt.gz)和[光谱库归一化版本](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.txt.gz)。
> 窗口和逐步计算见[双窗口法](../analysis/normalization.md)与 [pyAFS 1.0 的算例](../analysis/afs.md)。

## 为什么最低流量只差 0.004，面积却差了约 6%？

把光谱库给出的归一化流量逐点除以 1.005，相当于把估计的连续谱统一调高 0.5%。
再按原窗口积分，等值宽度从 48.07 增到 50.81 mÅ。
整段窗口内的每个点都贡献了一点额外面积。

这个结果与 AFS 的 50.77 mÅ 很接近。
两条连续谱曲线仍可能形状不同。
把两种归一化结果逐点相除，看看比值在整段上近乎恒定，还是只在线翼附近发生变化。

## 再用钠双线试一次

打开 [AFS 算例的钠双线图](../analysis/afs.md)，看 589 nm 附近选出的连续谱点是否沿线翼下降。
也可以在 [iSpec 中调整滤波窗口](../resources/ispec.md)，用同一份未归一化数据做样条拟合。
记录窗口宽度和排除的波段，比较两条钠线的外翼。

这份光谱已经拼接。
若还保留逐级提取的光谱和连续光源参考谱，可另做 [ALSFS 对照](../analysis/normalization.md#如何选择归一化方法)。
只有拼接谱时，无法复原原始谱级边界和参考光源观测。

> **参考：** [连续谱误差怎样传到等值宽度](../analysis/uncertainties.md) · [Xu et al. (2019)](https://doi.org/10.3847/1538-3881/ab1b47)，AFS 与 ALSFS。

[下一步：改变分辨率和积分窗口](../physics/broadening.md#窗口太窄会漏掉多少吸收) · [动手练习](README.md#对照实验) · [首页](../README.md)
