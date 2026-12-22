# 基准星与光谱库

**基准星**（benchmark star）的参考参数可用于检验光谱分析方法。例如，利用角直径和总流量确定的有效温度，可以独立检验光谱拟合得到的温度。

## 找同一目标的观测谱和合成谱

在 [Gaia FGK Benchmark Stars](https://www.blancocuaresma.com/s/benchmarkstars) 页面找 `Sun`。下面两份数据都用 nm，归一化后分辨本领为 42 000：

| 文件 | 下载 | 615.162 nm 处的归一化流量 |
| --- | --- | ---: |
| `Sun_HARPS_1_R42KNorm.txt.gz` | [HARPS 观测谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.txt.gz) | 0.772 |
| `Sun_synthetic_turbospectrum_R42KNorm.txt.gz` | [Turbospectrum 合成谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_synthetic_turbospectrum_R42KNorm.txt.gz) | 0.755 |

解压后检查文件名里的 `R42K`，再把两份光谱的 `flux` 对 `waveobs` 画在同一张图上。若下载到 `RmaxNorm`，要先[匹配分辨率](../basics/resolution.md)。Turbospectrum 合成谱文件里的误差列全为零，别拿它给观测加权。

换用[练习中的积分窗口](../tutorials/README.md)，观测谱得到约 48.1 mÅ，合成谱约 51.9 mÅ。模型线更深，面积也更大。先比较两侧背景、邻线和其他铁线，再考虑调整太阳铁丰度。

## 换一颗基准星

检验巨星的分析流程，可以再选大角星（Arcturus）。记录目标别名、仪器、观测编号和光谱库版本。下载参数表时，分清有效温度、表面重力和金属丰度各自的文献来源。若铁丰度本来就由同一批铁线测得，它带来的检验就不像角直径测出的温度那样独立。

> **参考：** 光谱库的建立与处理见 [Blanco-Cuaresma et al. (2014)](https://doi.org/10.1051/0004-6361/201323153)；基准星温度和重力的来源见 [Heiter et al. (2015)](https://doi.org/10.1051/0004-6361/201526319)。

[查线表](line_lists.md) · [工具与数据](README.md) · [首页](../README.md)
