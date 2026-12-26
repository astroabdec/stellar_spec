# 换一种归一化方法差了 2.1 mÅ，这算测量误差吗？

同一条太阳铁线，光谱库归一化后量得 48.1 mÅ，自己选窗口得到 50.2 mÅ。
两者相差 2.1 mÅ。
可以把结果写成 $48.1\pm2.1$ mÅ 吗？

两次用的是同一份观测。
2.1 mÅ 衡量的是换一种归一化方法带来的变化，不能当作重复观测的标准差。

**测量误差**（measurement error）是测得值与参考值之差。
这里没有独立的参考值，单凭两次结果的差，判断不了哪一次更准。
**测量不确定度**（measurement uncertainty）描述的是，考虑噪声、连续谱取法等因素后，符合现有信息的测量结果有多分散。
要用标准差 $\sigma$ 表示不确定度，还得逐项分析这些因素。

## 哪些误差会随平均减小？

| 来源 | 怎样估计影响？ | 多量几条线有用吗？ |
| --- | --- | --- |
| 观测噪声 | 用独立曝光重复测量，或按误差模型扰动流量后重测 | 独立的随机起伏通常可以减小 |
| 连续谱和积分窗口 | 换几组合理窗口，保留每次结果 | 共用一段背景的线会一起偏移 |
| 温度、重力、微观湍流 | 在参数允许的范围内重算丰度 | 不同激发能和强度的线有助于识别趋势 |
| 原子数据、模型与太阳参考值 | 对照独立线表、模型或基准星 | 共用的零点偏差可能一直存在 |

## 一个能手算的噪声估计

设连续谱已知，用等距梯形法积 61 个点，间隔 0.001 nm。
假设每点归一化流量的标准差都是 0.01，噪声独立。
两个端点各取一半权重，中间 59 个点权重为 1，于是

$$
\begin{aligned}
\sigma_W&=10\ \text{mÅ}\times0.01\sqrt{59+2(\tfrac12)^2}\\
&\approx0.77\ \text{mÅ}.
\end{aligned}
$$

这里的 0.01 是教学假设。
练习里的太阳光谱经过平滑和重采样，相邻点可能一起涨落，实际的[误差列](quality.md#怎样使用误差列)也随流量变化。
若有多次独立曝光，逐次重复整个测量，能把更多处理环节的影响计入散布。

<details>
<summary>同一份谱上两个积分窗口的差值有多大不确定度？</summary>

[积分窗口小课题](../tutorials/project.md)把半宽从 20 pm 增至 30 pm。
两次积分共用内窗的采样点，作差时相同的权重会抵消。
把两组梯形权重写在同一波长网格上，窗口外补零。
令权重差为 $d=a_{30}-a_{20}$，归一化流量的协方差矩阵为 $C$，则

<div align="center">

$\displaystyle \mathrm{Var}(\Delta W)=d^\mathsf{T}Cd.$

</div>

沿用上面的独立噪声假设。
两侧各增加 10 个小梯形，每侧有 9 个全权点、2 个半权点。
采样间距为 10 mÅ，差值的标准差为

<div align="center">

$\displaystyle \sigma_{\Delta W}=10\times0.01\sqrt{2(9+2/4)}\ \text{mÅ}$

$\displaystyle \approx0.436\ \text{mÅ}.$

</div>

这是模拟条件下的估计。
小课题中的 0.50 mÅ 是事先选定的容许差。

</details>

<details>
<summary>相邻点一起涨落时，怎样传播误差？</summary>

把每个采样点在梯形积分中分到的波长宽度记为 $a_i$，端点只占半格。
设归一化流量为 $f_i$，则等值宽度及其变化量为

<div align="center">

$\displaystyle W=\sum_i a_i(1-f_i).$

$\displaystyle \delta W=-\sum_i a_i\delta f_i.$

</div>

**协方差**（covariance） $C_{ij}$ 是两个量各自偏离均值的乘积的平均值。
常常同涨同落，协方差就为正；当 $i=j$ 时，它就是方差 $\sigma_i^2$。
将上式平方再取平均，得

<div align="center">

$\displaystyle \sigma_W^2=\sum_i a_i^2\sigma_i^2+ 2\sum_{i\lt j}a_i a_j C_{ij}.$

</div>

第二项前面的 2 来自 $(i,j)$ 和 $(j,i)$ 成对出现。
若各点互不相关， $i\ne j$ 时 $C_{ij}=0$，只剩各点方差乘以权重平方后求和。
例如两个等权点各有标准差 $\sigma$，相关系数 $\rho=C_{12}\sigma^{-2}$。
两点平均值的方差为 $\tfrac12\sigma^2(1+\rho)$。
若 $\rho=1$，平均值的标准差仍为 $\sigma$。

同样的算法也适用于由多个参数算出的量 $y$。
把 $-a_i$ 换成灵敏度 $\frac{\partial y}{\partial\theta_i}$，即只改第 $i$ 个参数时结果的变化率，再用[参数协方差](responses.md)代替流量协方差。
这是一阶近似，参数变化很大时应直接重算。

</details>

<details>
<summary>连续谱估高 0.5%，为什么面积会多出约 2.7 mÅ？</summary>

设窗口宽度为 $L$。
原来的吸收面积是 $W$，所以窗口内的流量积分是 $L-W$。
把连续谱估成原来的 $1+\epsilon$ 倍，归一化流量就变成 $f_\lambda(1+\epsilon)^{-1}$，于是

<div align="center">

$\displaystyle W'=L-\frac{L-W}{1+\epsilon}.$

$\displaystyle W'-W=\frac{\epsilon(L-W)}{1+\epsilon}.$

</div>

太阳练习里 $L=600$ mÅ， $W\approx48.0673$ mÅ， $\epsilon=0.005$。
代入得 $W'\approx50.81$ mÅ，增加约 2.75 mÅ。
窗口越宽，连续谱略微偏高造成的多余面积就越大。
若背景从同一份数据拟合，还要考虑背景与流量的相关性。

</details>

## 怎样记录测量结果？

想亲手区分“换一种做法的影响”和“换一次观测的差异”，可以用[四份太阳光谱](../tutorials/project.md)在每份内部先改窗口，再横向比较结果。

例如：“采用 `Sun_HARPS_1_R42KNorm.txt.gz`，在空气波长 615.132–615.192 nm 内取连续谱为 1，梯形积分得 48.1 mÅ。
改用同次观测的[双窗口归一化](normalization.md)，结果增加 2.1 mÅ。”

若最终报告丰度，再列出模型、太阳参考值和各项误差。
用几颗参数相近的[基准星](../resources/benchmarks.md)重复同一流程，分别看结果的散布和相对参考值的偏移。
重复测得很接近，仍可能一起偏高。

> **参考：** [Jofré et al. (2019)](https://doi.org/10.1146/annurev-astro-091918-104509)，*Accuracy and Precision of Industrial Stellar Abundances*

参见：[哪些像素最有助于测速度？](velocity_precision.md) · 栏目：[分析方法](README.md) · [首页](../README.md)
