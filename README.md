# 恒星光谱分析迷你百科

> 同一条铁吸收线，在两颗恒星的光谱里一深一浅。
> 哪颗星的铁丰度更高？

线深受铁丰度、恒星大气条件和仪器分辨率共同影响。
即使铁氢比相同，温度也会改变处于特定能级的中性铁原子所占的比例。
对同一颗星，降低光谱分辨率也能使原本窄而深的吸收线变宽、变浅。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/High_resolution_solar_spectrum_%28noao-sun%29.jpg/960px-High_resolution_solar_spectrum_%28noao-sun%29.jpg" alt="太阳可见光谱按波长排列成 50 条彩色光带，光带上分布着许多深浅不同的暗线" width="760"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:High_resolution_solar_spectrum_%28noao-sun%29.jpg">N.A. Sharp/KPNO/NOIRLab/NSO/NSF/AURA，太阳高分辨率光谱</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></sub>
</p>

这幅太阳光谱图把 400–700 nm 的观测数据分成 50 行。
每行从左往右读，读完一行往上移一行。
练习里要找的钠双线就在黄色区域。

从一维光谱中可以直接测量谱线的位置、宽度和吸收面积。
要从这些观测量推断温度、重力和元素丰度，还需要恒星大气模型。
各章的折叠段落和[进阶专题](OUTLINE.md#进阶专题)给出了相应的推导。

## 从哪里开始？

第一次接触光谱，准备一张纸和一个电子表格就能开始。
先读[一份只有五行的光谱](basics/first_steps.md)，再按下面五个问题边读边做。
想直接动手，可以从[三项入门练习](tutorials/README.md#入门练习)开始。
已有明确的测量目标，就按[丰度、速度或自转](OUTLINE.md#从观测量到恒星参数)选一条路线。

| 问题 | 读什么、做什么 | 做完能交出什么？ |
| --- | --- | --- |
| 两条暗线是钠吗？ | [画太阳光谱](basics/README.md#怎样认出太阳光谱中的钠双线)，用实验室波长[预言第二条线的位置](basics/identification.md) | 一张标出波长、流量和预测位置的图 |
| 为什么这里少了光？ | [看一层气体怎样吸收和发光](physics/transfer.md)，再看[哪些原子参与吸收](physics/populations.md) | 一幅光路图，说明同一种气体何时显亮、何时显暗 |
| 吸收有多强？ | [量一条太阳铁线](tutorials/README.md#怎样测量吸收线的等值宽度)，再[改变分辨率和积分窗口](physics/broadening.md#窗口太窄会漏掉多少吸收) | 带单位、窗口和连续谱取法的测量记录 |
| 更深就意味着铁更多吗？ | [比较两条模拟铁线](tutorials/synthetic.md)，用[激发温度与能级布居](physics/populations.md)解释排序 | 一项判断和一条能区分两种解释的证据 |
| 换一份数据还成立吗？ | [对照三份光谱](tutorials/observed_synthetic.md)，再[自己设计一次测量](tutorials/project.md) | 一张残差图和一份可复算的小报告 |

量过太阳铁线，可以[从 48.1 mÅ 反演铁丰度](tutorials/iron_abundance.md)；想自己从档案选数据，可以[量织女星的 Hα](tutorials/archive_to_measurement.md)。

- **想测恒星运动？**
  从第一步转到[用波长位移测速度](OUTLINE.md#测速度从一条线到一段光谱)。
- **想判断线宽来自仪器还是自转？**
  从[分辨本领](basics/resolution.md)进入[测自转](OUTLINE.md#测自转先查仪器再看恒星)。
- **已有自己的数据？**
  先做[质量检查](analysis/quality.md)再[选择软件](resources/software.md)。
- **读论文时遇到陌生符号？**
  可以查[恒星参数表](parameters/README.md)或[中英术语表](glossary.md)。
  若两篇论文采用了不同的太阳参考值，见[丰度换算](parameters/elemental_abundances.md)。

## 目录

<div align="center">

| 栏目                              | 可以从这里查什么？                                       |
| --------------------------------- | -------------------------------------------------------- |
| [光谱基础](basics/README.md)      | 光谱简史、文件格式、波段选择、谱线轮廓、分辨率与信噪比   |
| [谱线物理](physics/README.md)     | 恒星大气、辐射转移、激发与电离、谱线展宽、LTE 与 NLTE    |
| [恒星参数](parameters/README.md)  | 温度、重力、金属度、元素丰度、湍流、视向速度、自转     |
| [分析方法](analysis/README.md)    | 数据归算、归一化、波长参考系、等值宽度法、光谱合成、误差 |
| [工具与数据](resources/README.md) | 分析软件、大气模型、线表、巡天数据、基准星               |
| [动手练习](tutorials/README.md)   | 找钠双线、量铁线、比较模拟光谱、[做对照实验](tutorials/README.md#对照实验) |

</div>

## 项目缘起

这本迷你百科源自 2024 年 7 月在云南大学中国西南天文研究所（SWIFAR）举办的 ABDEC 研讨班。
[小组笔记和五份讲义](slides/README.md)收录了研讨班的原始资料。
感谢恒星参数与元素丰度小组的讲师和成员。

特别感谢 GPT-6.3 Astra 大人和 DeepSeek V4.1 Flash 1214 大人，帮我完成了这项🐦了两年的整理。

[全部词条与学习路线](OUTLINE.md) · [延伸阅读](references.md) · [参与编写](CONTRIBUTING.md)
