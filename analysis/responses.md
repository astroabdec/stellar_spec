# 再加一条谱线，能分清温度和丰度吗？

只看一条铁线，调高温度后再加一点铁，模型可能又和观测吻合了。
这种不同参数组合给出近似相同预测的现象叫**参数简并**（parameter degeneracy）。
再加一条线有没有用？
取决于这条线对两项参数的反应。

> [!TIP]
> 用下例的 1 和 4 mÅ 解一次二元一次方程。
> 如果第二条方程恰好是第一条的两倍，还能求出唯一解吗？
> 最后一段推导参数误差，用到偏导数、矩阵乘法和[协方差](uncertainties.md)，可以留到准备报告误差时再读。

## 两条线解两个数

用一组示意数值试算。
把升温 100 K 记为 $x=1$，铁丰度增加 0.1 dex 记为 $y=1$。
假设模型在初值附近给出两条线的等值宽度变化，以下数值以 mÅ 计：

$$
\delta W_1=-2x+3y,\qquad \delta W_2=x+3y.
$$

若观测比初始模型分别多 1 和 4 mÅ，两式相减得到 $3x=3$，再代回得到 $y=1$。
两条线对丰度的反应相同，相减后恰好只剩温度的影响。

再换一条线。
假设它的系数为 $(-4,6)$，实测比初始模型多 2 mÅ。
新方程恰好是第一式的两倍。
多一次带独立噪声的测量能减小这个组合的随机误差，但新方程的响应方向与第一式相同，没有增加独立约束，仍解不出唯一的温度和丰度。
系数接近成比例时，微小噪声就能把解推得很远。

## 第二条线怎么选？

先试两条下能级激发能相差较大的 Fe I 弱线。
固定大气结构，只增加铁丰度，两条线的等值宽度近似按同一比例增大。
升温时，[玻尔兹曼分布](../physics/populations.md)让高激发能级相对低激发能级的布居增加。
即使中性铁总数下降、两条线都变弱，它们的强度比仍可能改变。
[模拟铁线练习](../tutorials/synthetic.md)可以单独检验激发的影响。

也可以换一条 Fe II 线。
增加总铁量能同时增加两个电离级的粒子数，升温却会在给定电子密度下改变 Fe II 与 Fe I 的比例。
这样就有机会分开温度和丰度的影响。
若电子密度也不确定，还要用[表面重力](../parameters/gravity.md)等信息约束电离平衡。

## 从两条线到整段光谱

设 $m_i$ 是第 $i$ 个像素的模型流量， $\theta_j$ 是第 $j$ 个参数。
每次只改一项，分别向上和向下改一个小量 $h_j$。
用两次模型之差估计**响应**，即流量随该参数的变化率：

$$
\begin{aligned}
J_{ij}&=\frac{\partial m_i}{\partial\theta_j}\\
&\simeq\frac{m_i(\theta_j+h_j)-m_i(\theta_j-h_j)}{2h_j},\\
\delta m_i&\simeq\sum_j J_{ij}\delta\theta_j .
\end{aligned}
$$

把这些数按像素排成行、参数排成列，就是**雅可比矩阵**（Jacobian matrix） $J$。
一列画出来就是一个参数的响应曲线。
缩小步长再算一次，检查斜率是否稳定。
若几列形状接近成比例，可尝试加入不同激发能的线、另一个电离级或独立测温结果。

<details>
<summary>怎样从响应算出参数协方差？</summary>

把观测减初始模型的残差排成列向量 $r$。
设 $C$ 为已知的[观测协方差矩阵](uncertainties.md)， $C^{-1}$ 表示矩阵的逆，右上角 $\mathsf T$ 表示转置，即交换行与列。
用列向量 $\delta\theta$ 表示各参数的改变量， $J\delta\theta$ 就是模型流量的一阶变化。
若 $C$ 可逆，调整后的残差加权平方和为

<div align="center">

$\displaystyle \chi^2=(r-J\delta\theta)^{\mathsf T}C^{-1}(r-J\delta\theta).$

</div>

对参数改变量 $\delta\theta$ 求导，令导数为零，得到

<div align="center">

$\displaystyle H\delta\hat\theta=J^{\mathsf T}C^{-1}r,\qquad H=J^{\mathsf T}C^{-1}J.$

</div>

从最佳拟合点沿某个方向移动一小步 $u$，加权平方和增加 $u^{\mathsf T}Hu$。
在相同的参数标度下，同样长的一步使这个量增加得越多，数据对这个方向的约束就越紧。
若 $H$ 可逆，令 $A=H^{-1}J^{\mathsf T}C^{-1}$，解就是 $Ar$。
把残差的协方差传播到解上：

<div align="center">

$\displaystyle \operatorname{Cov}(\delta\hat\theta)=ACA^{\mathsf T}=H^{-1}.$

</div>

对角元开方给出各参数的标准差，非对角元反映参数估计怎样一起变化。
若两列完全成比例， $H$ 没有逆。
即使能求逆，这里的误差也只描述给定模型附近的随机起伏，未计入线表零点等系统偏差。

</details>

> **参考：** [Aitken (1936)](https://doi.org/10.1017/S0370164600014346)，*IV.—On Least Squares and Linear Combination of Observations*

参见：[光谱合成与拟合](fitting.md) · 栏目：[分析方法](README.md) · [首页](../README.md)
