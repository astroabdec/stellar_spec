# 吸收、发射与辐射转移

一团钠蒸气放在暗背景前，可以看到亮线。
把它移到明亮的连续光源前，亮线可能变成暗线。
决定明暗的，除了气体能截住多少光，还要看它沿着视线补回多少光。

**辐射转移**（radiative transfer）研究辐射沿路径怎样随吸收、发射和散射而变化。
先只沿一个方向、在一个波长上看。

## 先看一层气体

吸收和散射把光从原来的光束中移走，合称**消光**（extinction）。
这里用**不透明度**（opacity） $\kappa_\lambda$ 表示每单位质量的消光截面。
乘以气体密度 $\rho$，就得到每单位长度的消光系数 $\chi_\lambda$。
从入口起沿光路量出距离 $s$，把沿途的消光累加起来，就得到无量纲的**光深**（optical depth） $\tau_\lambda$：

$$
\chi_\lambda=\rho\kappa_\lambda,\qquad
\mathrm d\tau_\lambda=\chi_\lambda\,\mathrm ds .
$$

例如， $\kappa_\lambda$ 用 $\mathrm{cm^2\ g^{-1}}$， $\rho$ 用 $\mathrm{g\ cm^{-3}}$，则 $\chi_\lambda$ 用 $\mathrm{cm^{-1}}$。
原光束直接穿过气层的比例为 $e^{-\tau_\lambda}$。
光深为 1 时，约有 37% 直接穿过；光深增到 2 时，只剩约 14%。

气体本身会发光，还能把别处的光散射进视线。
**源函数**（source function） $S_\lambda$ 是发射系数与消光系数之比，和辐射强度的单位相同。
假设它沿这段路径不变，出射强度为

$$
I_{\mathrm{out}}=I_{\mathrm{in}}e^{-\tau_\lambda}+S_\lambda(1-e^{-\tau_\lambda}).
$$

右边第一项来自背景，第二项来自气层。
气层越厚（即 $\tau_\lambda\gg1$），第一项越接近零，出射强度就趋近 $S_\lambda$；所以 $S_\lambda$ 可以读成气层厚到看不见背景时能给出的光强。
令背景强度为 1，线心光深为 1，附近连续谱能自由穿过：

<div align="center">

| 线心源函数 | 出射强度 | 看到什么？ |
| ---: | ---: | --- |
| 0.5 | 0.684 | 吸收线 |
| 1.0 | 1.000 | 线消失了，钠还在 |
| 1.5 | 1.316 | 发射线 |

</div>

## 把气层叠起来

真实恒星大气的源函数随深度和波长变化。
越深的地方，光要穿过的物质越多，直接到达表面的机会越小。
光球中许多谱线的线心不透明度高，沿视线向内走，较早就积累到约为 1 的光深。

在太阳光球里，这些线心主要来自较高的气层。
那里的源函数往往比连续谱形成处的小，线心就显得暗。
散射很强时，其他位置传来的光也会影响源函数，不能简单地把线心亮度换成当地温度。

<details>
<summary>从一小段光路推到出射强度：为什么常说光来自光深约为 1 的地方？</summary>

固定波长，暂时省略下标。
沿光传播方向走一小段 $\mathrm ds$，原光束损失 $\chi I\ \mathrm ds$，又从发射和散射得到 $j\ \mathrm ds$。
$I$ 是沿该方向的辐射强度， $\chi$ 是单位长度的消光系数， $j$ 是每单位路程添入的强度。
于是

<div align="center">

$\displaystyle \frac{\mathrm d I}{\mathrm ds}=-\chi I+j,\qquad S=j\chi^{-1}.$

</div>

从入口沿光路累积光深 $t$，有 $\mathrm dt=\chi\ \mathrm ds$。
两边除以 $\chi$，移项，再乘以积分因子 $e^t$，左边恰好是乘积 $e^tI$ 对 $t$ 的导数：

<div align="center">

$\displaystyle \frac{\mathrm dI}{\mathrm dt}+I=S,\qquad \frac{\mathrm d}{\mathrm dt}(e^tI)=e^t S.$

</div>

从入口积到总光深 $T$，再除以 $e^T$，得到

<div align="center">

$\displaystyle I(T)=I(0)e^{-T}+\int_0^T S(t)e^{-(T-t)}\ \mathrm dt .$

</div>

这种保留源函数待定的解叫**形式解**。
若 $S$ 恒定，积分就是 $S(1-e^{-T})$，回到了上面那团钠蒸气。

现在把恒星大气近似成平行的薄层。
原来的 $t$ 沿出射光线从底部向上增加，垂直光深 $\tau$ 却从表面向内增加。
用 $\mu$ 表示视线与向外法线夹角的余弦，出射光线满足 $0<\mu\le1$。
从当前气层到表面还剩的视线光深为

<div align="center">

$\displaystyle T-t=\frac{\tau}{\mu},\qquad \mathrm dt=-\frac{\mathrm d\tau}{\mu}.$

</div>

入口对应 $\tau=\mu T$，出口对应 $\tau=0$。
交换积分上下限，恰好抵消负号。
假设源函数与方向无关，表面外没有入射辐射。
取半无限大气极限，底部的背景项消失，表面出射强度为

<div align="center">

$\displaystyle I(0,\mu)=\int_0^\infty S(\tau)\exp\left(-\frac{\tau}{\mu}\right)\frac{\mathrm d\tau}{\mu}.$

</div>

若源函数随深度线性变化，写成 $S(\tau)=a+b\tau$，其中 $a$ 是表面值， $b$ 是斜率。
令 $u=\tau\mu^{-1}$。
代换后，积分拆成 $a\int_0^\infty e^{-u}\ \mathrm du+b\mu\int_0^\infty u e^{-u}\ \mathrm du$。
这两个积分都等于 1，所以

<div align="center">

$\displaystyle I(0,\mu)=a+b\mu=S(\tau=\mu).$

</div>

这就是 **Eddington–Barbier 关系**。
日面中心对应垂直深度 1，斜看时对应更浅的层。
源函数有明显曲率时，这种对应只是近似；即使线性，光也来自一段深度范围。

这也解释了[日面中心和全日面光谱](../tutorials/README.md#换成太阳光谱)的区别。
在线性源函数假设下，日面中心的强度为 $I(0,1)=S(1)$。
要算恒星表面单位面积向外的通量，还要把各方向的强度按投影加权：

<div align="center">

$\displaystyle F=2\pi\int_0^1 I(0,\mu)\mu\,\mathrm d\mu=\pi S(2/3).$

</div>

换算为地球上收到的绝对流量时，还要考虑恒星半径和距离。

> **参考：** [Paletou (2018)](https://doi.org/10.1515/astro-2018-0018)，*On Milne–Barbier–Unsöld relationships*

</details>

为什么偏偏在这个波长，气体能截住更多光？
要看有多少粒子处在能吸收这些光子的能级上。

> **参考：** Rutten 的 [*Radiative Transfer in Stellar Atmospheres*](https://robrutten.nl/Radiative_Transfer.html)，其中辐射转移方程与源函数是重点。

参见：[恒星大气](atmosphere.md) · 栏目：[谱线物理](README.md) · [首页](../README.md)
