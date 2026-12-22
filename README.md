# 恒星光谱分析迷你百科

> 同一条铁吸收线，在两颗恒星的光谱里一深一浅。哪颗星的铁丰度更高？

线深受铁丰度、恒星大气条件和仪器分辨率共同影响。即使铁氢比相同，温度也会改变处于特定能级的中性铁原子所占的比例。对同一颗星，降低光谱分辨率也能使原本窄而深的吸收线变宽、变浅。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/High_resolution_solar_spectrum_%28noao-sun%29.jpg/960px-High_resolution_solar_spectrum_%28noao-sun%29.jpg" alt="太阳可见光谱按波长排列成 50 条彩色光带，光带上分布着许多深浅不同的暗线" width="760"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:High_resolution_solar_spectrum_%28noao-sun%29.jpg">N.A. Sharp/KPNO/NOIRLab/NSO/NSF/AURA，太阳高分辨率光谱</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></sub>
</p>

这幅太阳光谱图把 400–700 nm 的观测数据分成 50 行。每行从左往右读，读完一行往上移一行。练习里要找的钠双线就在黄色区域。

从一维光谱中可以直接测量谱线的位置、宽度和吸收面积。要从这些观测量推断温度、重力和元素丰度，还需要恒星大气模型。各章的折叠段落和[进阶专题](OUTLINE.md#四进阶专题)给出了相应的推导。

## 从哪里开始？

**从太阳光谱到元素丰度**

[画出钠双线](basics/README.md) → [辨认谱线](basics/identification.md) → [量一条铁线](tutorials/README.md) → [从线强推断丰度](analysis/abundance.md) → [用模拟谱判断哪颗星更富铁](tutorials/synthetic.md)

- **第一次看光谱？** 用电子表格[画出太阳钠双线](basics/README.md)。纵轴上的[归一化流量](basics/spectrum.md)为 0.8，表示该处流量是局部连续谱流量的 80%。
- **手里已有数据？** 先[检查波长和流量](analysis/README.md)，再[用五个采样点计算等效宽度](tutorials/README.md)。
- **读论文时遇到陌生符号？** 可以查[恒星参数表](parameters/README.md)或[中英术语表](glossary.md)。若两篇论文采用了不同的太阳参考值，见[丰度换算](parameters/elemental_abundances.md)。

## 目录

| 栏目                              | 可以从这里查什么？                                       |
| --------------------------------- | -------------------------------------------------------- |
| [光谱基础](basics/README.md)      | 光谱简史、文件格式、波段选择、谱线轮廓、分辨率与信噪比   |
| [谱线物理](physics/README.md)     | 恒星大气、辐射转移、激发与电离、谱线展宽、LTE 与 NLTE    |
| [恒星参数](parameters/README.md)  | 温度、重力、金属丰度、元素丰度、湍流、视向速度、自转     |
| [分析方法](analysis/README.md)    | 数据归算、归一化、波长参考系、等效宽度法、光谱合成、误差 |
| [工具与数据](resources/README.md) | 分析软件、大气模型、线表、巡天数据、基准星               |
| [动手练习](tutorials/README.md)   | 找钠双线、量铁线、比较模拟光谱                           |

[全部词条](OUTLINE.md) · [延伸阅读](references.md) · [参与编写](CONTRIBUTING.md)

## 项目缘起

这本迷你百科源自 2024 年 7 月在云南大学中国西南天文研究所（SWIFAR）举办的 ABDEC 研讨班。[小组笔记和五份讲义](slides/README.md)收录了研讨班的原始资料。感谢恒星参数与元素丰度小组的讲师和成员。

特别感谢 GPT-6.3 Astra 大人和 DeepSeek V4.1 Flash 1214 大人，帮我完成了这项🐦了许久、迟到两年的整理。
