# 互相关峰有多宽，就转得有多快吗？

把同一份光谱和它自己做[互相关](ccf.md)，零位移处会有一个峰。
把模板错开很小的一段，宽线仍和自己重叠，所以峰也有宽度。
即使相对速度为零，峰宽也未必为零。
因此，互相关峰宽不能直接当作自转速度；它至少混有模板自相关，以及仪器和速度分布的展宽。

## 从模板到观测谱

同一视向速度使各条线的真空波长都乘上同一个因子 $1+z$，其中 $z$ 是红移。
取固定参考波长 $\lambda_{\mathrm{ref}}$，改用[对数波长](ccf.md) $x=\ln\!\left(\frac{\lambda}{\lambda_{\mathrm{ref}}}\right)$，所有线就都平移了 $u=\ln(1+z)$。
这样，整份模板移动一次就能模拟一个速度分量。

在等间隔的 $x$ 轴上减去连续谱。
用 $T(x)$ 表示窄线模板， $B(u)$ 表示位移 $u$ 附近的模板副本各占多大权重。
这个权重分布叫**展宽函数**（broadening function，BF）。
把各份平移后的模板加权叠起来，叫**卷积**：

$$
\begin{aligned}
F(x)&=(T*B)(x)+\epsilon(x)\\
&=\int T(x-u)B(u)\ \mathrm du+\epsilon(x).
\end{aligned}
$$

$F$ 是观测谱， $\epsilon$ 是噪声。
若同一模板足以描述双星的两个分量，两个不同的速度就可能在 $B$ 中留下两个峰。
若两颗星的谱型差别很大，一份模板难以同时解释两套线。

## 峰里还带着模板的形状

令 $s$ 为试探位移，定义未归一化的互相关：

$$
(T\star F)(s)=\int T(x)F(x+s)\ \mathrm dx .
$$

代入上面的光谱模型，交换积分顺序。
先把模板与自身的相关记作 $A$，称为**自相关**（autocorrelation）：

$$
A(s-u)=\int T(x)T(x+s-u)\ \mathrm dx .
$$

每个位移 $u$ 的自相关按 $B(u)$ 加权，再加上噪声项：

$$
(T\star F)(s)=\int B(u)A(s-u)\,\mathrm du+(T\star\epsilon)(s).
$$

写成卷积就是

$$
T\star F=(T\star T)*B+T\star\epsilon.
$$

即使没有噪声，互相关峰也已经被模板的自相关展宽了。
若模板只有一条标准差为 $\sigma$ 的高斯线，且背景已经扣净，自相关的标准差就是 $\sqrt{2}\sigma$。
上面的恒等式假设积分覆盖充分；移动掩膜或逐位移归一化都会改变结果。

求 BF 时，可以把每个试探位移的模板作为一列，直接[拟合各列的权重](responses.md)。
邻近列越相似，噪声越容易让权重上下剧烈摆动。
用平滑约束压低这些起伏，也会抹掉一些细节。

解释峰宽前，先核对模板和观测的**仪器轮廓**（instrumental profile，
即线扩散函数 line spread function，LSF）。
即使已经扣除乘在流量上的[响应曲线](afs.md)，只要观测的仪器轮廓比模板的宽，求出的 BF 仍会包含这部分额外展宽。
若把它全归给[自转和宏观湍流](../parameters/rotation.md)，就会高估恒星自身的展宽。

可以用同一份窄线合成光谱做检验：给它加上已知的自转展宽和观测的仪器轮廓，再用原模板求 BF。
比较几组已知转速下的结果，看看同一套拟合和平滑步骤能否分辨这些转速。

> **参考：** [Rucinski (1999)](https://doi.org/10.1017/S0252921100048405)，*Determination of Broadening Functions using the Singular Value Decomposition (SVD) Technique*

参见：[从互相关峰到视向速度](ccf.md) · 栏目：[分析方法](README.md) · [首页](../README.md)
