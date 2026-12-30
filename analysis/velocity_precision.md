# 哪些像素最有助于测速度？

把一条对称吸收线向右挪一点。
原来正对谷底的像素几乎没变，左右两翼却一边变亮、一边变暗。
线心的位置是我们想测的量，位置变化留下的信号却往往在线翼最明显。

在相同条件下反复观测，测出的视向速度有多分散？
我们用**视向速度精度**（radial velocity precision）描述这种重复性。
下面先估计光子计数噪声带来的限制。

> [!TIP]
> **先用除法估一次。** 一个点的流量变化 0.02 对应 $1\ \mathrm{km\ s^{-1}}$，那么 0.01 的起伏相当于多少速度？
> 将两个独立、等精度的估计取平均，标准差会缩小到原来的 $1/\sqrt{2}$。
> 若只想比较线翼和线心，可先跳过求导。
> 推导用到[方差传播](uncertainties.md)，光子计数一节还用到链式法则和泊松分布。

## 从一个像素到一整条线

设 $m_i(v)$ 是试探速度 $v$ 下第 $i$ 个像素的预测流量， $\sigma_i$ 是该点的流量标准差。
模板稍微移动 $\delta v$，流量约变化 $d_i\delta v$，其中 $d_i$ 是 $m_i$ 对速度的导数。
若某个像素每移动 $1\ \mathrm{km\ s^{-1}}$ 就变化 0.02，噪声为 0.01，这一个点对应的速度不确定度约为 $0.5\ \mathrm{km\ s^{-1}}$。

对于已知模板、独立高斯噪声、只有速度待求的情形，设 $r_i$ 是观测减当前模板的残差。
最小化 $\sum_i(r_i-d_i\delta v)^2\sigma_i^{-2}$，对 $\delta v$ 求导并令其为零，得到

$$
\delta\hat v=\frac{\sum_i d_i r_i\sigma_i^{-2}}{\sum_i d_i^2\sigma_i^{-2}},
\qquad \sigma_v^2\simeq\left(\sum_i d_i^2\sigma_i^{-2}\right)^{-1}.
$$

把第一式看成用每个像素估计 $\delta v$，再按可信程度加权平均。
第二式就是[独立误差传播](uncertainties.md)的结果：分子里各项的方差相加，恰好等于分母，再除以分母的平方。
若有两个斜率大小相同、噪声独立且标准差同为 0.01 的点，合起来约为 $0.35\ \mathrm{km\ s^{-1}}$。
两翼斜率虽异号，平方后都有贡献。

## 如果噪声主要来自光子计数

设 $\lambda_i$ 为像素波长， $c$ 为光速。
低速下，模板向红端移动时，固定像素取到的是更蓝处的模板值。
在零速度附近，用链式法则把波长方向的斜率换成速度方向的斜率：

$$
d_i=\left.\frac{\partial}{\partial v}m\!\left(\frac{\lambda_i}{1+v/c}\right)\right|_{v=0}
=-\frac{\lambda_i}{c}m'(\lambda_i).
$$

撇号表示对波长求导。
设各像素的光电子计数独立且服从泊松分布，期望计数为 $N_i(v)$，方差也等于 $N_i(v)$。
只拟合速度时，光子噪声给出的局部精度极限可写为

$$
\sigma_v^{-2}\simeq\sum_i\frac{1}{N_i}
\left(\frac{\partial N_i}{\partial v}\right)^2 .
$$

**哪些斜率随恒星移动？**
如果仪器响应 $R_i$ 固定在探测器上，恒星模板为 $S$，那么零速度处的计数对速度的导数是 $-(\lambda_i/c)R_i S'(\lambda_i)$。
即使仪器响应起伏很陡，一段平坦的恒星光谱也不会提供谱线位移信息。
实际计算时，移动恒星模板，保持仪器响应和像素掩膜固定。

只有整条期望计数曲线都随模板平移时，才可以直接用它的波长导数 $N'(\lambda_i)$ 写成

$$
\sigma_v\simeq c\left[\sum_i
\frac{\lambda_i^2[N'(\lambda_i)]^2}{N_i}\right]^{-\frac12}.
$$

这里用正的预期计数。
归一化流量为 1 的点可能来自一百个或一百万个光电子，不能直接拿 1 代替计数。
曝光时间增至原来的四倍，计数和斜率也增至四倍，理想速度误差便减半。
若同时拟合线宽、连续谱和速度，还要考虑[参数之间的相关性](responses.md)。

> **参考：** [Beatty & Gaudi (2015)](https://doi.org/10.1086/684264)，*Astrophysical Sources of Statistical Uncertainty in Precision Radial Velocities and Their Approximations*

参见：[误差与验证](uncertainties.md) · 栏目：[分析方法](README.md) · [首页](../README.md)
