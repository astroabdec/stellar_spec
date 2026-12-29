# 局部热动平衡与偏离

两篇论文研究同一颗星，用同一条铁线，测出的[等值宽度](../analysis/equivalent_width.md)也一样，为什么报出的铁丰度还会相差 [0.1 dex](../parameters/elemental_abundances.md)？
dex 表示以 10 为底的对数差。
相差 0.1 dex，意味着较高的铁氢比是较低的 $10^{0.1}\approx1.26$ 倍，也就是高约 26%。

**局部热动平衡**（local thermodynamic equilibrium，LTE）用当地温度、电子密度等求出[激发和电离分布](populations.md)。
一个大气层可以满足这套近似，同时接收到来自更深、更热区域的辐射。
因此，当地的辐射场可以偏离同温度黑体的辐射分布（普朗克分布）。

若辐射使能级上的粒子数明显偏离 LTE 预测，
就要考虑**非局部热动平衡**（non-local thermodynamic equilibrium，NLTE）。
用两种方法解释同一条观测谱线，所需的元素丰度可能不同。
把 LTE 丰度换算成相应 NLTE 丰度时要加的差值，叫**非局部热动平衡丰度修正**（NLTE abundance correction）。
论文里常简写成 *NLTE correction*。

比较论文时，先看方法一节和丰度表的列名、表注。
作者给的是 LTE 结果、加过修正的结果，还是直接用 NLTE 模型拟合的结果？
有些表把原始丰度和修正量分开列。
看到修正量，还要确认作者有没有把它计入最终丰度。

## 什么时候会偏离？

碰撞倾向于让能级布居接近当地的热平衡值。
在稀薄气体里，来自其他区域的辐射可能更有影响。
举例说，紫外光能使部分中性铁原子电离。
如果某条 Fe I 线下能级的粒子因此减少，其他条件相近时，这条线可能比 LTE 预测的弱。

**偏离系数**（departure coefficient）是第 $i$ 个能级的实际粒子数密度与当地 LTE 值之比：

$$
b_i=\frac{n_i}{n_i^{\mathrm{LTE}}}.
$$

例如， $b_i=0.8$ 表示这个能级的布居低了 20%，线深还要看上能级和源函数。

判断线深时，要分清三个量。
上能级布居决定自发发射的强弱。
这里把受激发射从吸收中扣除，计入净消光系数。
谱线源函数等于自发发射系数除以净消光系数。
最终看到的线深还取决于沿途各层的净消光、发射和连续谱。

<details>
<summary>为什么下能级少了 20%，线深未必少 20%？</summary>

设 $P_{ij}$ 是每个粒子从能级 $i$ 转到 $j$ 的速率，包含碰撞和辐射两部分。
稳态下忽略物质输运，流入和流出的粒子数相等，这叫**统计平衡**（statistical equilibrium）：

<div align="center">

$\displaystyle \sum_{j\ne i} n_j P_{ji}=n_i\sum_{j\ne i}P_{ij}.$

</div>

辐射速率取决于别处传来的光，光的传播又取决于各层的布居，所以这组方程要和[辐射转移](transfer.md)一起解。

设下、上能级为 $l,u$，统计权重为 $g_l,g_u$。
设 $\nu$ 为跃迁频率，光子能量与热能尺度之比为 $x=h\nu(kT)^{-1}$。
$h$ 为普朗克常数， $k$ 为玻尔兹曼常数， $T$ 为当地温度。
下面比较实际谱线与 LTE 的情形： $\chi_{\mathrm{line}}$ 是谱线净消光系数， $S_{\mathrm{line}}$ 是谱线源函数（发射系数除以净消光系数），
$B_\nu(T)$ 是温度 $T$ 的黑体在该频率的辐射强度。
若吸收与发射轮廓相同， $\chi_{\mathrm{line}}$ 正比于 $n_l-g_l g_u^{-1}n_u$。
第二项是受激发射：入射光能诱发上能级粒子发出同方向的光子。

