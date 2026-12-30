# 同一条太阳铁线，三份光谱有多大差别？

先看下面这张图上半部分的蓝实线和红点线。
太阳 Fe I 615.162 nm 附近，合成光谱的吸收比 HARPS 观测更深。
如果换一份太阳观测，这个差别还那么明显吗？

<p align="center">
  <img src="../assets/figures/profile_comparison.png" width="760" alt="上图叠加 HARPS、NARVAL 和 Turbospectrum 的太阳铁线。下图为 HARPS 分别减去另两份光谱，观测减合成的残差在蓝翼为正，在部分红翼为负。"><br>
  <sub>数据来源：<a href="https://www.blancocuaresma.com/s/benchmarkstars">Gaia FGK 基准星光谱库</a>，2025 目录；本仓库自绘。</sub>
</p>

图的下半部分以 HARPS 为参照，逐点计算**残差**：HARPS 的归一化流量减去另一份光谱的归一化流量。
红点线在 615.157 nm 处约为 +0.020，表示合成光谱在蓝翼吸收更深；
到 615.172 nm 处约为 −0.006，反而是 HARPS 的吸收更深。
只看最低点会错过这次符号变化。

<div align="center">

| 光谱来源 | 最低点所在波长（nm） | 最低归一化流量 | 半峰全宽（pm） | 等值宽度（mÅ） |
| --- | ---: | ---: | ---: | ---: |
| HARPS 观测 | 615.162 | 0.7718 | 20.19 | 48.07 |
| NARVAL 观测 | 615.163 | 0.7584 | 19.74 | 50.95 |
| Turbospectrum 合成 | 615.162 | 0.7554 | 19.65 | 51.88 |

</div>

合成光谱与 HARPS 的等值宽度相差 3.81 mÅ，与 NARVAL 只差 0.93 mÅ。
两份观测本身就相差 2.89 mÅ（各差值由未舍入的积分结果计算）。
这两次观测的差值不能当作仪器的系统误差，也不足以给合成程序排名。

如果调节铁丰度，让合成谱和 HARPS 的吸收面积相等，两侧线翼的残差也会消失吗？
[太阳铁线反演练习](iron_abundance.md#面积吻合轮廓也吻合吗)用 SPECTRUM 重新合成了这条线。
这里的 51.88 mÅ 来自光谱库中的 Turbospectrum 合成谱，不能直接代入那组生长曲线。

## 怎样复算？

下载下列三个文件。
文件名中的 `R42K` 表示分辨本领为 42 000，`Norm` 表示已归一化。

> **数据来源：** [HARPS 观测](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.txt.gz) · [NARVAL 观测](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_NARVAL_1_R42KNorm.txt.gz) · [Turbospectrum 合成光谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_synthetic_turbospectrum_R42KNorm.txt.gz)。
> 光谱库说明见[基准星与光谱库](../resources/benchmarks.md)。

1. **对齐波长。**
   将 `waveobs` 四舍五入到 0.001 nm，筛选 615.132–615.192 nm，含两端。
   三份各有 61 个采样点。
   核对原始波长逐行相同后再相减，保留 `flux` 的原始精度。
2. **量宽度。**
   找到最低流量，把它与 1 的平均值作为半深处的流量。
   从最低点分别向左右找第一次跨过该值的两个相邻采样点，线性插值求交点。
   两交点的波长差乘 1 000，把 nm 换成 pm。
   以 HARPS 为例，半深处的流量约为 0.8859。
3. **量面积。**
   用[梯形法](../tutorials/README.md#换成太阳光谱)对 $1-f$ 积分，波长以 nm 计，结果乘 10 000 得 mÅ。
   这里测的是整个窗口的吸收面积，包含邻线的贡献。

表中最低点取自离散采样，未拟合线心。
NARVAL 的最低点偏了一个采样间隔，先用邻近多条线检查[波长参考系](../analysis/frames.md)和相对位移。
小幅错位也会让两侧残差异号。
表中小数位便于复算，测量精度还取决于噪声和连续谱的位置。

也可以按[绘图环境说明](../scripts/figures/README.md)运行[轮廓对照脚本](../scripts/figures/make_profile_comparison.py)。
脚本会下载原始文件，输出表中各量并绘图。

> **参考：** [基准星光谱库的处理流程与第三版论文](../references.md#太阳练习的数据来源)。

[下一步：换一种归一化方法](normalization.md) · [动手练习](README.md#对照实验) · [首页](../README.md)
