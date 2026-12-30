# 恒星光谱分析软件怎么选？

做**光谱分析**（spectral analysis）时，先确定测量目标，再选软件。
只想知道太阳铁线的等值宽度？
用[电子表格](../tutorials/README.md#怎样测量吸收线的等值宽度)就能量。
想知道什么样的铁丰度能重现这条线？
那就要决定用哪些数据约束模型：只用吸收面积，还是同时利用线心和线翼的形状？

## 按手里的数据选第一步

| 你想做什么？ | 可以从哪里开始？ | 第一次运行时检查什么？ |
| --- | --- | --- |
| 打开一条观测谱，试调连续谱，再测视向速度 | [iSpec 图形界面与 Python 脚本](ispec.md) | 先认出钠双线，检查波长单位、参考系和归一化状态 |
| 在 Python 中选几段谱线，拟合谱线轮廓 | [PySME](https://pysme-astro.readthedocs.io/en/latest/) | 只放开一个丰度参数，检查拟合掩膜、模型大气和线翼残差 |
| 用现成的合成光谱拟合流程测恒星大气参数 | [FASMA-synthesis](https://doi.org/10.21105/joss.02048) | 先核对所选模型网格、拟合波段和参数范围，记录它调用的 MOOG 版本 |
| 反复改变元素丰度，计算同一波段的光谱 | [Korg](https://ajwheeler.github.io/Korg.jl/stable/)（Julia 或 Python） | 核对输入丰度标度和波长单位，保存连续谱与合成流量 |

只想比较连续谱？
先看[逐谱级拟合与拼接谱归一化](../analysis/normalization.md#如何选择归一化方法)。
选用哪一种方法，取决于还有没有原始谱级和参考光源观测。

## 为什么两套软件都写着 MOOG？

分析软件负责组织输入、选取波段和调整参数。
[光谱合成程序](synthesis_codes.md)根据给定的大气结构和跃迁数据计算光谱。
iSpec 可以调用 MOOG，FASMA-synthesis 也使用 MOOG。
即使二者调用同一版本，采用不同的连续谱、线表或像素权重，也可能得到不同的铁丰度。

**第一次对照时，先关掉参数优化。**
任选一段铁线，给定相同的恒星参数和丰度，保存两套软件算出的光谱。
若此时轮廓已经不同，先查输入文件和展宽。
若轮廓一致，放开铁丰度后结果才分开，再查拟合窗口、权重和收敛条件。

## 怎样看待版本和耗时？

把软件版本、合成程序版本和数据版本分开记录。
比较执行时间时，用同一台机器、同一波段、相同采样和线程数，分别记录首次运行与重复计算耗时。

> [!IMPORTANT]
> **PySME 版本与非局部热动平衡计算**
>
> 根据 [PySME 官方说明](https://pysme-astro.readthedocs.io/en/latest/)，v0.4.151 至 v1.1.0 在 SMElib 丢弃不支持的电离级跃迁时，
> 可能将 NLTE 偏离系数分配给错误的跃迁。
> 维护者建议升级至 v1.1.1 或更高版本，重新运行受影响的 NLTE 计算。
> 这个问题不影响 LTE 合成。

> **参考：** iSpec 的分析方法见 [Blanco-Cuaresma et al. (2014b)](https://doi.org/10.1051/0004-6361/201423945)，PySME 的拟合方法见 [Wehrhahn et al. (2023)](https://doi.org/10.1051/0004-6361/202244482)。
> FASMA 2.0 的方法见 [Tsantaki et al. (2020)](https://doi.org/10.21105/joss.02048)。
> 选择合成程序时，可查 [iSpec 合成手册](https://www.blancocuaresma.com/s/iSpec/manual/usage/synthesis)。

参见：[合成程序](synthesis_codes.md) · 栏目：[工具与数据](README.md) · [首页](../README.md)
