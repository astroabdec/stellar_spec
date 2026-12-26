# 视向速度

两颗星各有一条铁线向红端移了 0.05 nm。它们远离我们的速度相同吗？还得看这两条线原来的波长。

**视向速度**（radial velocity，RV）是速度沿视线的分量，记作 $v_r$，约定远离观测者为正。运动引起的波长变化叫**多普勒效应**。设 $\lambda_0$ 为静止波长， $\lambda_{\mathrm{obs}}$ 为同一标度下的观测波长。若位移全由运动引起，速度远小于光速 $c$ 时，

$$
v_r\simeq c\frac{\lambda_{\mathrm{obs}}-\lambda_0}{\lambda_0}.
$$

取 $c\approx299\ 792\ \mathrm{km\ s^{-1}}$。若两条线原来分别在 500 和 600 nm，同样向红端移动 0.05 nm，前者对应约 $+30\ \mathrm{km\ s^{-1}}$，后者约 $+25\ \mathrm{km\ s^{-1}}$。这里 $\mathrm{s^{-1}}$ 读作“每秒”，正号表示远离。

**换你来预测。** 假设 500 nm 的线因恒星运动红移了 0.05 nm。同一颗星上 600 nm 的线应红移多少？两条线的相对位移相同，所以应为 $600\times0.05/500=0.06$ nm。若两条线实际都移动了 0.05 nm，先检查波长零点、混合线和线心测量，别急着平均两个速度。

## 怎样利用多条谱线测速度？

选一份速度零点已知的参考光谱作为**模板**（template）。把模板逐步向红端或蓝端移动。每移一步，都在同一批波长上比较两份光谱，看线心和两翼能否同时对齐。

**互相关函数**（cross-correlation function，CCF）记录两组信号的对应程度怎样随相对位移变化。这里用归一化互相关：把各自减去平均值后的流量逐点相乘、求和，再除以两组起伏各自平方和的开方之积。这样，两个凹口对齐时，两个负数相乘，给总和添一项正值。

画图时，横轴是给模板施加的试探速度，纵轴是无量纲的相关系数。若模板合适、只有一个清楚的主峰，峰顶的横坐标就是相对速度的估计值。峰高反映两份光谱在该位移下的相似程度。有些程序用正权重标出吸收线位置，直接把这些位置上的观测流量加起来，最吻合时反而出现谷底。

[手算五个点，再从互相关峰推到速度误差](../analysis/ccf.md) · [哪些像素最有助于测速度？](../analysis/velocity_precision.md)

选择与目标温度、重力和组成相近的模板，遮掉坏点和地球大气吸收。分波段计算速度，检查不同波段是否一致。若出现两个清晰的峰，先检查模板、重复曝光和双星的可能性。

## 这是谁相对谁的速度？

上例的 $+30\ \mathrm{km\ s^{-1}}$ 属于输入波长所在的参考系。若文件已经移到恒星静止系，重新测得接近零很正常。用最低点读出的速度只适合粗估。

即使波长定标准确，线心也会受恒星本身影响。光从恒星表面传到远处，波长变长，产生**引力红移**（gravitational redshift）。太阳光球中，朝向我们的上升气流通常比下沉气流更亮，合起来看，许多吸收线会偏蓝，称为**对流蓝移**（convective blueshift）。蓝移量随谱线而变。

> **参考：** [Blanco-Cuaresma et al. (2014b)](https://doi.org/10.1051/0004-6361/201323153)，*The Gaia FGK benchmark stars: High resolution spectral library*

## 多次观测能看出什么？

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/Doppler_Shift_vs_Time.svg/500px-Doppler_Shift_vs_Time.svg.png" alt="视向速度随时间周期性变化的示意图，两次相邻峰值相隔约两年，速度半振幅约为每秒一米" width="460"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:Doppler_Shift_vs_Time.svg">Cosmogoblin，视向速度随时间变化的示意图</a> · <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a></sub>
</p>

在同一参考系下，把每次测得的视向速度按观测时间画出来。图中相邻两个峰相隔约两年，这就是一个周期。最高和最低速度之差的一半叫**半振幅**，图中为 $K\simeq1\ \mathrm{m\ s^{-1}}$。恒星绕系统质心运动能产生这样的周期信号。

要判断是否有行星，还要排查**星斑**（starspot）。只考虑亮度差，暗斑转到朝向我们运动的一侧时，蓝移部分的光减少，整条线的重心就偏红；转到远离我们的一侧时，偏移方向反过来。

[波长标度与速度修正](../analysis/frames.md) · [投影自转速度](rotation.md) · [恒星参数](README.md) · [首页](../README.md)