在 LTE 中，谱线源函数等于黑体值，即 $S_{\mathrm{line}}=B_\nu(T)$。
由玻尔兹曼分布，

<div align="center">

$\displaystyle \frac{n_u^{\mathrm{LTE}}}{n_l^{\mathrm{LTE}}}=\frac{g_u}{g_l}e^{-x}.$

$\displaystyle \chi_{\mathrm{line}}^{\mathrm{LTE}}\propto n_l^{\mathrm{LTE}}(1-e^{-x}).$

</div>

把 $n_l=b_l n_l^{\mathrm{LTE}}$ 和 $n_u=b_u n_u^{\mathrm{LTE}}$ 代入净消光系数。
自发发射系数正比于上能级布居，所以在谱线轮廓不变时，发射系数变为 LTE 值的 $b_u$ 倍。
再用发射系数除以净消光系数，就得到源函数：

<div align="center">

$\displaystyle \frac{\chi_{\mathrm{line}}}{\chi_{\mathrm{line}}^{\mathrm{LTE}}} =\frac{b_l-b_u e^{-x}}{1-e^{-x}}.$

$\displaystyle \frac{S_{\mathrm{line}}}{B_\nu(T)} =\frac{b_u(1-e^{-x})}{b_l-b_u e^{-x}} .$

</div>

若两个偏离系数都是 0.8，净消光和自发发射系数都降至八成，源函数不变。
反过来，取 $b_l=0.8,\ b_u=1,\ x=4$，净消光约为 LTE 值的 0.796 倍，源函数约为普朗克函数的 1.256 倍。
上能级布居没有变，自发发射系数也没有变。

</details>

## 修正量往哪边加？

固定大气结构、跃迁数据和观测等值宽度，分别用 LTE 和 NLTE 计算重现这个面积所需的对数丰度 $A$。
这里约定

$$
\Delta_{\mathrm{NLTE}}=A_{\mathrm{NLTE}}-A_{\mathrm{LTE}}.
$$

假设甲文给出 LTE 丰度 6.50，乙文给出修正后的丰度 6.60。
若乙文对这条线采用的修正是 +0.10 dex，反推它原来的 LTE 结果就是 $6.60-0.10=6.50$。
若乙文只加了 +0.03 dex，两篇的 LTE 结果仍相差 0.07 dex，还要比较大气参数和原子数据。

修正表按元素、电离级、跃迁、恒星参数和线强给出修正量。
直接用 NLTE 模型拟合或已经修正过的丰度无需再加这一项。

同一颗星的不同谱线可能有不同的修正量。
若报告的是相对太阳的铁丰度 $[\mathrm{Fe/H}]$，还要核对太阳参考值。
按[方括号的定义](../parameters/elemental_abundances.md)，当目标星和太阳都从 LTE 换到 NLTE 时，铁丰度的变化是目标星的修正量减去太阳的修正量。

想查具体谱线的修正量，可以从[钠、镁和铝的修正表](https://doi.org/10.1051/0004-6361/202142195)入手。
再对照[极贫金属星中的锶](https://doi.org/10.1051/0004-6361/201220584)和 [H 波段的中性硅](https://doi.org/10.3847/1538-4357/833/2/137)，看各篇论文选了哪些恒星和谱线。
三篇论文的出处见[延伸阅读](../references.md#谱线物理与辐射转移)。

> **参考：** [Gerber et al. (2023)](https://doi.org/10.1051/0004-6361/202243673)，*Non-LTE radiative transfer with Turbospectrum* · [Amarsi et al. (2018)](https://doi.org/10.1051/0004-6361/201732546)，
> *Effective temperature determinations of late-type stars based on 3D non-LTE Balmer line formation*

查修正表时常要输入恒星的[有效温度](../parameters/temperature.md)和[表面重力](../parameters/gravity.md)。
这两个量怎样从观测中得到？

参见：[激发与电离](populations.md) · 栏目：[谱线物理](README.md) · [首页](../README.md)
