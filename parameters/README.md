# 恒星参数

## 从测到的现象出发

| 图上发生了什么？ | 可能的解释 | 怎么区分？ |
| --- | --- | --- |
| 多条线一起向红端移动 | 恒星与观测者的相对运动 | 算每条线的相对位移，再核对[观测参考系](../analysis/frames.md) |
| 线变宽了，面积几乎不变 | 仪器展宽、自转或宏观湍流 | 先[匹配分辨率](../basics/resolution.md)，再比较不同线的轮廓 |
| 两条铁线的吸收面积增幅不同 | 温度、丰度或饱和程度改变 | [比较激发能不同的线](../tutorials/synthetic.md)，再按强弱分组 |
| Fe I 与 Fe II 给出的铁丰度不一致 | 温度、电子压强或能级布居假设有偏差 | 先用[独立的温度和重力约束](../resources/benchmarks.md)，再检查 [NLTE 修正](../physics/lte.md) |

## 怎样读参数表？

- 大气与组成：[有效温度](temperature.md) · [表面重力](gravity.md) · [金属度](metallicity.md) · [元素丰度](elemental_abundances.md)
- 速度与轮廓：[微观与宏观湍流](turbulence.md) · [视向速度](radial_velocity.md) · [投影自转速度](rotation.md)

| 物理量 | 常用符号 | 读结果时先看什么？ |
| --- | --- | --- |
| 有效温度（effective temperature） | $T_{\mathrm{eff}}$ | 单位为 K。由恒星表面单位面积的总辐射流量定义，和某一层大气的局部温度有区别。 |
| 表面重力（surface gravity） | $\log g$ | 通常取以 $\mathrm{cm\ s^{-2}}$ 为单位的表面重力数值的常用对数。 |
| 金属度（metallicity） | $Z$、 $[\mathrm{M/H}]$ | $Z$ 是氢和氦以外元素的质量分数； $[\mathrm{M/H}]$ 常表示模型的整体金属标度。 |
| 铁丰度（iron abundance） | $[\mathrm{Fe/H}]$ | 铁氢原子数比相对太阳参考值的对数差，见[怎样读懂铁丰度](metallicity.md#怎样读懂铁丰度)。 |
| [元素丰度（elemental abundance）](elemental_abundances.md) | $A(X)$、 $[X/H]$、 $[X/Fe]$ | 先查所用的丰度标度和太阳参考值。 |
| 微观与宏观湍流（micro- and macroturbulence） | $\xi$、 $v_{\mathrm{mac}}$ | 在常见的一维模型中，微观湍流可改变饱和线的等值宽度；宏观湍流常用轮廓卷积来描述。 |
| 视向速度（radial velocity） | $v_r$ | 先核对速度参考系、正负号和已做过的修正。 |
| 投影自转速度（projected rotational velocity） | $v\sin i$ | 只测得投影量时，无法单独确定赤道自转速度和倾角。 |

## 读一个数

若一颗星的 $[\mathrm{Fe/H}]=-1$，它的铁与氢的原子数之比是所采用太阳参考值的十分之一。
氧氢比也一样吗？
见[金属度](metallicity.md)中的算例。

> **参考：** [基准星的温度与重力](../references.md#恒星温度与表面重力) · [太阳丰度、线表与误差来源](../references.md#化学组成与丰度标度)。

总目：[全部词条与学习路线](../OUTLINE.md) · [首页](../README.md)
