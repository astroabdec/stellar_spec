# 光谱基础

第一次画图，先用[五个点读懂坐标和单位](first_steps.md)。
准备好电子表格，就可以[在太阳光谱中找钠双线](#怎样认出太阳光谱中的钠双线)。
如果已有自己的数据，先[认文件格式](files.md)。

## 从一束阳光说起

把光按波长分开，记录各个波长处的光强，就得到一条[**光谱**](spectrum.md)（spectrum，复数为 spectra）。
研究光谱如何产生、又能告诉我们什么，是**光谱学**（spectroscopy）的课题。

17 世纪，牛顿用三棱镜把阳光分解成一条彩色光带。
19 世纪初，夫琅禾费（Joseph von Fraunhofer）测量了太阳光谱中数百条暗线的位置。
其中有两条靠得很近，落在黄色区域，合称 D 线。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Fraunhofer_lines.svg/960px-Fraunhofer_lines.svg.png" alt="夫琅禾费线示意图，波长从左向右增加，D 线位于约 589 nm 的黄色区域" width="760"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:Fraunhofer_lines.svg">Cepheiden 据 MaureenV、Phrood 和 Saperaud 的作品绘制，夫琅禾费线</a> · 公有领域</sub>
</p>

先找字母 D。
整段可见光挤在一张图里，两条钠线几乎贴在一起。
下面的练习会把这一小段放大。

几十年后，基尔霍夫（Gustav Kirchhoff）和本生（Robert Bunsen）在实验室里研究元素的特征谱线。
钠在火焰中发出的两条黄线，恰好对上了太阳光谱里的 D 线。
基尔霍夫解释了钠蒸气为什么也能在这两个波长吸收光，从而认出了太阳大气中的钠。

**为什么在火焰里看到亮线，在太阳光谱里却看到暗线？**
钠原子吸收光子后可以跃迁到较高能级。
从这个能级直接跃迁回原来的能级时，原子会发出光子。
两次跃迁对应同一个能量差，因此静止波长相同。
发出的光子却未必要朝原来的方向走。

对着暗背景看火焰，钠发出的黄光格外显眼。
让明亮的连续光穿过较冷的钠蒸气，情况就不同了：沿着视线，钠吸收的光比补回来的多，于是同样的位置出现了暗线。

> **参考：** OpenStax，*Astronomy 2e*，[§5.3 光谱学](https://openstax.org/books/astronomy-2e/pages/5-3-spectroscopy-in-astronomy)和 [§5.5 谱线的形成](https://openstax.org/books/astronomy-2e/pages/5-5-formation-of-spectral-lines)。
> 可以对照图中的光源、气体和观测者，判断哪条光路产生吸收线。

## 怎样认出太阳光谱中的钠双线？

下载高分辨率光谱仪 HARPS 观测的[太阳光谱](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.txt.gz)。
文件名中的 `R42K` 表示光谱库已把[分辨本领](resolution.md)调到 42 000，`Norm` 表示已用估计的背景做过归一化。

1. **打开文件。**
   解压 `.gz` 文件，用电子表格打开里面的 `.txt` 文件，分隔符选“制表符”（Tab）。
2. **选两列。**
   横轴用 `waveobs`（波长，单位 nm），纵轴用 `flux`（归一化流量）。
   这次画图用不到误差估计列 `err`。
3. **筛选波段。**
   若波长从 A2 开始，在 D2 输入 `=ROUND(A2,3)`，向下填满。
   按 D 列筛选 588.700–589.900 nm，包含两端，共 1 201 个点。
   保留原始流量精度。
   左端点的原值略小于 588.700，直接按 A 列筛选会漏掉它。
4. **画图。**
   按波长顺序画带直线的 XY 散点图。
   如果图上没有点，把筛选出的波长和流量复制到新表再画。
   两个很深的凹口分别在 589.0 nm 和 589.6 nm 附近。

<details>
<summary>核对两个凹口的位置和深浅</summary>

<p align="center">
  <img src="../assets/figures/na_doublet.png" alt="太阳 Na I D 双线归一化光谱：588.996 nm 和 589.594 nm 处各有一个吸收谷，最低流量分别为 0.108 和 0.131" width="760"><br>
  <sub>数据来源：<a href="../references.md#太阳练习的数据来源">Gaia FGK 基准星光谱库</a>；本仓库自绘</sub>
</p>

图上的橙色圆点和虚线标出两个凹口的最低采样点：左边 Na I D₂ 在 588.996 nm，
归一化流量 0.108；右边 Na I D₁ 在 589.594 nm，流量 0.131。
两者之间较浅的吸收特征也保留在图中。
测量线心位置和深度时使用原始采样点。

如果表格筛选很慢，保留文件原来的行序，第 1 行为列名，直接复制 `A108702:B109902` 到空表即可。
这个范围只对应上面链接的文件，共 1 201 个点。

</details>

> **数据来源：** [Gaia FGK 基准星光谱库及两篇配套论文](../references.md#太阳练习的数据来源)。

## 线有多深，从哪里量？

这段光谱的最高点只有约 0.988。
如果从最高点往下量线深，换个画图范围，答案就可能变了。

假如去掉谱线的影响，每个波长处会有多少光？
这个随波长变化的背景叫作**连续谱**（continuum）。
量线深，就看线心比当地的连续谱暗了几成。

把每个波长处的流量除以该处估计的连续谱流量，叫作**连续谱归一化**（continuum normalization）。
这样一来，估计的连续谱就对应 1。
纵轴读数为 0.8，表示这里的流量比估计的连续谱低了 20%。

这份文件已经归一化，无需再按最高点缩放。
估计背景的方法见[连续谱与归一化](continuum.md)。

用[两条线的间距](identification.md)核对钠双线的位置。
如果一条线深而窄，另一条浅而宽，怎样比较它们吸收了多少光？

下一步：[怎样测量吸收线的等值宽度？](../tutorials/README.md#怎样测量吸收线的等值宽度)

<details>
<summary>下载页上有好几个版本，怎么选？</summary>

在 [Gaia FGK Benchmark Stars 光谱库](https://www.blancocuaresma.com/s/benchmarkstars)里找到 `Sun`。
上面的文件名是 `Sun_HARPS_1_R42KNorm.txt.gz`。

- **Observed Spectra** 是观测光谱，**Synthetic Spectra** 是用模型算出的合成光谱。
  第一次看太阳，选前者。
- **Resolution 42,000 & Normalized** 对应 `R42KNorm`：分辨本领已统一到 42 000，连续谱也已归一化。
- **Download table** 下载的是恒星参数表。
  具体观测旁的 **TXT** 和 **FITS** 才是光谱文件。

这份文件的第一行数据中，`flux` 和 `err` 均为 0。
先查有效波长范围和质量标记，不能把零值直接当作完全吸收的线心。
这份谱的正误差值约为对应流量除以 254，做加权拟合前请先看[误差列的含义](../analysis/quality.md#怎样使用误差列)。

</details>

<details>
<summary>换一个数据库，下载的文件还能直接画吗？</summary>

画一维光谱，通常要找到**波长**（wavelength）和对应的**流量密度**（flux density）。
不同数据库存放这两组数的方式各有不同。

| 文件格式                                                               | 打开后先看哪里？                                                                                                     |
| ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| 文本文件（`.txt`、`.csv`）                                             | 看列名和单位。前两列常是波长和流量，另外几列可能记录不确定度或质量标记。                                             |
| [FITS](https://fits.gsfc.nasa.gov/fits_primer.html)（`.fits`、`.fit`） | 先读文件头（header）和数据说明。波长、流量可能分列存放在表里，也可能只存流量数组，波长要根据文件头中的定标信息计算。 |

以同一份[太阳光谱的 FITS 版](https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/Sun_HARPS_1_R42KNorm.fits.gz)为例，主数组存的是流量。
文件头给出的起始波长为 480 nm，采样间隔为 0.001 nm。
别把数组下标直接当成波长。

</details>

> [!NOTE]
> 第一次下载，优先找已归算的一维光谱（reduced 1D spectrum）。
> 原始二维曝光（raw exposure）还需要[提取光谱并做波长定标](../analysis/README.md)。

想知道同一层气体为什么有时显亮、有时显暗，见[吸收、发射与辐射转移](../physics/transfer.md)。
要查找其他波段的数据，可以用下面的仪器表。

## 选哪个波段？

想看钠 D 双线，先确认仪器的波长范围覆盖 589 nm。
想测其他恒星的[日冕](../physics/atmosphere.md)温度，可以去 X 射线波段找高电离态的谱线。
下表中斜线左边是望远镜，右边是所用仪器。
缩写见[仪器、巡天和档案](../glossary.md#在数据页面遇到缩写)。

元素符号后的罗马数字比失去的电子数多 1：I 表示中性，II 表示失去一个电子，IV 表示失去三个电子。
共振线连接基态和较高能级。
CO 是一氧化碳分子。
J、H、K 是常用的近红外波段名称。
[色球观测](../physics/atmosphere.md)中提到的 Ca II H、K 则是紫光附近的两条钙离子谱线。
水脉泽则是水分子通过受激发射放大的微波信号。

| 波段                    | 常见用途                                                           | 望远镜、仪器或巡天            | 数据入口                                                                                                         |
| ----------------------- | ------------------------------------------------------------------ | ----------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| X 射线 X-rays | 用高电离态铁的发射线估计恒星日冕温度 | Chandra/HETG | [Chandra](https://cda.harvard.edu/chaser/) |
| X 射线 X-rays | 比较不同电离级的氧发射线，估计日冕温度 | XMM-Newton/RGS | [XMM-Newton](https://nxsa.esac.esa.int/nxsa-web/) |
| 紫外 UV | 从 C IV 共振线的蓝移吸收估计热星的星风速度 | HST/COS | [MAST](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html) |
| 紫外 UV | 比较 Si IV 双线的吸收轮廓 | HST/STIS | [MAST](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html) |
| 可见光 Visible | 用谱线位移测视向速度 | HARPS | [ESO](https://archive.eso.org/scienceportal/home) |
| 可见光 Visible | 用铁线测丰度 | VLT/UVES | [ESO](https://archive.eso.org/scienceportal/home) |
| 可见光 Visible | 查看织女星的 Hα 吸收线 | CFHT/ESPaDOnS | [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/) |
| 可见光 Visible | 用巴耳末线翼约束温度或表面重力 | LAMOST | [LAMOST DR10](https://www.lamost.org/dr10/) |
| 近红外 NIR | 用 H 波段金属线研究受尘埃遮挡的恒星 | APOGEE | [SDSS DR17](https://www.sdss4.org/dr17/irspec/spectro_data/) |
| 近红外 NIR | 测量冷星 K 波段的 CO 分子带 | VLT/CRIRES+ | [ESO](https://archive.eso.org/scienceportal/home) |
| 中红外 MIR              | 从约 10 μm 处的硅酸盐特征研究星周尘埃                              | JWST/MIRI（MRS 模式）         | [MAST](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html)                                            |
| 中红外 MIR | 查看 10 μm 附近的宽谱带 | Spitzer/IRS | [IRSA](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/overview.html) |
| 毫米及亚毫米波 mm/submm | 从 CO 转动谱线的轮廓估计星周包层的膨胀速度 | 阿塔卡马大型毫米波/亚毫米波阵列（ALMA） | [ALMA Science Archive](https://almascience.eso.org/aq/) |
| 厘米波 cm | 用水脉泽（water maser）谱线追踪星周气体的运动 | 欧洲甚长基线干涉测量网（EVN） | [EVN Data Archive](https://archive.jive.eu/scripts/portal.php)，提供干涉测量数据，需进一步处理 |

已有目标名或坐标？
跟着[织女星和红外光谱练习](../resources/archives.md)查找历史观测，选出能画谱线的文件。

<details>
<summary>搜到目标后，优先下载哪种产品？</summary>

- **HST/COS**：在 MAST 中找一维提取光谱，常见文件名以 `_x1d.fits` 结尾。
- **HST/STIS**：在 MAST 中选 `STIS`，查找 `_x1d.fits` 一维光谱。
- **APOGEE DR17**：`apStar` 包含叠加光谱（co-added spectrum）；想直接比较归一化观测光谱和最佳拟合模型，选 `aspcapStar`。
  `allStar` 是参数星表。
- **JWST/MIRI**：MRS 模式的光谱立方体（spectral cube）有两个空间维和一个光谱维。
  先选定天区，再提取那里的光谱。
- **ALMA**：若要提取某个位置的谱线轮廓，优先找覆盖目标跃迁的光谱立方体。

</details>

## 看一条吸收线

回到太阳的两条钠线。
先看线心在哪儿、凹口有多宽。
要和另一份观测比较，再逐项核对下面的问题。

<div align="center">

| 观察对象                             | 先问什么？                                                       |
| ------------------------------------ | ---------------------------------------------------------------- |
| 谱线位置                             | 和实验室波长相比移动了多少？两者是否都用空气波长或都用真空波长？ |
| 连续谱（continuum）                  | 如果没有这条吸收线，附近的流量大约是多少？                       |
| 谱线轮廓（line profile）             | 线有多深、多宽？两侧是否对称？旁边有没有别的线混进来？           |
| 分辨本领（resolving power）          | 仪器能分开多近的两条线？                                         |
| 信噪比（signal-to-noise ratio，S/N） | 报的是每个像素还是每个分辨单元的信噪比？在哪段波长测的？         |

</div>

想看仪器怎样改变线深，可以把[同一次太阳观测的两个分辨率版本](resolution.md)叠在一起。
若手头只有一排流量，见[怎样从文件头读出波长](files.md)。

总目：[全部词条与学习路线](../OUTLINE.md) · [首页](../README.md)
