# 《恒星光谱分析迷你百科》总纲

## 一、从哪里开始？

| 手头的问题 | 相关词条和练习 |
| --- | --- |
| 怎样从一份太阳光谱画出两条钠线？ | [下载数据并画图](basics/README.md) · [读懂纵轴](basics/spectrum.md) |
| 一条吸收线有多强？ | [用五个点算面积](tutorials/README.md) · [比较两种分辨率](basics/resolution.md) |
| 观测文件里的波长和流量能直接用吗？ | [文件格式](basics/files.md) · [分析前的检查](analysis/README.md) |
| 论文里的符号和缩写是什么意思？ | [中英术语表](glossary.md) · [恒星参数表](parameters/README.md) |

## 二、从阳光到丰度

太阳光谱里，两条钠线相隔约 0.6 nm。知道其中一条的位置，就能用实验室测得的间距[预测另一条的位置](basics/identification.md)。这对暗线很醒目，线翼却延伸得很远，量面积时很难判断该在哪里停。

[第二个练习](tutorials/README.md)换用一条边界较清楚的铁线。从线深换成面积，能减小仪器展宽的影响。可即使两颗星的铁氢比相同，温度也能改变吸收面积。[两条模拟铁线](tutorials/synthetic.md)展示了怎样利用不同的激发能区分温度和丰度的影响。

## 三、完整目录

全书有 **28 个基础查阅主题、3 个练习和 5 个进阶专题**。可以从问题入手，也可以按[英文术语和缩写](glossary.md)查找。

### 光谱基础

1. [恒星光谱](basics/spectrum.md) · 彩色光带、暗线和流量曲线怎样对应？
2. [光谱文件与坐标](basics/files.md) · 拿到的是星表、二维曝光还是一维光谱？
3. [连续谱](basics/continuum.md) · 满眼都是谱线时，还能看见真正的连续谱吗？
4. [谱线位置与轮廓](basics/identification.md) · 怎样辨认观测谱线对应的原子跃迁？
5. [分辨本领、采样与信噪比](basics/resolution.md) · 为什么靠插值加密采样，仍然分不开两条紧邻的线？

### 谱线物理

1. [恒星大气](physics/atmosphere.md) · 不同波长的光从哪里来？
2. [吸收、发射与辐射转移](physics/transfer.md) · 同一跃迁何时显亮、何时显暗？
3. [激发与电离](physics/populations.md) · 铁丰度相同，为什么 Fe I 和 Fe II 的线强会变？
4. [谱线展宽](physics/broadening.md) · 哪些因素只改变轮廓，哪些也可能改变面积？
5. [局部热动平衡与偏离](physics/lte.md) · 什么时候需要检查某条谱线的 NLTE 修正？

### 恒星参数与丰度

1. [有效温度](parameters/temperature.md) · 有测光、角直径或归一化光谱时，各能怎样测温？
2. [表面重力](parameters/gravity.md) · 怎样用独立的质量、半径估计交叉检查？
3. [金属丰度](parameters/metallicity.md) · $Z$、 $[\mathrm{M/H}]$ 和 $[\mathrm{Fe/H}]$ 各自衡量什么？
4. [元素丰度与丰度标度](parameters/elemental_abundances.md) · 从 $A(\mathrm{Fe})$ 换算铁氢数比，统一两篇论文的太阳参考值，核对模型要求的输入标度。
5. [微观与宏观湍流](parameters/turbulence.md) · 在一维模型中，怎样利用强弱线和轮廓区分两种效应？
6. [视向速度](parameters/radial_velocity.md) · 测得的速度相对谁？
7. [投影自转速度](parameters/rotation.md) · 谱线很宽就说明恒星转得快吗？

### 分析方法

1. [数据归算与质量检查](analysis/quality.md) · 哪些采样点可以用？
2. [波长标度与速度修正](analysis/frames.md) · 哪些修正已经做过？
3. [连续谱归一化](analysis/normalization.md) · 连续谱估高了，等效宽度会偏向哪边？
4. [等效宽度](analysis/equivalent_width.md)与[生长曲线](analysis/abundance.md) · 选择积分边界，比较弱线和饱和线的面积怎样随丰度变化。
5. [光谱合成与拟合](analysis/fitting.md) · 怎样从多条线联合估计参数和丰度？
6. [误差与验证](analysis/uncertainties.md) · 怎样报告一个别人能复核的结果？

### 工具与数据

1. [波段、仪器与档案](basics/README.md#选哪个波段) · 从 X 射线到厘米波，找哪台仪器、下载哪种产品？
2. [基准星与光谱库](resources/benchmarks.md) · 怎样找到同一目标的观测光谱、合成光谱和参考参数？
3. [原子与分子线表](resources/line_lists.md) · 查到多个候选跃迁怎么办？
4. [模型大气](resources/atmospheres.md) · 目标星落在网格外怎么办？
5. [分析软件](resources/README.md#选软件之前) · 复现实验要记录哪些版本、输入文件和设置？

### 动手练习

| 练习 | 怎么做？ | 怎么核对？ |
| --- | --- | --- |
| 1. [找太阳钠双线](basics/README.md) | 用 HARPS 观测，选 `waveobs` 和 `flux`，画局部光谱 | 在图上标明坐标、单位和双线位置。谱线过于密集时，缩小横轴范围 |
| 2. [量一条吸收线](tutorials/README.md) | 先算五点模拟线，再缩窄窗口，最后换一条太阳铁线 | 列表记录窗口、连续谱和等效宽度。40 mÅ 只对应完整的模拟线 |
| 3. [哪颗星的铁丰度更高？](tutorials/synthetic.md) | 比较两条模拟铁线，分别改变铁丰度和激发温度 | 比较两幅图中三条模拟谱的线深排序 |

前两项练习共用一份太阳光谱：先认钠双线，再量 Fe I 615.1618 nm 附近的吸收面积。做第三项练习前，可以先用[弱线近似](analysis/abundance.md)预测铁丰度翻倍时等效宽度会怎样变化。

## 四、进阶专题

| 手头的问题 | 从哪里读起？ | 推导与应用 |
| --- | --- | --- |
| 一整个谱级的背景弯曲，哪里还能找到连续谱？ | [双窗口归一化](analysis/normalization.md) | [α 形状与两次局部拟合](analysis/afs.md) |
| 一组浅线怎样给出一个速度？ | [视向速度](parameters/radial_velocity.md) | [互相关、最大似然与多谱级合并](analysis/ccf.md) |
| 互相关峰的宽度能直接当作自转速度吗？ | [谱线展宽](physics/broadening.md) | [互相关与展宽函数](analysis/broadening_function.md) |
| 为什么线翼有时比谷底更有助于测速？ | [分辨本领](basics/resolution.md) | [光子计数与速度精度](analysis/velocity_precision.md) |
| 温度和丰度都能改变线深，怎样区分？ | [光谱拟合](analysis/fitting.md) | [谱线响应、参数简并与协方差](analysis/responses.md) |

想从物理上推一遍线强，可以依次展开[静力平衡](physics/atmosphere.md)、[辐射转移的形式解](physics/transfer.md)、[萨哈与玻尔兹曼分布](physics/populations.md)和[生长曲线](analysis/abundance.md)。若文献用了丰度修正，再看[能级布居偏离热平衡的影响](physics/lte.md)。

[首页](README.md) · [延伸阅读](references.md) · [研讨班资料](slides/README.md) · [参与编写](CONTRIBUTING.md)
