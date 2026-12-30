# 投影自转速度

想象恒星赤道的一侧转向我们，另一侧转离我们。
一边的谱线偏蓝，一边偏红。
望远镜把整个星面的光收在一起，得到的谱线就宽了。

光谱拟合常给出**投影自转速度**（projected rotational velocity） $v_{\mathrm{eq}}\sin i$，简写为 $v\sin i$。
$v_{\mathrm{eq}}$ 是赤道线速度， $i$ 是自转轴与视线的夹角。
若正对着自转极，赤道转得再快，沿视线的分量也很小。

## 两种自转速度，同一个投影

<div align="center">

| 赤道线速度 | 倾角 | 投影自转速度 |
| ---: | ---: | ---: |
| $20\ \mathrm{km\ s^{-1}}$ | 90° | $20\ \mathrm{km\ s^{-1}}$ |
| $40\ \mathrm{km\ s^{-1}}$ | 30° | $20\ \mathrm{km\ s^{-1}}$ |

</div>

只测得 $20\ \mathrm{km\ s^{-1}}$，无法从这两种情形中挑出一个。
若另有自转周期 $P$ 和半径 $R$，在各纬度角速度相同的刚体自转近似下，可用赤道周长和周期交叉检查：

$$
v_{\mathrm{eq}}=\frac{2\pi R}{P},\qquad v\sin i=v_{\mathrm{eq}}\sin i.
$$

由星斑得到的周期可能对应特定纬度。

<details>
<summary>动手检查：半径和周期能排除哪一种解释？</summary>

设一颗模拟恒星的半径为 690 000 km，自转周期为 2 天。
一天有 86 400 秒，赤道速度约为 $2\pi\times690000/(2\times86400)=25.1\ \mathrm{km\ s^{-1}}$。
若测得 $v\sin i=20\ \mathrm{km\ s^{-1}}$，则 $\sin i\approx0.80$，按常用的 0°–90° 范围取 $i\approx53°$。
若测得 $30\ \mathrm{km\ s^{-1}}$，反推的正弦值会超过 1。
此时先复查半径、周期、仪器展宽和测量误差。

</details>

## 为什么不直接量半峰全宽？

先选几条混合较少的金属线，用大气模型和线表[算出预测光谱](../analysis/fitting.md)，即**合成光谱**（synthetic spectrum）。
仪器的响应曲线乘在流量上，影响背景高低；**仪器轮廓**（instrumental profile，
即线扩散函数 line spread function，LSF）描述单色光在相邻波长上的分布，直接影响线宽。

用观测对应的仪器轮廓对合成光谱做卷积，再比较不同自转和宏观湍流组合的线心与两翼。
自转展宽还取决于星面亮度怎样从中心向边缘变化。
两条半峰全宽相同的轮廓，翼部仍可能不同。

如果从零到每秒几千米的模型在观测噪声内都能解释数据，报告允许的范围或上限更合适。
测量下限还取决于信噪比和其他展宽机制，不能仅由仪器的分辨本领确定。

手里若是互相关曲线，可以先用[一条高斯线算出模板自身贡献的峰宽](../analysis/broadening_function.md#峰里还带着模板的形状)。
再决定观测允许多快的自转。

<details>
<summary>自转展宽核为什么像半个椭圆？</summary>

先只看亮度均匀的圆盘。
每条竖带内各点的视向速度相同；这条带有多亮、有多高，就决定了轮廓在相应速度处占多大权重。

把恒星投影圆盘半径取为 1，令自转轴在天球上的投影竖直。
这里速度远小于光速，可用低速多普勒关系把视向速度看成速度轴上的位移。
刚体自转时，横坐标为 $x$ 的整条竖带都有同一个视向速度 $v=Vx$，其中 $V=v_{\mathrm{eq}}\sin i\gt 0$。
竖带长 $2\sqrt{1-x^2}$。
若星面亮度均匀、各处谱线形状相同，用竖带面积除以圆盘面积 $\pi$，再由 $\mathrm dx=V^{-1}\mathrm dv$ 换成速度分布：

<div align="center">

$\displaystyle x=vV^{-1},\quad -1\le x\le1 .$

$\displaystyle K(v)=\frac{2}{\pi V}\sqrt{1-x^2}.$

</div>

区间外 $K=0$。
若边缘较暗，可用线性临边昏暗律：

<div align="center">

$\displaystyle I(\mu)=I(1)(1-\epsilon+\epsilon\mu).$

</div>

这里 $I$ 是连续谱强度， $\epsilon$ 控制边缘变暗的程度，通常取 $0\le\epsilon\le1$；
$\mu=\sqrt{1-x^2-y^2}$ 是表面法线与视线夹角的余弦， $y$ 为竖直坐标。
沿带积分，常数项仍给出带长， $\mu$ 的积分则是半圆面积 $\tfrac{\pi}{2}(1-x^2)$。
固定 $x$ 的竖带亮度正比于 $2(1-\epsilon)\sqrt{1-x^2}+\tfrac{\pi}{2}\epsilon(1-x^2)$。
对全盘积分，利用 $\int\mu\ \mathrm dA=\frac{2\pi}{3}$，总亮度为 $\pi I(1)(1-\tfrac13\epsilon)$。
把竖带亮度除以总亮度和 $V$，得

<div align="center">

$\displaystyle K(v)=\frac{2(1-\epsilon)\sqrt{1-x^2}+\tfrac{\pi}{2}\epsilon(1-x^2)} {\pi V(1-\tfrac13\epsilon)} .$

</div>

这里 $K(v)$ 已按 $\int_{-\infty}^{\infty}K(v)\ \mathrm dv=1$ 归一化。
令 $\epsilon=0$ 就回到第一式。
若局部谱线形状本身随位置明显变化，需要在星面上分别计算，再叠加各处的谱线。

</details>

> **参考：** Gray 的 [*The Observation and Analysis of Stellar Photospheres*](https://doi.org/10.1017/9781009082136)，其中讨论了恒星光球的速度场与线形。

参见：[微观与宏观湍流](turbulence.md) · 栏目：[恒星参数](README.md) · [首页](../README.md)
