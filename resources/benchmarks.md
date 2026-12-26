# 基准星与光谱库

**基准星**（benchmark star）的参考参数可用于检验光谱分析方法。
例如，利用角直径和总流量确定的有效温度，可以独立检验光谱拟合得到的温度。

## 找同一目标的观测谱和合成光谱

观测光谱来自仪器记录，**合成光谱**（synthetic spectrum）由模型计算得到。
两者相减之前，先检查波长、分辨本领和归一化方式。

在 [Gaia FGK Benchmark Stars](https://www.blancocuaresma.com/s/benchmarkstars) 页面找 `Sun`。
下面两份光谱都已归一化，波长单位为 nm，分辨本领均为 42 000：

<div align="center">

| 文件 | 下载 | 615.162 nm 处的归一化流量 |
| --- | --- | ---: |
| `Sun_HARPS_1_R42KNorm.txt.gz` | [HARPS 观测谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.txt.gz) | 0.772 |
| `Sun_synthetic_turbospectrum_R42KNorm.txt.gz` | [Turbospectrum 合成光谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_synthetic_turbospectrum_R42KNorm.txt.gz) | 0.755 |

</div>

解压后检查文件名里的 `R42K`，再把两份光谱的 `flux` 对 `waveobs` 画在同一张图上。
若下载到 `RmaxNorm`，要先[匹配分辨率](../basics/resolution.md)。
Turbospectrum 合成光谱文件里的误差列全为零，别拿它给观测加权。

再下载同一目录中的 NARVAL 太阳光谱，跟着[三份光谱的对照实验](../tutorials/observed_synthetic.md)比较线深、半峰全宽和等值宽度。
想换用太阳光谱图集或模型网格，先查[参考光谱的选择](spectral_atlases.md)。

## 换一颗基准星

检验巨星的分析流程，可以再选大角星（Arcturus）。
记录目标别名、仪器、观测编号和光谱库版本。
下载参数表时，分清有效温度、表面重力和金属度各自的文献来源。
若铁丰度本来就由同一批铁线测得，它带来的检验就不像角直径测出的温度那样独立。

> **参考：** 光谱库的建立与处理见 [Blanco-Cuaresma et al. (2014a)](https://doi.org/10.1051/0004-6361/201323153)。
> 基准星温度和重力的测定方法见 [Heiter et al. (2015)](https://doi.org/10.1051/0004-6361/201526319)。

参见：[参考光谱与太阳光谱图集](spectral_atlases.md) · 栏目：[工具与数据](README.md) · [首页](../README.md)
