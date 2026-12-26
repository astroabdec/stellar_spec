# 高分辨率光谱提取恒星参数和元素丰度<br />Stellar Parameters Extraction & Abundance Analysis with Hi-Res. Spectra

2024.7.12-2024.7.16，云南大学中国西南天文研究所 SWIFAR

> **资料说明：** 这里保留研讨班笔记和校注。第一次学习请从[五点光谱](basics/first_steps.md)开始，按[完整目录](OUTLINE.md)查阅现行词条。安装步骤、版本提示和资料来源分别见[软件选择](resources/software.md)、[iSpec 安装与入门](resources/ispec.md)和[延伸阅读](references.md)。

## 准备工作 Prerequisites

- **辐射转移代码 Radiative Transfer Code**

    辐射转移代码模拟辐射在星际介质或恒星大气中的传播、吸收、发射和散射。~~按照对局部热动平衡的假设，可以将辐射转移代码分为局部热动平衡（Local Thermodynamic Equilibrium，或 LTE） 和非局部热动平衡（Non-LTE，或 NLTE） 两大类。~~ 同一套代码可以支持不同的计算方式。下表比较局部热动平衡（local thermodynamic equilibrium，LTE）和非局部热动平衡（non-LTE，NLTE）处理。

    | 比较项 | LTE | NLTE |
    | --- | --- | --- |
    | **基本假设** | ~~各小区域与局部辐射场热平衡~~ 激发和电离分布服从局部温度、电子密度等决定的玻尔兹曼和萨哈关系。 | ~~考虑整体辐射场对局部气体状态的影响，不假设局部平衡~~ 允许能级布居偏离 LTE 值。 |
    | **适用条件** | ~~适于高密度及低温环境，辐射场普朗克且各向同性~~ 碰撞足以使相关能级布居接近 LTE 值时，通常适用。 | ~~适于低密度及高温环境，辐射场可能非普朗克~~ 当辐射过程使布居显著偏离 LTE 值时，需要考虑 NLTE。 |
    | **辐射过程** | ~~与局部热平衡相匹配~~ 辐射场不必服从局部普朗克分布。 | ~~需处理辐射过程与局部热平衡不匹配的情况~~ 辐射场与能级布居相互影响。 |
    | **碰撞过程** | ~~碰撞足以维持热平衡~~ 碰撞有助于维持局部平衡。 | ~~在稀薄大气中碰撞不足以维持平衡~~ 碰撞和辐射跃迁共同影响布居。 |
    | **计算复杂度** | ~~相对简单，仅需考虑局部条件~~ 可由局部条件计算布居，仍需计算辐射转移。 | 稳态下通常需联立统计平衡和辐射转移方程。 |
    | **准确性** | ~~在高金属丰度星体中结果较准确，但在贫金属星体中可能不准确~~ 偏差取决于恒星大气条件和具体跃迁。 | ~~即使在贫金属星体中也能有准确结果~~ 贫金属星的某些谱线需要较大的 NLTE 修正（[Lind et al. 2022](https://doi.org/10.1051/0004-6361/202142195)），结果仍依赖原子数据和模型原子。 |
    | **优点** | 计算简便 | ~~能精确描述复杂的辐射与物质相互作用~~ 能描述辐射对布居的非局部影响。 |
    | **缺点** | ~~在高辐射或低密度环境下可能不准确~~ 忽略布居偏离 LTE 对线强的影响。 | 自洽求解需要更多计算资源。 |

    常见的辐射转移代码和集成转移代码的工具有

    - **iSpec**

        iSpec 是一个用于光谱分析的开源框架，能够创建光谱库并确定天体物理参数。它集成了多个辐射转移代码，并支持 SAMP 协议以实现与其他天文软件的互操作性。
        安装步骤见[《iSpec 安装与入门》](resources/ispec.md)（原 Notion 讲义修订版）或[官方安装指南](https://www.blancocuaresma.com/s/iSpec/manual/installation)。

        iSpec is an open-source framework for spectral analysis, capable of creating spectral libraries and determining astrophysical parameters.
        It integrates with various radiative transfer codes and supports the SAMP protocol for interoperability with astronomical software.
        See the [official installation guide](https://www.blancocuaresma.com/s/iSpec/manual/installation) or the [Chinese guide](resources/ispec.md), now maintained here as a continuation of the original Notion notes.

    - SME (Spectroscopy Made Easy) 与 pySME：早期版本的 SME 见 [Valenti & Piskunov (1996)](https://aas.aanda.org/articles/aas/abs/1996/12/dst6803/dst6803.html)，演化见 [Piskunov & Valenti (2017)](https://doi.org/10.1051/0004-6361/201629124)，Python 版本见 [Wehrhahn et al. (2023)](https://doi.org/10.1051/0004-6361/202244482)。

        [SME](https://www.stsci.edu/~valenti/sme.html) 是一款基于 IDL 的光谱分析软件，集成于 iSpec 中。其具有如下特色：

        - **双模式丰度计算** ~~SME 既可以执行 LTE 计算，也可以进行 NLTE 计算，无需配置多套代码。~~

          > **校注：** SME 的 LTE 计算覆盖常规谱线；NLTE 通过预先算好的能级偏离系数网格实现，对部分元素提供网格（详见：[Piskunov et al. 2017](https://www.aspbooks.org/publications/510/509.pdf)；[PySME NLTE](https://pysme-astro.readthedocs.io/en/latest/concepts/nlte.html)）。
        - **多参数光谱拟合** 通过非线性最小二乘法，SME 能够同时考虑恒星参数（如有效温度、表面重力），元素丰度，旋转展宽等多个参数，求解当前输入恒星光谱对应参数的最优解。
        - **广泛应用** ~~SME 在多个大型天文学项目中得到广泛应用，如 GALAH 和 APOGEE。这些项目依赖于 SME 的高精度分析能力来研究恒星和银河系的化学演化。~~

          > **校注：** 大型巡天各有自己的分析流程。GALAH DR3 用 SME 做光谱分析，DR4 再用 SME 生成的合成光谱训练神经网络，同时拟合参数与丰度（详见：[GALAH Analysis](https://www.galah-survey.org/details/analysis/)、[GALAH DR4 Overview](https://www.galah-survey.org/dr4/overview/)）。APOGEE 则由 ASPCAP 用 FERRE 把观测谱与预先算好的合成光谱格做卡方拟合（详见：[SDSS DR17 ASPCAP](https://www.sdss4.org/dr17/irspec/aspcap)）。

        在此基础上，学者们开发了[pySME](https://github.com/SpectroscopyMadeEasy/PySME)。 pySME 重构了原始 SME 中基于商业软件 IDL 的代码，同时保留了 SME 基于 C++ 和 FORTRAN 的核心计算功能，使研究人员可以更自由地访问和利用这一工具。
        在本次研讨班中，我们使用 pySME 进行光谱分析。
        有关 PySME 的安装和使用，请参阅[PySME 快速上手指南](slides/ABDEC2024-pySME_quick_guide-Jian.pdf)或[PySME GitHub](https://github.com/SpectroscopyMadeEasy/PySME)。

    - MOOG 与 pyMOOG

        [MOOG](https://www.as.utexas.edu/~chris/moog.html) 是一款基于 Fortran 和 SM 的光谱分析软件，可以执行 LTE 计算，同样集成于 iSpec 中。
        [pyMOOG](https://github.com/MingjieJian/pymoog)是 MOOG 的 Python 封装，其基于解耦了原始 MOOG 程序中用于绘图的商业代码 SM 的[MOOG_NOSM](https://github.com/MingjieJian/moog_nosm)，让使用者可以更自由地使用 MOOG 进行光谱分析。此外，pyMOOG 能够为单条谱线生成生长曲线 (curve-of-growth, cog)，有助于研究特定谱线的等效宽度在不同丰度水平下的变化。
        有关 pyMOOG 的安装和使用，请参阅[pyMOOG文档](https://pymoog.readthedocs.io/en/latest/)。

    其他辐射转移与光谱分析工具：
    - [KORG](https://github.com/ajwheeler/Korg.jl)

        基于 Julia 实现的辐射转移代码，支持 LTE 计算。同时，KORG 支持 VALD、Kurucz 等线表。Python 中可用 [korg.py](https://github.com/Korg-project/korg.py) 调用，它经 juliacall 驱动 Korg.jl（详见：[Korg 安装说明](https://ajwheeler.github.io/Korg.jl/stable/install/)）。

    - [SPECTRUM](https://www.appstate.edu/~grayro/spectrum/spectrum.html)

        iSpec 内置的辐射转移代码之一，支持 LTE 计算。

    - [Turbospectrum](https://github.com/bertrandplez/Turbospectrum_NLTE)

        iSpec 内置的辐射转移代码之一，支持 LTE 计算；v20 起支持 NLTE 计算（详见：[Gerber et al. 2023](https://doi.org/10.1051/0004-6361/202243673)）。

    - Spectrum Investigation Utility (SIU)（[Zhang et al. 2016](https://doi.org/10.3847/1538-4357/833/2/137)）

        基于 Fortran 和 IDL 的光谱分析软件，支持 NLTE 计算。

        > **校注：** SIU 由 Reetz (1991) 开发，是运行在 IDL 环境中的 Fortran 代码；NLTE 计算则是把 DETAIL 算出的偏离系数输入 SIU（详见：[Zhang et al. 2016](https://doi.org/10.3847/1538-4357/833/2/137)；[*Spectral Synthesis Codes and Methods of Analysis*](https://link.springer.com/chapter/10.1007/978-3-319-06956-2_24)，Springer，2014）。

- **恒星大气模型与线表 Stellar Atmosphere Model & Line List**

    恒星大气模型是用于模拟恒星大气中辐射转移的理论模型，通常包括恒星大气的温度、密度、压强等参数。
    线表则是用于描述恒星大气中各种元素和分子的吸收线的位置和强度的数据表格。通常线表中包含了各种元素和分子的吸收线的波长、强度等信息。

    常见的恒星大气模型有
    - [ATLAS](https://wwwuser.oats.inaf.it/castelli/grids.html)

    - [MARCS](https://marcs.astro.uu.se/)

    - [Kurucz](http://kurucz.harvard.edu/grids.html)
    - [PHOENIX](https://phoenix.astro.physik.uni-goettingen.de/)

    常见的线表有
    - [VALD (Vienna Atomic Line Database)](http://vald.astro.uu.se/~vald/php/vald.php)

        VALD 是原子与分子线表数据库，用户可以按需要筛选谱线。
        下载 VALD 线表需要提前注册账号，请访问[VALD注册界面](http://vald.astro.uu.se/~vald/php/vald.php?docpage=contact.html)，注册账号并下载。
        VALD 线表的使用可参考[pySME 使用指南](slides/ABDEC2024-pySME_quick_guide-Jian.pdf)中与 VALD 相关的介绍。

    - [Kurucz 线表](http://kurucz.harvard.edu/linelists.html)

    - [NIST (National Institute of Standards and Technology)](https://www.nist.gov/pml/atomic-spectra-database)

    **拓展阅读**
    - Jofré et al. (2019). [*Accuracy and Precision of Industrial Stellar Abundances*](https://doi.org/10.1146/annurev-astro-091918-104509)
    - Hansen et al. (2013). [*LTE or non-LTE, that is the question. The NLTE chemical evolution of strontium in extremely metal-poor stars*](https://doi.org/10.1051/0004-6361/201220584)
    - [*NLTE-Basic concepts*](https://home.ifa.hawaii.edu/users/kud/teaching_16/7_Non_LTE.pdf)

## 恒星参数估算与提取 Stellar Parameters Estimation & Extraction

恒星参数及其运动会影响其光谱的形状和位置。
当原子和分子吸收特定频率的能量时，它们会跃迁到新的能级，在光谱中形成特定波长的吸收线。
这些吸收线的具体位置和强度，既反映恒星的物理状态（有效温度 $T_\mathrm{eff}$，表面重力 $\log{g}$，微观湍流速度 $\xi_t$ 等），同时揭示了恒星大气中元素和分子的丰度（ $\mathrm{[M/H]}$， $\mathrm{A(X)}$ 等）。
除此之外，恒星沿视线方向上的运动（即视向速度 $v_r$），自转（对应投影旋转速度 $v\sin{i}$） 等会在光谱上产生多普勒效应，进一步影响谱线的位置和形状。
在从观测光谱中精确地提取恒星参数和元素丰度之前，首先需要对这些参数进行初步估算。恰当的初始参数估计能够缩小参数的搜索范围，优化计算效率和结果的精确性。

~~总的来说，大部分恒星的 $T_\mathrm{eff}$ 和 $\log{g}$ 可以通过 Balmer 线的等效宽度和形状来确定。~~ 对于有效温度约为 4500–8000 K 的矮星和巨星，常用归一化的巴耳末线翼拟合有效温度。线翼对表面重力的敏感性通常较弱（[Amarsi et al. 2018](https://doi.org/10.1051/0004-6361/201732546)）。

~~对于高温恒星，由于氢原子的电离平衡性不再成立，因此需要使用其他方法来确定 $T_\mathrm{eff}$ 和 $\log{g}$。~~ 对较热的恒星，巴耳末线翼对表面重力也很敏感。结合独立的温度估计，有助于用线翼约束表面重力（[Effective Temperature Determination](https://link.springer.com/chapter/10.1007/978-3-319-06956-2_8)）。

金属丰度 $\mathrm{[M/H]}$ 可以通过各种金属元素的吸收线的等效宽度和形状来确定。

~~微观湍流速度 $\xi_t$ 可以通过谱线的宽度来确定。~~ 在一维分析中，常调节 $\xi_t$，使各条 Fe I 线给出的铁丰度与约化等效宽度 $\log_{10}(W_\lambda\lambda^{-1})$ 之间没有显著趋势。部分饱和的线比弱线对 $\xi_t$ 更敏感（[Mucciarelli 2011](https://doi.org/10.1051/0004-6361/201015814)）。

视向速度 $v_r$ 和投影旋转速度 $v\sin{i}$ 可以通过谱线的中心位置和形状来确定。

### 有效温度 Effective Temperature $T_\mathrm{eff}$

~~有效温度指和某天体发出等量电磁辐射的黑体的温度。~~ 如果一个黑体与恒星的表面积相同，辐射总功率也相同，它的温度就是这颗恒星的有效温度。恒星表面的辐射总流量为 $F_{\mathrm{bol}}=\sigma T_{\mathrm{eff}}^4$（[astro4edu 术语表](https://astro4edu.org/resources/glossary/term/440)）。

~~模型依赖的方法通常基于理论预测，而非模型依赖的方法则直接从观测数据中提取信息。~~ 不同测温方法对模型的依赖程度不同。

- ~~通过绝对流量确定 $T_\mathrm{eff}$（唯一非模型依赖方法）~~ 结合地球处接收的消光改正后总流量与恒星角直径确定 $T_\mathrm{eff}$。角直径测得足够精确时，误差可能主要来自总流量（[González Hernández & Bonifacio 2009](https://doi.org/10.1051/0004-6361/200810904)；[Davis et al. 2007](https://doi.org/10.1071/AS07017)）。
- **通过色指数确定 $T_\mathrm{eff}$**
- ~~通过绝对热星等 $M_\mathrm{bol}$ 确定 $T_\mathrm{eff}$~~ 由绝对热星等推得总光度 $L$，再结合半径 $R$ 求有效温度： $L=4\pi R^2\sigma T_{\mathrm{eff}}^4$。
- **红外流量法**（IRFM，详见 [Casagrande et al. 2010](https://doi.org/10.1051/0004-6361/200913204)）

### 表面重力 Surface Gravity $\log{g}$

- 线深比（line-depth ratio，LDR）常用来估计有效温度，部分线对的深度比也对表面重力敏感（[Matsunaga et al. 2021](https://doi.org/10.1093/mnras/stab1770)）。
- **利用电离平衡性确定 $\log{g}$**

### 金属丰度与元素丰度 Metallicity and Abundance $\mathrm{[M/H]}$ & $\mathrm{A(X)}$

丰度是描述恒星和其他天体中元素组成的重要指标。
~~金属丰度通常表示相对于太阳，恒星中所有金属元素（除 H 和 He 之外的元素）的总量。~~ 金属丰度描述氢、氦以外的元素在恒星物质中所占的比例，可用质量分数或相对太阳的对数标度表示。
~~元素丰度则具体指某一元素相对于 H 的丰度。~~ 元素丰度需注明参照元素，常用氢或铁。

记氢、氦和其余元素的质量分数分别为 $X$、 $Y$ 和 $Z$，则

$\displaystyle X+Y+Z=1$

[Asplund et al. (2009)](https://doi.org/10.1146/annurev.astro.46.060407.145222) 的表 4 给出的现今太阳光球质量分数为 $X_\odot=0.7381,\ Y_\odot=0.2485,\ Z_\odot=0.0134$。

~~金属丰度 [M/H] 通常定义为所有金属元素与氢的总数比相对于太阳的对数差：~~

~~原式： $[\mathrm{M/H}]=\log_{10}\frac{\sum_{\mathrm{metal}}N_{\mathrm{metal},\star}}{N_{\mathrm{H},\star}}-\log_{10}\frac{\sum_{\mathrm{metal}}N_{\mathrm{metal},\odot}}{N_{\mathrm{H},\odot}}$。~~

~~[M/H] 的标准定义以质量分数 Z 为基础。~~ $[\mathrm{M/H}]$ 的含义取决于模型。PARSEC（[Bressan et al. 2012](https://doi.org/10.1111/j.1365-2966.2012.21948.x)）用 $\log_{10}\frac{Z_{\star}X_{\odot}}{X_{\star}Z_{\odot}}$ 表示整体金属丰度；ASPCAP（[García Pérez et al. 2016](https://doi.org/10.3847/0004-6256/151/6/144)）用它调节以太阳组成为基准的金属丰度标度。

~~铁是核聚变能够产生的最重的元素。~~ 大质量恒星核心的硅燃烧主要产生铁峰元素。许多晚型恒星的可见光谱中有大量可测的铁线，因此常用铁丰度作为金属丰度的指标：

$\displaystyle [\mathrm{Fe/H}]=\log_{10}\frac{N_{\mathrm{Fe},\star}}{N_{\mathrm{H},\star}}-\log_{10}\frac{N_{\mathrm{Fe},\odot}}{N_{\mathrm{H},\odot}}$

元素丰度 $\mathrm{A(X)}$ 表示恒星中某种元素 $\mathrm{X}$ 相对于 $\mathrm{H}$ 的原子数密度比的对数值。定义为

$\displaystyle A(\mathrm{X})=\log_{10}\left(\frac{N_{\mathrm{X}}}{N_{\mathrm{H}}}\right)_{\star}+12$

不同模型和代码采用的丰度标度可能不同。

<!-- ### 微观湍流速度 microturbulence $\xi_t$ -->

<!-- ### 宏观湍流速度 macroturbulence -->

<!-- ## 元素丰度分析 Abundance Analysis -->

## [相关文件 Related Documents](slides/README.md)

- 会前准备：[讲义（2024.7.18）](slides/ABDEC2024-preparation.pdf) · [金山文档](https://kdocs.cn/l/cqvAuLQPTNFz)
- 小组综合信息：[讲义（2024.7.18）](slides/ABDEC2024-stellar_spec_bulletin.pdf) · [金山文档](https://www.kdocs.cn/l/cjs58rcICzKN)
- 光谱分析讲义：[PDF（2024.7.18）](slides/ABDEC2024-stellar_spec_intro-Shi.pdf)
- pySME 快速上手指南：[PDF（2024.7.18）](slides/ABDEC2024-pySME_quick_guide-Jian.pdf) · [金山文档](https://kdocs.cn/l/cmhZefQSzzg1)
- 恒星参数估计：[PDF（2024.7.18）](slides/ABDEC2024-stellar_para_misc-Jian.pdf) · [金山文档](https://kdocs.cn/l/ceExgv48wkvg)

**延伸阅读 Further Reading**

- [*The Observation and Analysis of Stellar Photospheres*](https://www.cambridge.org/highereducation/books/the-observation-and-analysis-of-stellar-photospheres/67B340445C56F4421BCBA0AFFAAFDEE0#overview)

    > Easy, Practical, No NLTE

    [Mingjie的读书笔记 / Mingjie's Reading Note](https://mk-cookbook.readthedocs.io/en/latest/OASP/OASP_note/OASP_note.html)

- [*Radiative Transfer in Stellar Atmospheres*](https://robrutten.nl/Radiative_Transfer.html)

    > Normal, Theory, NLTE

- [*Theory of Stellar Atmospheres*](https://press.princeton.edu/books/paperback/9780691163291/theory-of-stellar-atmospheres)
    > Dictionary, Wikipedia, Bible

[研讨班资料](slides/README.md) · [首页](README.md)
