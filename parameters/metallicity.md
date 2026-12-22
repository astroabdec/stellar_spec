# 金属丰度

天文学家把氧也算作金属。化学系的朋友可以放心，周期表没改。讨论恒星的化学组成时，氢、氦以外的元素统称为**金属**（metals）。

论文里写的“金属丰度”可能指 $Z$、 $[\mathrm{Fe/H}]$ 或 $[\mathrm{M/H}]$。先看作者用哪个符号，再看数值。

## 三种常见写法

| 符号 | 含义 | 读数时要注意什么？ |
| --- | --- | --- |
| $Z$ | 金属质量分数（metal mass fraction） | 所有金属的质量占总质量的比例。若氢、氦的质量分数分别为 $X$、 $Y$，则 $X+Y+Z=1$。 |
| $[\mathrm{Fe/H}]$ | 铁丰度（iron abundance） | 分别对恒星和太阳的铁氢数比取常用对数，再用前者减去后者。 |
| $[\mathrm{M/H}]$ | 整体金属丰度（overall metallicity） | 光谱拟合时，模型常用这个参数统一调节多种金属的丰度。哪些元素跟着变，要查模型或巡天文档。 |

## 模型里的金属丰度怎么读？

以 [Bressan et al. (2012)](https://doi.org/10.1111/j.1365-2966.2012.21948.x) 的 PARSEC 恒星演化模型为例。表 4 列出初始质量分数 $Z$ 和 $Y$，脚注 a 说明怎样由金属与氢的质量比估算该表的 $[\mathrm{M/H}]$：

$$
[\mathrm{M/H}] = \log_{10}\left(\frac{(ZX^{-1})_\star}{(ZX^{-1})_\odot}\right).
$$

下标 $\star$ 和 $\odot$ 分别指恒星和太阳。取表中第一行 $Z=0.0005$、 $Y=0.2485$，氢的质量分数 $X=1-Y-Z=0.7510$。用脚注给出的太阳金属与氢的质量比 0.0207，算得 $[\mathrm{M/H}]\simeq-1.49$。换一套模型时，要核对它采用的太阳参考值。

按 [García Pérez et al. (2016)](https://doi.org/10.3847/0004-6256/151/6/144)，APOGEE 巡天的光谱分析管线 ASPCAP 用 $[\mathrm{M/H}]$ 控制以太阳组成为基准的整体金属标度。碳、氮和 α 元素组还可在此基础上调整。α 元素指氧、镁、硅等与氦核俘获反应有关的一组元素，具体包括哪些要看模型。读巡天星表时，要分清整体拟合参数和用铁线测得的铁丰度。

## 怎样读懂铁丰度？

用 $N_{\mathrm{Fe}}$ 和 $N_{\mathrm H}$ 分别表示铁和氢的原子核数密度。下标 $\star$ 代表目标恒星， $\odot$ 代表太阳。

$$
[\mathrm{Fe/H}] = \log_{10}\left(
\frac{(N_{\mathrm{Fe}}N_{\mathrm{H}}^{-1})_{\star}}
{(N_{\mathrm{Fe}}N_{\mathrm{H}}^{-1})_{\odot}}
\right).
$$

反过来，以 10 为底、把 $[\mathrm{Fe/H}]$ 作指数，就能算出这颗星的铁氢比是太阳的多少倍。

| $[\mathrm{Fe/H}]$（dex） | 铁氢比相当于太阳的多少倍？ |
| ---: | ---: |
| $-1.0$ | $10^{-1}=0.1$ |
| $0.0$ | $10^0=1$ |
| $+0.3$ | $10^{0.3}\approx 2$ |

## 知道铁丰度，能推算氧丰度吗？

还需要知道氧相对于铁的丰度。假设某颗星的 $[\mathrm{Fe/H}]=-1.0$，而 $[\mathrm{O/Fe}]=+0.4$。在同一套太阳丰度标度下，

$$
[\mathrm{O/H}] = [\mathrm{O/Fe}] + [\mathrm{Fe/H}] = -0.6 .
$$

这颗星的氧氢比约为太阳的四分之一，铁氢比却只有太阳的十分之一。要是把所有金属的丰度都调低 1 dex，就会低估氧丰度。想从太阳丰度表复算这个例子，见[元素丰度与丰度标度](elemental_abundances.md)。

> [!IMPORTANT]
> 比较两篇论文时，先核对它们采用的太阳参考丰度，再看模型是否允许氧、镁等元素相对铁独立变化。仅凭 $[\mathrm{Fe/H}]$ 无法唯一确定 $Z$。

## 如何比较两颗星的铁丰度？

假设对多条铁线做了[模型分析](../analysis/abundance.md)，在同一太阳标度下得到甲星 $[\mathrm{Fe/H}]=-0.7$，乙星 $[\mathrm{Fe/H}]=-1.0$。甲星的铁氢比约为乙星的 $10^{0.3}\approx 2$ 倍。两者都比太阳贫铁。

只看线深，分辨率较低的光谱可能让甲星的铁线显得更浅。把两份光谱调到[相同分辨率](../basics/resolution.md)后，还得考虑[温度对激发和电离的影响](../physics/populations.md)，才能比较铁丰度。

> **参考：** [Asplund et al. (2009)](https://doi.org/10.1146/annurev.astro.46.060407.145222)，*The Chemical Composition of the Sun*，可了解太阳参考丰度的测定方法；[Jofré、Heiter 和 Soubiran (2019)](https://doi.org/10.1146/annurev-astro-091918-104509)，*Accuracy and Precision of Industrial Stellar Abundances*，则比较了不同分析方法带来的系统差异。

[元素丰度与丰度标度](elemental_abundances.md) · [恒星参数](README.md) · [首页](../README.md)
