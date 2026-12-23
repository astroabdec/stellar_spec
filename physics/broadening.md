# 谱线展宽

即使能把望远镜和恒星之间的相对运动完全扣掉，谱线仍有宽度。同一跃迁的吸收或发射信号在波长上铺开，叫**谱线展宽**（line broadening）。要判断宽度从哪里来，先看[线芯和线翼](../basics/identification.md)。

| 机制 | 在轮廓上找什么？ | 怎样交叉检查？ |
| --- | --- | --- |
| 热运动 Thermal Doppler broadening | 沿视线的热速度分量近似服从高斯分布，主要影响线芯 | 温度相同，质量小的粒子速度分布较宽 |
| 自然与碰撞展宽 Damping | 能级寿命有限及碰撞都能产生延伸较远的翼 | 对强线检查阻尼常数、当地粒子密度和压强 |
| 微观湍流 Microturbulence | 一维模型中增加局部多普勒宽度 | 看强弱线推得的丰度是否一致 |
| 自转与宏观湍流 Rotation and macroturbulence | 不同表面区域的谱线错开后叠加 | 比较多条孤立线的完整轮廓 |
| 仪器展宽 Instrumental broadening | 仪器把单色光分散到相邻的波长位置 | 查看同一波段的标定线或仪器线扩散函数 |

## 展宽会把面积也变大吗？

把同一条谱线平移不同距离，再加权叠起来，叫**卷积**（convolution）。每个位移占多大权重，由**卷积核**（convolution kernel）给出。例如，用仪器轮廓作核，原本窄而深的孤立吸收线会变宽、变浅。若连续谱平坦，核的积分为 1，窗口也足够宽，等效宽度保持不变。[太阳铁线的两份观测产品](../basics/resolution.md)就接近这种情况。

微观湍流作用在谱线形成过程中。对于线心已饱和的吸收线，增加局部多普勒宽度能让原本吸收较弱的两侧吸收更多光，等效宽度也可能增加。若看到面积改变，先检查积分窗口、连续谱和邻线，再考虑这类物理效应。

## 哪些宽度可以相加？

若恒星本身的线形和仪器轮廓都是高斯形，两者卷积后，半高全宽的平方相加。例如本征半高全宽为 $4\ \mathrm{km\ s^{-1}}$，仪器为 $3\ \mathrm{km\ s^{-1}}$，观测到的是 $5\ \mathrm{km\ s^{-1}}$。自转轮廓和明显的阻尼翼都偏离高斯形，直接套这个算法会有偏差。几种宽度定义的换算见[术语表](../glossary.md#符号与宽度)。

<details>
<summary>从粒子速度到高斯、洛伦兹和沃伊特轮廓</summary>

在温度 $T$ 的热平衡气体中，质量为 $m$ 的粒子沿视线的热速度 $v$ 服从高斯分布。这里用速度作横轴，采用低速近似：速度远小于光速，波长位移与速度近似成正比。由能量均分，每个平动自由度平均分到 $\tfrac12 kT$ 的能量，所以视线方向的 $\tfrac12 m\langle v^2\rangle=\tfrac12 kT$，其中尖括号表示平均， $k$ 是玻尔兹曼常数。扣掉整体运动，速度的标准差为 $\sigma=\sqrt{kT m^{-1}}$，方差就是 $\sigma^2$。归一化的高斯轮廓为

$\displaystyle G(v)=\frac{1}{\sqrt{2\pi}\sigma}\exp\left(-\frac{v^2}{2\sigma^2}\right).$

令 $G(v)$ 等于峰值的一半，两边取对数得 $v^2=2\sigma^2\ln2$。两个交点的间距就是半高全宽 $2\sqrt{2\ln2}\ \sigma$。两个独立速度偏移相加，方差相加；两者若都是高斯形，合成后仍是高斯形，半高全宽的平方自然也相加。

有限能级寿命和某些碰撞过程会使辐射振荡逐渐衰减。指数衰减对应的功率轮廓是**洛伦兹轮廓**，以 $\gamma$ 表示半高处的半宽（它与 $v$ 同单位），归一化为：

$\displaystyle L(v)=\frac{\gamma}{\pi(v^2+\gamma^2)},\qquad V(v)=\int_{-\infty}^\infty G(u)L(v-u)\ \mathrm du .$

右式把各群粒子的洛伦兹轮廓按视向速度 $u$ 平移，再按速度分布加权求和。这种运算叫卷积，得到的 $V$ 叫**沃伊特轮廓**（Voigt profile）。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/f/fc/VoigtPDF.svg/500px-VoigtPDF.svg.png" alt="四条面积相同的轮廓曲线，品红色高斯轮廓远翼下降最快，红色洛伦兹轮廓的远翼最强" width="430"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:VoigtPDF.svg">Shiyu Ji，沃伊特轮廓</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a></sub>
</p>

把横轴看作相对线心的速度，纵轴表示单位速度区间内的相对权重。品红线是纯高斯轮廓，红线是纯洛伦兹轮廓，蓝线和绿线兼有两种展宽。看远离线心的两端，洛伦兹轮廓按 $v^{-2}$ 衰减，比高斯轮廓下降得慢。图中画的是展宽轮廓。要得到观测流量，还要计算辐射转移。

</details>

<details>
<summary>卷积展宽在什么条件下保持等效宽度不变？</summary>

令吸收深度 $d(\lambda)=1-f_\lambda$，平滑核 $K$ 描述仪器怎样把一个波长的信号分到邻近波长。平坦连续谱下，观测到的吸收深度就是 $K$ 与 $d$ 的卷积。若核的积分为 1，平坦连续谱经过平滑仍为 1。对整条线积分并交换积分顺序：

$\displaystyle \int (K\ast d)(\lambda)\ \mathrm d\lambda =\int d(u)\left[\int K(\lambda-u)\ \mathrm d\lambda\right]\mathrm du =\int d(u)\ \mathrm du .$

方括号内恰好等于 1。若窗口截去了展宽后的线翼，内层积分就可能小于 1。

</details>

> **参考：** [Gray, *The Observation and Analysis of Stellar Photospheres*](https://www.cambridge.org/highereducation/books/the-observation-and-analysis-of-stellar-photospheres/67B340445C56F4421BCBA0AFFAAFDEE0)

如果仪器和速度场都能解释线宽，线强却一直对不上，还可以检查[能级布居是否偏离 LTE](lte.md)。

[微观与宏观湍流](../parameters/turbulence.md) · [投影自转速度](../parameters/rotation.md) · [谱线物理](README.md) · [首页](../README.md)
