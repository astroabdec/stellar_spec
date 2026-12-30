# 一整个谱级的背景怎么找？

在太阳铁线附近，[两个窗口](normalization.md)就能定一条直线。
把视野放宽到阶梯光栅的一个谱级，常会看到两端低、中间高的弧线。
光栅把光送入这个衍射级次的效率随波长变化，这条响应曲线叫**闪耀函数**（blaze function）。
要是在整级上还用两点连线，中间的吸收线就可能全被量浅了。

**AFS**（Alpha-shape Fitting to Spectrum）先用 α 形状（alpha shape）确定光谱点云的上边界，初步估计连续谱，再从局部流量较高的采样点中筛选连续谱点，重新拟合。
它适用于连续谱变化平缓、以吸收线为主且线间仍能看到连续谱的波段。

设波长 $\lambda_i$ 处的观测强度为 $y_i$。
忽略噪声和加性背景时，可近似写成 $y_i=B_i C_i f_i$。
这里 $B_i$ 是仪器响应， $C_i$ 是恒星连续谱， $f_i$ 是归一化谱线轮廓。
仪器响应和恒星本身的颜色都会影响拟合出的背景曲线。

这里的“仪器响应”指乘在流量上的**响应曲线**（response curve），它决定各波长的光有多少被记录下来。
至于单色光经过光谱仪后，记录下来的谱线有多宽、形状如何，就要看[仪器轮廓](../basics/resolution.md#能分开多近的两条线)了。
除以平滑背景能校正谱级内的流量起伏，却不能消除仪器造成的[谱线展宽](../physics/broadening.md)。

> [!TIP]
> 在 0.71、0.86、0.97、0.99、1.01 中，有几个值不超过 0.99？
> 把个数除以 5，比例达到 0.8 就保留 0.99。
> 按这个规则选出的点和 [pyAFS 的插值结果](#用-pyafs-的-classic-模式走一遍)一样吗？
> 初读可以跳过局部回归推导，推导用到直线的截距、斜率和[加权最小二乘](fitting.md)。

## 为什么要拟合两次？

下列步骤对应 [Xu et al. (2019)](https://doi.org/10.3847/1538-3881/ab1b47) 的 AFS 连续谱拟合算法（原文算法 1），图 2 展示了各步的结果。
第一次找大致形状，让谱级边缘和中央的点能放在一起比较；第二次才用筛出的观测点定背景高度。

**缩放纵轴。**
横轴跨度可能只有几十，纵轴却有几万。
几何算法会用到点间距离，只换计数单位就可能改变边界。
原文先把强度换成

$$
u=\frac{\max_i\lambda_i-\min_i\lambda_i}{10\max_i y_i},
\qquad Y_i=u y_i .
$$

假设波长从 500 到 510 nm，最高计数为 50 000，缩放后最高点的数值为 1（纵坐标仍带波长单位）。
这里缩放只为计算几何形状。
以下两次拟合都用同一缩放尺度。

**找上边界。**
想象把一个半径为 $\alpha$ 的圆从上方滚过点云，圆内不能包含观测点。
圆能伸进宽谷，却跨过许多窄缝。
由这类空圆刻画的几何区域叫 **α 形状**，记为 $A_\alpha$。
在每个采样波长处画一条竖线，取区域内最高的点：

$$
U_i=\max\lbrace Y:(\lambda_i,Y)\in A_\alpha\rbrace.
$$

边界可能从两个观测点之间架过去，所以 $U_i$ 可以高于 $Y_i$。
这里 $\alpha$ 指圆的半径。
比较不同实现时要核对参数用的是半径还是半径的倒数。

**平滑上边界。**
对 $(\lambda_i,U_i)$ 做局部多项式回归，得到第一条背景曲线 $\widehat B_1$。
将各点的缩放强度除以相应波长处的背景估计值，得到初步归一化流量：

$$
r_i=\frac{Y_i}{\widehat B_1(\lambda_i)}.
$$

<details>
<summary>局部回归怎样算出曲线上一个点？</summary>

局部回归（local regression，常用 LOESS 方法）在每个待估波长 $x$ 附近单独拟合一条低阶多项式。
以一次多项式为例，选择截距 $a$ 和斜率 $b$，使

<div align="center">

$\displaystyle \sum_i w_i(x)\ [U_i-a-b(\lambda_i-x)]^2$

</div>

最小。
每个平方项衡量对应点离直线有多远；权重 $w_i(x)$ 让附近点影响较大，窗口外为零。
取最优截距就是 $\widehat B_1(x)$，因为在 $x$ 处斜率项为零，拟合直线在这一点的高度正好等于截距。
平滑参数 $m_0$ 控制每次借用多大范围的数据；不同实现可能把它写成邻域比例或点数，使用代码时要核对。
窗口太小会跟着噪声走，太大又跟不上谱级两端的弯曲。

</details>

**分窗选点。**
若观测点满足 $Y_i=U_i$，它就落在上边界上，称为接触点。
每两个相邻的接触点划出一个窗口。
孤立的噪声尖峰也可能成为接触点，把原来的窗口切成两段。

怎样从窗口里挑出初步归一化流量较高的点？
对每个点，数一数窗口里有多少个点的流量不高于它，连它自己也算上。
这个数除以窗口内的总点数，所得比例达到阈值 $q$ 就保留该点。

记相邻接触点的序号为 $w_j,w_{j+1}$，窗口 $I_j$ 连同两个端点共有 $n_j$ 个点。
按原文的经验分位规则，入选点的序号组成集合

$$
S_j=\left\lbrace i\in I_j:
\frac{1}{n_j}\sum_{k\in I_j}\mathbf 1(r_k\le r_i)\ge q\right\rbrace.
$$

指示函数 $\mathbf 1$ 在括号内条件成立时取 1，否则取 0。
若五个值依次为 0.71、0.86、0.97、0.99、1.01，取阈值 $q=0.8$，
最后两个点分别达到 80% 和 100%，都会入选。
并列值按同一个秩处理。

**重拟合。**
合并各窗选出的序号，重复选中的点只算一次。
用这些点的缩放强度 $Y_i$ 再做一次局部回归，得到 $\widehat B_2$。
初步归一化值 $r_i$ 只用于选点。
最终的归一化流量和换回原计数尺度的观测背景分别是

$$
\widehat f_i=\frac{Y_i}{\widehat B_2(\lambda_i)},\qquad
\widehat C_{\mathrm{obs},i}=u^{-1}\widehat B_2(\lambda_i).
$$

回到开头的乘积模型， $\widehat C_{\mathrm{obs},i}$ 估计的是 $B_i C_i$。
要单独测量恒星的连续谱形状，还需要独立的仪器响应定标。

## 怎样看出背景跟着线翼走了？

把选中的点、两次背景曲线和观测谱叠在一起。
若一整段宽线翼都被选中，拟合的背景随线翼下降，归一化后线翼就会变浅。
换几组半径、分位阈值和平滑范围，比较相邻谱级重叠处的流量和同一条线的等值宽度。
谱线密集时，局部最高点也可能只到[伪连续谱](../basics/continuum.md)。

若有同一仪器的实验室光源谱，
还可以参考原文算法 2 的 ALSFS（Alpha-shape and Lab Source Fitting to Spectrum）。
它用光源谱 $L_i$ 的变换 $a+bL_i+c\lambda_i$ 拟合背景，三个系数分别调节零点、振幅和倾斜程度。

## 用 pyAFS 的 classic 模式走一遍

从 [Gaia FGK 基准星光谱库](../references.md#太阳练习的数据来源)的 `Sun_HARPS_1_R42K.txt.gz` 中取出 585–593 nm 和 610–620 nm 两段太阳光谱，
用 [pyAFS](https://fengshun124.github.io/pyAFS/zh-cn/) 1.0 的 `classic` 模式分别拟合，看看连续谱的选法怎样影响[谱线轮廓](../basics/identification.md)。

光谱库已把各谱级拼接起来，文件里没有保留原始谱级的边界。
如果手里有尚未拼接的阶梯光栅光谱，可以逐个谱级拟合，再检查相邻谱级重叠处的归一化流量是否一致。

文件表头依次是 `waveobs`、`flux` 和 `err`。
下面把 `waveobs` 列赋给变量 `wave_nm`。
为复现图中的拟合样本，按未经舍入的原始波长筛选铁线所在的谱段，保留流量为正的点，再把波长从 nm 换成 Å：

```python
import numpy as np
from pyafs import afs

data = np.loadtxt("Sun_HARPS_1_R42K.txt.gz", skiprows=1)
wave_nm, flux, err = data.T
m = (wave_nm >= 610) & (wave_nm <= 620) & (flux > 0)

fit = afs(wave_nm[m] * 10, flux[m], err[m], mode="classic")
fit.blaze                       # 最终背景，原计数单位
fit.norm_flux                   # 归一化流量
fit.continuum_mask              # 最终参与拟合的像素
fit.diagnostics.initial_blaze   # 第一次背景估计
```

pyAFS 1.0.0（提交 `1df1f9a`）的 `classic` 模式默认取谱段波长跨度的 1/6 为半径，
分位阈值为 0.95，两次局部回归各用相应样本的 25%。
参数记录在 `fit.config` 中。

分窗选点时，pyAFS 用线性插值求分位数。
用分窗选点时的五个点试算，取 $q=0.8$，分位数落在 0.99 和 1.01 之间，为 $0.99+0.2\times(1.01-0.99)=0.994$。
pyAFS 只选中 1.01，论文的经验分位规则还会选中 0.99。

<p align="center">
  <img src="../assets/figures/afs_classic_profiles.png" alt="pyAFS classic 模式对太阳两个谱段的连续谱拟合与归一化谱线轮廓：上行为 Na I D 双线，下行为 Fe I 615.162 nm；左列为原始流量、第一次背景、最终背景和入选像素，右列为归一化后的放大轮廓" width="760"><br>
  <sub>数据来源：<a href="../references.md#太阳练习的数据来源">Gaia FGK 基准星光谱库</a>；pyAFS 1.0 classic 模式计算，本仓库自绘</sub>
</p>

左列的蓝色虚线和金色实线分别是第一次和第二次拟合的背景。
红点是第二次拟合用的采样点：钠双线谱段的 8 000 个点中选了 546 个，铁线谱段的 10 000 个点中选了 665 个。
右列画出归一化流量 `fit.norm_flux`，水平点线标出连续谱 1。

**钠双线。**
图 (b) 中，Na I D₂、D₁ 的最低点仍在 588.996 和 589.594 nm 附近，
归一化流量分别为 0.111 和 0.134，都略高于[光谱库给出的 0.108 和 0.131](../basics/identification.md)。
回看图 (a)，双线附近的入选点和拟合背景一起下弯。
如果把部分宽线翼当成了连续谱，拟合的背景就会偏低，归一化后的线翼也会显得偏浅。
可以换几组参数，看看线翼的形状是否稳定。

**铁线。**
图 (d) 中的 Fe I 615.162 nm 线取自[测量等值宽度](../tutorials/README.md#怎样测量吸收线的等值宽度)时用的那份太阳光谱。
固定积分窗口为 615.132–615.192 nm，换三种方法估计连续谱，结果相差多少？

<div align="center">

| 连续谱估计方法 | 最低归一化流量 | 等值宽度（mÅ） |
| --- | ---: | ---: |
| 光谱库归一化 | 0.772 | 48.1 |
| [双窗口法](normalization.md) | 0.769 | 50.2 |
| AFS `classic` | 0.768 | 50.8 |

</div>

用 AFS 拟合随波长变化的背景，等值宽度为 50.77 mÅ，比光谱库的结果大 2.7 mÅ（5.6%）。
把整个积分窗口内的连续谱[统一调高 0.5%](uncertainties.md)，测得的等值宽度为 50.81 mÅ。

<details>
<summary>换一段或换一组参数再跑</summary>

1. 把 `610–620 nm` 改成 `605–625 nm`，保持 `mode="classic"`，比较入选像素数、Fe I 线心和等值宽度。
   谱段边界是人为选的，结果应连同窗口一起报告。
2. 固定谱段，做两次对照。
   第一次只把 `quantile` 降到 0.90，放宽选点条件。
   第二次恢复默认分位阈值，只把 `span` 降到 0.20，让每次局部回归用更少的样本。
   每次都打印 `fit.config` 和 `fit.continuum_mask.sum()`，检查背景点是否仍在 1 附近，再和默认参数下的线翼比较。
3. 恢复默认参数，换成 585–593 nm。
   量 Na I D₂ 的[半峰全宽](../basics/identification.md)：在归一化流量约为 0.555 的高度，
   两翼分别穿过 588.9674 和 589.0253 nm，宽约 0.058 nm。
   光谱库归一化后量得 0.060 nm。
4. 比较各次铁线拟合的结果。
   按[测量等值宽度时的做法](../tutorials/README.md#怎样测量吸收线的等值宽度)，把波长四舍五入到小数点后三位，取 615.132–615.192 nm 的 61 个点积分。
   拟合谱段扩大到 605–625 nm 后，默认参数下的等值宽度约为 49.6 mÅ；
   只改 `quantile` 得 49.0 mÅ，只改 `span` 得 50.0 mÅ。

完整绘图代码在 [scripts/figures/make_afs_classic.py](../scripts/figures/make_afs_classic.py)。

</details>

> [!NOTE]
> pyAFS 默认使用[经典模式（`classic`）](https://fengshun124.github.io/pyAFS/zh-cn/afs/classic.html)。
> 实验性的[增强模式（`enhanced`）](https://fengshun124.github.io/pyAFS/zh-cn/afs/enhanced.html)会根据噪声调整选点阈值，并采用不同的平滑方法。
> 比较两种模式时，固定输入的波长网格和掩膜，再看线翼和等值宽度怎样变化。

## 在哪里看实现？

对照论文图 2 和[原论文配套的 R 实现](https://github.com/xinxuyale/AFS)，可以逐步查看哪些点入选。
pyAFS 的[用户指南](https://fengshun124.github.io/pyAFS/zh-cn/user-guide.html)介绍了怎样读取拟合结果。
[分窗选点](https://fengshun124.github.io/pyAFS/zh-cn/afs/classic.html#id3)时，比较 `fit.vertex_mask` 和 `fit.continuum_mask`，就能看出哪些点划分了窗口，哪些点参与了第二次拟合。

栏目：[分析方法](README.md) · [首页](../README.md)
