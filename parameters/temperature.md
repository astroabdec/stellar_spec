# 有效温度

太阳光球各层的温度不同，为什么参数表里只填一个数？
想象一个黑体，它每平方米每秒辐射的能量与恒星表面的平均值相同。
这个黑体的温度就是恒星的**有效温度**（effective temperature）。
把恒星表面的出射流量密度对波长积分，得到总流量：

$$
F_{\mathrm{bol}}=\sigma T_{\mathrm{eff}}^4 .
$$

这里 $\sigma$ 是斯特藩–玻尔兹曼常数。
表面总流量翻倍，有效温度只增加约 19%。
两颗星即使总流量相同，各波长分到的能量也可以不同。

## 光谱里哪里看得出温度？

组成和重力相近时，有效温度越高，恒星通常越蓝，蓝光相对红光越强。
星际尘埃对蓝光的消光通常更强，透过尘埃看到的恒星就偏红。
这叫**星际红化**（interstellar reddening）。
若直接用这种颜色查温度，结果往往偏低。

把连续谱归一化后，颜色信息大多丢了，谱线却仍能测温。
改变模型的有效温度，各层气温也会变，随之改变的是能吸收特定波长的粒子数。
以巴耳末线为例，只有处在[第二能级的中性氢](../physics/populations.md)才能吸收。
对有效温度接近太阳的恒星，升温会让更多中性氢处在第二能级，线翼吸收通常增强。
到了氢大量电离的高温下，这个趋势就会逆转。

线翼有多宽还取决于周围粒子的扰动。
中性氢原子之间的碰撞和带电粒子的电场都能使氢线展宽。
改变[表面重力](gravity.md)会改变气体压强和粒子密度，所以即便温度相同，线翼也可能不同。

## 手上有哪些观测？

| 手头的数据 | 可以怎样估温度？ | 先检查什么？ |
| --- | --- | --- |
| 角直径与地球处的总流量 | 把接收到的能量折算到恒星表面 | 角直径是否已考虑临边昏暗，流量是否改正了星际消光 |
| 多波段测光 | 用颜色与温度的经验关系，或用**红外流量法**（infrared flux method，IRFM）由总流量与红外单色流量密度之比估算温度 | 标定适用的颜色、金属度和重力范围；红化会让恒星显得偏冷 |
| 归一化的巴耳末线 | 对约 4500–8000 K 的许多矮星和巨星，拟合 Hα、Hβ 等线翼 | 宽线翼会占掉连续谱窗口；较热恒星还需考虑重力影响 |
| 多条 Fe I 线 | 让逐线铁丰度对下能级激发能的趋势接近零，称为激发平衡 | 线表误差、混合线和 NLTE 效应也能造成斜率 |

<details>
<summary>为什么要量角直径？</summary>

设距离为 $D$，半径为 $R$。
这里的 $\theta$ 是以弧度表示的角直径，约为 $2RD^{-1}$，不是角半径。
把总光度 $L=4\pi R^2F_{\mathrm{bol}}$ 摊到半径为 $D$ 的球面上，地球处收到的消光改正后总流量就是 $f_{\mathrm{bol}}=F_{\mathrm{bol}}(RD^{-1})^2$，于是

<div align="center">

$\displaystyle T_{\mathrm{eff}}=\sqrt[4]{\frac{4f_{\mathrm{bol}}}{\sigma\theta^2}}.$

</div>

把角半径误当角直径代入，算出的温度会偏高约 41%。

</details>

<details>
<summary>高激发能的线给出偏高的铁丰度，该往哪个方向试温度？</summary>

只看形成条件相近的中性铁弱线。
设 $\epsilon$ 为铁氢数比， $E_i$ 为第 $i$ 条线的下能级激发能， $W_i$ 是它的等值宽度， $k$ 为玻尔兹曼常数。
把每条线自身的跃迁强度、配分函数和电离比例等因素收进 $K_i$，并暂把它们视为不随所试温度变化的常数，
只保留[激发分布](../physics/populations.md)对线间差异的影响，得到

<div align="center">

$\displaystyle W_i\simeq K_i\epsilon\exp\!\left(-\frac{E_i}{kT}\right).$

</div>

设实际激发温度是 $T_\star$，分析用的温度是 $T_m$。
令模型和观测的等值宽度 $W_i$ 相等，两边取常用对数，消去 $K_i$，得到

<div align="center">

$\displaystyle \log_{10}\epsilon_i-\log_{10}\epsilon_\star= \frac{E_i}{k\ln 10}\left(T_m^{-1}-T_\star^{-1}\right).$

</div>

以 $E_i$ 为横轴、逐线得到的 $\log_{10}\epsilon_i$ 为纵轴，右边随 $E_i$ 线性变化，斜率正比于 $T_m^{-1}-T_\star^{-1}$。

在这里固定电离比例的近似下，模型偏冷时，高激发能线相对于低激发能线偏弱。
为了拟合同一个观测面积，得给高激发能线多加些铁。
于是激发能越高，推得的丰度越高，图上就出现了正斜率。
看到正斜率，可以先试温度更高的一组大气模型；看到负斜率，则试温度更低的模型。

真实谱线来自不同深度，还受电离、混合线和非局部热动平衡影响，不能把上式的单层温度直接当成有效温度。

<p align="center">
  <img src="../assets/figures/excitation_balance.png" alt="Fe I 线丰度对下能级激发能作图的三种斜率示意：模型偏冷给正斜率，温度相当时近乎水平，模型偏热给负斜率" width="700"><br>
  <sub>示意图，本仓库自绘</sub>
</p>

</details>

回到归一化的 HARPS 太阳光谱。
它保留了巴耳末线翼，却没有保留恒星的绝对总流量。
若测温方法需要后者，还得找测光或流量定标数据。

> **参考：** [Heiter et al. (2015)](https://doi.org/10.1051/0004-6361/201526319)，*Gaia FGK benchmark stars: Effective temperatures and surface gravities* · [Casagrande et al. (2010)](https://doi.org/10.1051/0004-6361/200913204)，*An absolutely calibrated T<sub>eff</sub> scale from the infrared flux method. Dwarfs and subgiants* · [Amarsi et al. (2018)](https://doi.org/10.1051/0004-6361/201732546)，*Effective temperature determinations of late-type stars based on 3D non-LTE Balmer line formation*

栏目：[恒星参数](README.md) · [首页](../README.md)
