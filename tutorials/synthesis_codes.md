# 换一个合成程序，差异从哪一步出现？

**实验方案。**
先在 iSpec 中分别调用 MOOG 和 Turbospectrum，给定同一组太阳参数，
合成 Fe I 615.162 nm 附近的光谱。
先比较两份计算结果，最后再引入观测谱。
也可以选择其他[合成程序](../resources/synthesis_codes.md)，前提是能明确两者共用的物理假设。

## 先固定输入

1. **大气结构。**
   选同一份一维 LTE 模型，记录文件名、几何假设、温度、表面重力和金属度。
   若要转换格式，抽查对应深度的温度和压强。
2. **成分和跃迁。**
   统一太阳丰度标度、铁丰度与微观湍流。
   先用[上一节 A 组](line_list_comparison.md)的目标线，再用 C 组的完整线表。
   核对程序实际读入的跃迁和阻尼参数。
3. **波长网格。**
   例如合成 615.0–615.3 nm，保留两端余量。
   两次计算用同一组采样点，统一空气或真空波长。

## 先确认能拿到哪些输出

以 [iSpec v2023.08.04](../resources/ispec.md) 的 Python 接口为例。
先用 `generate_fundamental_spectrum` 分别选用 `moog` 和 `turbospectrum`，保存波长和返回的 `flux`，记录各自的流量标度。
这条路径关闭了宏观湍流、自转和仪器展宽的后处理。
[通用合成入口](https://github.com/marblestation/iSpec/blob/v2023.08.04/ispec/synth/common.py#L62) `generate_spectrum` 有预设展宽，直接沿用默认值后再卷积可能重复展宽。

这个版本的 [MOOG 封装](https://github.com/marblestation/iSpec/blob/v2023.08.04/ispec/synth/moog.py#L267)和 [Turbospectrum 封装](https://github.com/marblestation/iSpec/blob/v2023.08.04/ispec/synth/turbospectrum.py#L262)都只返回一列流量。
先确认两边的归一化约定一致，再比较轮廓。
若无法确认，暂停面积和丰度比较，记录缺少的信息。

若想单独比较物理连续谱，需要另行核实原生程序怎样输出总流量和连续谱。
仅凭一条归一化轮廓无法恢复这两个量。

## 逐步比较

| 步骤 | 保存什么？ | 如果这一步才出现差异，先查什么？ |
| --- | --- | --- |
| 只合成目标线 | 未加后处理展宽的轮廓、流量标度 | 丰度换算、连续吸收、阻尼参数和大气结构 |
| 加入邻线 | 两份光谱相减的残差 | 程序忽略了哪些跃迁？分子数据是否相同？ |
| 加上相同的自转和仪器展宽 | 匹配到分辨本领 42 000 的光谱 | 是否重复卷积？核的面积是否为 1？ |
| 对照同一份 [HARPS 观测](observed_synthetic.md#怎样复算)，只拟合铁丰度 | 最优丰度、窗口内的等值宽度和残差 | 像素权重、掩膜、连续谱和优化条件 |

最后一步可给两个程序同一列试探丰度，逐一计算相同像素上的残差平方和。
画出两条“残差平方和随丰度变化”的曲线。
若最小值落在试探范围边缘，先扩展范围。
若某项输入无法统一，把它写入记录，解释差异时保留这一可能性。

## 实验记录

<div align="center">

| 程序及版本 | 模型、线表版本及未统一的设置 | 固定丰度时的等值宽度（mÅ） | 拟合所得铁丰度 $A(\mathrm{Fe})$ |
| --- | --- | ---: | ---: |
| MOOG | 待记录 | 待测 | 待拟合 |
| Turbospectrum | 待记录 | 待测 | 待拟合 |

</div>

> **参考：** 程序间的文献比较见 [Blanco-Cuaresma (2019)](https://doi.org/10.1093/mnras/stz549)。
> 菜单和输入参数见 [iSpec 合成说明](https://www.blancocuaresma.com/s/iSpec/manual/usage/synthesis)。
> 上表供本实验填写，文献中的结果取决于原作者的样本和配置。

[下一步：怎样读拟合残差](../analysis/fitting.md) · [动手练习](README.md#对照实验) · [首页](../README.md)
