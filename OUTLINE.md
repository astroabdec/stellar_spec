# 《恒星光谱分析迷你百科》总纲

## 从哪里开始？

<div align="center">

| 手头的问题 | 相关词条和练习 |
| --- | --- |
| 怎样从一份太阳光谱画出两条钠线？ | [用五个点读懂坐标](basics/first_steps.md) · [下载数据并画图](basics/README.md#怎样认出太阳光谱中的钠双线) · [读懂纵轴](basics/spectrum.md) |
| 一条吸收线有多强？ | [用五个点算面积](tutorials/README.md#先用五个点算面积) · [比较两种分辨率](basics/resolution.md) |
| 观测文件里的波长和流量能直接用吗？ | [文件格式](basics/files.md) · [分析前的检查](analysis/README.md) |
| 论文里的符号和缩写是什么意思？ | [中英术语表](glossary.md) · [恒星参数表](parameters/README.md) |

</div>

## 从观测量到恒星参数

先从[五个点](basics/first_steps.md)读出位置、深度和宽度。
下面三条路线共用这一步。
第一次可以跳过折叠的公式推导，等需要解释测量结果时再回来。

### 测丰度：从阳光到铁原子

太阳光谱里，两条钠线相隔约 0.6 nm。
知道其中一条的位置，就能用实验室测得的间距[预测另一条的位置](basics/identification.md)。
这对暗线很醒目，线翼却延伸得很远，量面积时很难判断该在哪里停。

[测量等值宽度](tutorials/README.md#怎样测量吸收线的等值宽度)时，我们换用一条边界较清楚的铁线。
从线深换成面积，能减小仪器展宽的影响。
可即使两颗星的铁氢比相同，温度也能改变吸收面积。
比较[两条激发能不同的模拟铁线](tutorials/synthetic.md)，就能看出温度和丰度对线强的影响有何不同。

先用[激发与电离](physics/populations.md)解释哪些铁原子能吸收，再看[生长曲线](analysis/abundance.md)在哪一段接近正比。
在[太阳铁线的合成表](tutorials/iron_abundance.md#先用两行数据反演)中找出夹住观测值 48.1 mÅ 的两行，先插值估算铁丰度，再用局部斜率检查弱线近似。
报告结果前，核对[太阳丰度零点](parameters/elemental_abundances.md)，再把[随机不确定度与方法差异分开写](analysis/uncertainties.md#用一条太阳铁线测丰度该保留几位小数)。

### 测速度：从一条线到一段光谱

从两条线各偏红 0.05 nm 的[视向速度算例](parameters/radial_velocity.md)出发，先算速度，再核对[波长标度和参考系](analysis/frames.md)。
接着[把模板平移一格](analysis/ccf.md#五个采样点的互相关)，检查相关峰的位置和速度正负号。
用[对数波长步长](analysis/ccf.md#一格是多少速度)把一格换成速度。
最后用[两个线翼像素](analysis/velocity_precision.md)算一次速度不确定度，并注明速度相对于谁。

### 测自转：先查仪器，再看恒星

用[原分辨率和低分辨率的太阳谱](basics/resolution.md)解释仪器怎样改变线宽，再看[热运动、碰撞和湍流](physics/broadening.md)。
如果两颗星的线宽相同，能断定它们自转一样快吗？
用[投影速度的两个例子](parameters/rotation.md)回答。
再用同页的半径和周期检查测量是否可能，最后用[模板的自相关](analysis/broadening_function.md#峰里还带着模板的形状)解释为什么不能直接把峰宽当作自转速度。

### 自己提出问题

如果想自己找数据，先[在 CADC 定位织女星的观测](resources/archives.md#在-cadc-找织女星)，再[用两个重叠谱级量 Hα](tutorials/archive_to_measurement.md)。

先用[三份太阳光谱和归一化对照](tutorials/README.md#对照实验)检查观测、合成和连续谱差异，再选一个可测量的量，提前写下判断标准。
[四份太阳光谱的小课题](tutorials/project.md)给出从选样到报告的完整示例。
想检验模型时，再做[更换线表](tutorials/line_list_comparison.md)和[合成程序](tutorials/synthesis_codes.md)的实验。

## 完整目录

[光谱基础](basics/README.md) · [谱线物理](physics/README.md) · [恒星参数](parameters/README.md) · [分析方法](analysis/README.md) · [工具与数据](resources/README.md) · [动手练习](tutorials/README.md)

可以从下面的问题入手，也可以按[英文术语和缩写](glossary.md)查找。
想动手比较不同来源的光谱，直接看[对照实验](tutorials/README.md#对照实验)。

### 光谱基础

起步：[看懂纵轴与波长单位](basics/first_steps.md) · [第一次画图](basics/README.md#怎样认出太阳光谱中的钠双线)

- [恒星光谱](basics/spectrum.md) · 彩色光带、暗线和流量曲线怎样对应？
- [光谱文件与坐标](basics/files.md) · 拿到的是星表、二维曝光还是一维光谱？
- [连续谱](basics/continuum.md) · 满眼都是谱线时，还能看见真正的连续谱吗？
- [谱线位置与轮廓](basics/identification.md) · 怎样辨认观测谱线对应的原子跃迁？
- [分辨本领、采样与信噪比](basics/resolution.md) · 为什么靠插值加密采样，仍然分不开两条紧邻的线？

### 谱线物理

- [恒星大气](physics/atmosphere.md) · 不同波长的光从哪里来？
- [吸收、发射与辐射转移](physics/transfer.md) · 同一跃迁何时显亮、何时显暗？
- [激发与电离](physics/populations.md) · 铁丰度相同，为什么 Fe I 和 Fe II 的线强会变？
- [谱线展宽](physics/broadening.md) · 哪些因素只改变轮廓，哪些也可能改变面积？
- [局部热动平衡与偏离](physics/lte.md) · 什么时候需要检查某条谱线的 NLTE 修正？

### 恒星参数与丰度

- [有效温度](parameters/temperature.md) · 有测光、角直径或归一化光谱时，各能怎样测温？
- [表面重力](parameters/gravity.md) · 怎样用独立的质量、半径估计交叉检查？
- [金属度](parameters/metallicity.md) · $Z$、 $[\mathrm{M/H}]$ 和 $[\mathrm{Fe/H}]$ 各自衡量什么？
- [元素丰度与丰度标度](parameters/elemental_abundances.md) · 从 $A(\mathrm{Fe})$ 换算铁氢数比，统一两篇论文的太阳参考值，核对模型要求的输入标度。
- [微观与宏观湍流](parameters/turbulence.md) · 在一维模型中，怎样利用强弱线和轮廓区分两种效应？
- [视向速度](parameters/radial_velocity.md) · 测得的速度相对谁？
- [投影自转速度](parameters/rotation.md) · 谱线很宽就说明恒星转得快吗？

### 分析方法

- [数据归算与质量检查](analysis/quality.md) · 哪些采样点可以用？
- [波长标度与速度修正](analysis/frames.md) · 哪些修正已经做过？
- [连续谱归一化](analysis/normalization.md) · 连续谱估高了，等值宽度会偏向哪边？
- [等值宽度](analysis/equivalent_width.md)与[生长曲线](analysis/abundance.md) · 选择积分边界，比较弱线和饱和线的面积怎样随丰度变化。
- [光谱合成与拟合](analysis/fitting.md) · 怎样从多条线联合估计参数和丰度？
- [误差与验证](analysis/uncertainties.md) · 怎样报告一个别人能复核的结果？

### 工具与数据

- [波段、仪器与档案](basics/README.md#选哪个波段) · 从 X 射线到厘米波，找哪台仪器、下载哪种产品？
- [查找历史观测光谱](resources/archives.md) · 从 CADC 下载织女星的强度谱，在 IRSA 读一份红外光谱。
- [基准星与光谱库](resources/benchmarks.md) · 怎样找到同一目标的观测光谱、合成光谱和参考参数？
- [原子与分子线表](resources/line_lists.md) · 查到多个候选跃迁怎么办？
- [模型大气](resources/atmospheres.md) · 目标星落在网格外怎么办？
- [参考光谱与太阳光谱图集](resources/spectral_atlases.md) · 观测谱、光谱图集和模型网格各适合回答什么问题？
- [选择分析软件](resources/software.md) · [安装 iSpec](resources/ispec.md) · 怎样用太阳光谱检查安装？
- [合成程序对照](resources/synthesis_codes.md) · 换程序时要核对哪些物理输入？

### 动手练习

#### 入门练习

| 练习 | 怎么做？ | 怎么核对？ |
| --- | --- | --- |
| [怎样认出太阳光谱中的钠双线？](basics/README.md#怎样认出太阳光谱中的钠双线) | 从 HARPS 太阳光谱中选出 `waveobs` 和 `flux` 两列，画局部光谱 | 在图上标明坐标、单位和双线位置。谱线挤在一起时，缩小横轴范围 |
| [怎样测量吸收线的等值宽度？](tutorials/README.md#怎样测量吸收线的等值宽度) | 先用五个模拟点算面积，再缩窄窗口，最后换一条太阳铁线 | 记下积分窗口、连续谱取值和等值宽度。40 mÅ 只对应完整的模拟线 |
| [哪颗星的铁丰度更高？](tutorials/synthetic.md) | 比较两条模拟铁线，分别改变铁丰度和激发温度 | 比较两幅图中三条模拟谱的线深排序 |

前两项练习共用一份太阳光谱：先认钠双线，再量 Fe I 615.1618 nm 附近的吸收面积。
比较模拟铁线前，可以先用[弱线近似](analysis/abundance.md)预测铁丰度翻倍时等值宽度会怎样变化。

#### 从观测到报告

- [织女星的 Hα 落在两个谱级上，该量哪一个？](tutorials/archive_to_measurement.md) 用图形工具或 Python 检查掩膜与波长校正，再选定同一个窗口，分别积分。
- [太阳铁线的等值宽度是 48.1 mÅ，铁丰度是多少？](tutorials/iron_abundance.md) 先插值估算丰度，再重新合成光谱、检查残差，最后[报告不确定度](analysis/uncertainties.md#用一条太阳铁线测丰度该保留几位小数)。
- [量太阳铁线，积分窗口取多宽才够？](tutorials/README.md#独立小课题) 自己定一个容许差，用四份观测逐一检验。

#### 对照实验

- [三份太阳光谱](tutorials/observed_synthetic.md) → [改变归一化方法](tutorials/normalization.md) → [检查展宽和积分窗口](physics/broadening.md#窗口太窄会漏掉多少吸收)。
  用文中的图表核对测量值。
- [更换线表](tutorials/line_list_comparison.md) → [更换合成程序](tutorials/synthesis_codes.md)。
  按实验方案自行合成并记录结果。

## 进阶专题

每篇开头都有一道小题。
只想读图或手算时，做完它就可以回到原路线。
要复现算法或估计精度时，再按提示补读推导。

<div align="center">

| 手头的问题 | 从哪里读起？ | 推导与应用 |
| --- | --- | --- |
| 一整个谱级的背景弯曲，哪里还能找到连续谱？ | [双窗口归一化](analysis/normalization.md) | [α 形状与两次局部拟合](analysis/afs.md) |
| 一组浅线怎样给出一个速度？ | [视向速度](parameters/radial_velocity.md) | [互相关、极大似然与多谱级合并](analysis/ccf.md) · [用 FFT 加速计算](analysis/ccf.md#怎样用快速傅里叶变换加速互相关计算) |
| 互相关峰的宽度能直接当作自转速度吗？ | [谱线展宽](physics/broadening.md) | [互相关与展宽函数](analysis/broadening_function.md) |
| 为什么线翼有时比谷底更有助于测速？ | [分辨本领](basics/resolution.md) | [光子计数与速度精度](analysis/velocity_precision.md) |
| 温度和丰度都能改变线深，怎样区分？ | [光谱拟合](analysis/fitting.md) | [谱线响应、参数简并与协方差](analysis/responses.md) |

</div>

想从物理上推一遍线强，可以依次展开[静力平衡](physics/atmosphere.md)、[辐射转移的形式解](physics/transfer.md)、[萨哈与玻尔兹曼分布](physics/populations.md)和[生长曲线](analysis/abundance.md)。
若文献用了丰度修正，再看[能级布居偏离热平衡的影响](physics/lte.md)。

[从光谱基础开始](basics/README.md) · [首页](README.md)
