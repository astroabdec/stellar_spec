# 延伸阅读

## 第一篇文献怎么读？

从你刚画的图里选一个问题。
先看文献的图注，找出横纵轴、样本和分辨率，再去方法部分查数据怎样处理。
把文献给出的值、自己复算的值和教学模拟分三列记，避免把练习设定当成观测结果。

| 想弄懂什么？ | 先读 | 回到光谱上做什么？ |
| --- | --- | --- |
| 同一元素为什么既有吸收线又有发射线？ | OpenStax，*Astronomy 2e*，[§5.3](https://openstax.org/books/astronomy-2e/pages/5-3-spectroscopy-in-astronomy) 和 [§5.5](https://openstax.org/books/astronomy-2e/pages/5-5-formation-of-spectral-lines) | 在 [NIST 表](https://physics.nist.gov/PhysRefData/Handbook/Tables/sodiumtable3.htm)里找 5889.950 和 5895.924 Å，核对[钠双线间距](basics/identification.md) |
| 不同温度的恒星，为什么谱线不同？ | [§17.3 恒星光谱](https://openstax.org/books/astronomy-2e/pages/17-3-the-spectra-of-stars-and-brown-dwarfs)，再读[激发与电离](physics/populations.md) | 用[模拟铁线](tutorials/synthetic.md)检验升温和增加铁丰度能否区分 |
| 仪器和处理流程会怎样改变结果？ | [基准星光谱库的两篇论文](#太阳练习的数据来源)，先找分辨率匹配和归一化步骤 | 对照[三份太阳光谱](tutorials/observed_synthetic.md)的文件名、最低点和等值宽度 |
| 多普勒位移怎样变成速度？ | 先读 [§5.6 多普勒效应](https://openstax.org/books/astronomy-2e/pages/5-6-the-doppler-effect)，再读 [Zucker (2003)](https://doi.org/10.1046/j.1365-8711.2003.06633.x) 的第 2 节 | [手算互相关](analysis/ccf.md)，写明模板向哪边移时速度为正 |
| 怎样判断一项丰度测量是否可信？ | 用 [Asplund et al. (2021)](https://doi.org/10.1051/0004-6361/202140445) 的表 2 查太阳丰度，再读 [Jofré et al. (2019)](https://doi.org/10.1146/annurev-astro-091918-104509) 关于系统误差的讨论 | [统一太阳零点](parameters/elemental_abundances.md)，再[检查积分窗口](tutorials/project.md) |

**引用时记录什么？**
数据写明光谱库版本、文件名和筛选范围；理论公式写明适用假设和出处；软件写明版本、实际调用的合成程序和输入文件。
原始文献中若采用日面中心光谱，先确认自己的全日面积分光谱能否直接与它比较。

## 谱线物理与辐射转移

- 谱线轮廓、展宽与生长曲线：David F. Gray. [*The Observation and Analysis of Stellar Photospheres*](https://doi.org/10.1017/9781009082136).
- 源函数、辐射场与能级布居：Robert J. Rutten. [*Radiative Transfer in Stellar Atmospheres*](https://robrutten.nl/Radiative_Transfer.html).
- [出射强度与光深](physics/transfer.md)的关系：Paletou (2018). [*On Milne–Barbier–Unsöld relationships*](https://doi.org/10.1515/astro-2018-0018). Open Astronomy, 27, 76–79.
- 极贫金属星中锶丰度的[非局部热动平衡分析](physics/lte.md#修正量往哪边加)：Hansen et al. (2013). [*LTE or non-LTE, that is the question. The NLTE chemical evolution of strontium in extremely metal-poor stars*](https://doi.org/10.1051/0004-6361/201220584). A&A, 551, A57.
- 钠、镁和铝的[非局部热动平衡丰度修正](physics/lte.md)：Lind et al. (2022). [*Non-LTE abundance corrections for late-type stars from 2000 Å to 3 µm. I. Na, Mg, and Al*](https://doi.org/10.1051/0004-6361/202142195). A&A, 665, A33.
- H 波段中性硅谱线的[非局部热动平衡分析](physics/lte.md#修正量往哪边加)：Zhang et al. (2016). [*NLTE Analysis of High-resolution H-band Spectra. I. Neutral Silicon*](https://doi.org/10.3847/1538-4357/833/2/137). ApJ, 833, 137.

## 太阳练习的数据来源

辨认钠双线和测量铁线等值宽度时，用的都是 [Gaia FGK Benchmark Stars 光谱库](https://www.blancocuaresma.com/s/benchmarkstars)于 2025 年发布的太阳光谱。

[四份 HARPS 光谱](tutorials/project.md)的编号对应库中的文件名。
表内的积分结果由本百科按指定窗口复算。

- 光谱库的建立、分辨率匹配与重采样：Blanco-Cuaresma et al. (2014a). [*The Gaia FGK benchmark stars: High resolution spectral library*](https://doi.org/10.1051/0004-6361/201323153). A&A, 566, A98.
- 第三版光谱库和元素丰度：Casamiquela et al. (2026). [*Gaia FGK benchmark stars: Spectral library and abundances of α and Fe-peak elements of the third version*](https://doi.org/10.1051/0004-6361/202555211). A&A, 705, A167.
- [测量等值宽度](tutorials/README.md#怎样测量吸收线的等值宽度)时选用的 Fe I 615.1618 nm 跃迁：Scott et al. (2015). [*The elemental composition of the Sun. II. The iron group elements Sc to Ni*](https://doi.org/10.1051/0004-6361/201424110). A&A, 573, A26.

### 太阳光谱图集与波长校准

- 太阳光谱的波长零点和对流蓝移：Reiners et al. (2016). [*The IAG solar flux atlas: Accurate wavelengths and absolute convective blueshift in standard solar spectra*](https://doi.org/10.1051/0004-6361/201527530). A&A, 587, A65.
- 地球大气吸收的校正方法：Baker et al. (2020). [*The IAG Solar Flux Atlas: Telluric Correction with a Semiempirical Model*](https://doi.org/10.3847/1538-4365/ab6a1c). ApJS, 247, 24.

## 观测档案与数据产品

- 织女星的可见光光谱：[CADC 的 CFHT 科学档案](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/)与[文件后缀说明](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/extensions.html)。
  [织女星练习](resources/archives.md)使用计划 `09BC15` 的 `1116778i.fits`，由 Upena 1.0 调用 Libre-ESpRIT 归算。
  参见 [CADC 致谢要求](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/credits.html)与 [CFHT 发表说明](https://www.cfht.hawaii.edu/en/science/Publications/index.php#ACK)。
  This research used the facilities of the Canadian Astronomy Data Centre operated by the National Research Council of Canada with the support of the Canadian Space Agency.
- HD 268835 的红外光谱：[Spitzer/IRS Enhanced Spectrophotometric Products](https://doi.org/10.26131/IRSA399) 与 [IRS Instrument Handbook](https://irsa.ipac.caltech.edu/data/SPITZER/docs/irs/irsinstrumenthandbook/84/)。
  [红外读表练习](resources/archives.md#在-irsa-找一份红外光谱)使用 IRSA 发布的 `SPITZER_S5_7459328_01_merge.tbl`，产品的提取和流量标定条件见[数据说明](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/overview.html)。

## 空气折射率与波长换算

- VALD 的空气波长与真空波长换算：[VALD：Air-to-vacuum conversion](https://www.astro.uu.se/valdwiki/Air-to-vacuum%20conversion)。
  列出 Morton（2000）采用的 Birch 与 Downs 色散关系，以及 VALD 反向换算所用的近似式。
- 可见光和近红外波段的空气折射率：Ciddor, P. E. (1996). [*Refractive index of air: new equations for the visible and near infrared*](https://doi.org/10.1364/AO.35.001566). Applied Optics, 35, 1566–1573.
  [NIST 的折射率说明](https://emtoolbox.nist.gov/Wavelength/Documentation.asp)比较 Ciddor 和修订的 Edlén 公式，讨论温度、气压、湿度和二氧化碳浓度的影响。

## 恒星温度与表面重力

- 利用角直径、总流量和质量估计确定[基准星参数](parameters/gravity.md)：Heiter et al. (2015). [*Gaia FGK benchmark stars: Effective temperatures and surface gravities*](https://doi.org/10.1051/0004-6361/201526319). A&A, 582, A49.
- 大犬座 δ 星的出射流量与有效温度：Davis et al. (2007). [*The Emergent Flux and Effective Temperature of δ Canis Majoris*](https://doi.org/10.1071/AS07017). PASA, 24, 151–158.
- 用 2MASS 星表实施红外流量法：González Hernández & Bonifacio (2009). [*A new implementation of the infrared flux method using the 2MASS catalogue*](https://doi.org/10.1051/0004-6361/200810904). A&A, 497, 497–509.
- 用红外流量法标定矮星和亚巨星的有效温度：Casagrande et al. (2010). [*An absolutely calibrated T<sub>eff</sub> scale from the infrared flux method. Dwarfs and subgiants*](https://doi.org/10.1051/0004-6361/200913204). A&A, 512, A54.
- 利用巴耳末线翼测量[有效温度](parameters/temperature.md)：Amarsi et al. (2018). [*Effective temperature determinations of late-type stars based on 3D non-LTE Balmer line formation*](https://doi.org/10.1051/0004-6361/201732546). A&A, 615, A139.
- 用线深比估计有效温度和表面重力：Matsunaga et al. (2021). [*Line-depth ratios as indicators of effective temperature and surface gravity*](https://doi.org/10.1093/mnras/stab1770). MNRAS, 506, 1031–1044.

## 化学组成与丰度标度

- 太阳元素丰度（表 1）与质量分数（表 4）：Asplund et al. (2009). [*The Chemical Composition of the Sun*](https://doi.org/10.1146/annurev.astro.46.060407.145222). ARA&A, 47, 481–522.
- 更新后的太阳丰度（表 2）与[参考标度换算](parameters/elemental_abundances.md)：Asplund et al. (2021). [*The chemical make-up of the Sun: A 2020 vision*](https://doi.org/10.1051/0004-6361/202140445). A&A, 653, A141.
- [整体金属度](parameters/metallicity.md)的换算关系（表 4 脚注 a）：Bressan et al. (2012). [*PARSEC: stellar tracks and isochrones with the PAdova and TRieste Stellar Evolution Code*](https://doi.org/10.1111/j.1365-2966.2012.21948.x). MNRAS, 427, 127–145.
- [跃迁数据](resources/line_lists.md)的可靠性和谱线混合程度：Heiter et al. (2021). [*Atomic data for the Gaia-ESO Survey*](https://doi.org/10.1051/0004-6361/201936291). A&A, 645, A106.
- [微观湍流速度](parameters/turbulence.md)的测量偏差：Mucciarelli (2011). [*Microturbulent velocity from stellar spectra: a comparison between different approaches*](https://doi.org/10.1051/0004-6361/201015814). A&A, 528, A44.
- 丰度测量的[随机误差与系统偏差](analysis/uncertainties.md)：Jofré et al. (2019). [*Accuracy and Precision of Industrial Stellar Abundances*](https://doi.org/10.1146/annurev-astro-091918-104509). ARA&A, 57, 571–616.

## 连续谱、视向速度与展宽

先区分[单个谱级与已拼接的光谱](analysis/normalization.md#如何选择归一化方法)。
比较 AFS 和 RASSINE 时，先查论文中输入光谱的处理阶段。
比较速度时，先确认两篇论文采用相同的参考系和速度零点。

- RASSINE 的平滑、局部极大值和连续谱点筛选（[作者公开稿](https://arxiv.org/abs/2006.13098)第 2 节）：Cretignier et al. (2020). [*RASSINE: Interactive tool for normalising stellar spectra. I. Description and performance of the code*](https://doi.org/10.1051/0004-6361/202037722). A&A, 640, A42.
- [氢线翼的碰撞致宽](physics/broadening.md)：Barklem et al. (2000). [*Self-broadening in Balmer line wing formation in stellar atmospheres*](https://articles.adsabs.harvard.edu/pdf/2000A%26A...363.1091B). A&A, 363, 1091–1105.

- [AFS 连续谱拟合算法](analysis/afs.md)的两次局部拟合与选点过程（算法 1、图 2）：Xu et al. (2019). [*Modeling the Echelle Spectra Continuum with Alpha Shapes and Local Regression Fitting*](https://doi.org/10.3847/1538-3881/ab1b47). AJ, 157, 243.
- [质心速度修正](analysis/frames.md)中的交叉项：Wright & Eastman (2014). [*Barycentric Corrections at 1 cm s⁻¹ for Precise Doppler Velocities*](https://doi.org/10.1086/678541). PASP, 126, 838–852.
- [互相关与极大似然估计](analysis/ccf.md)的联系及多谱级合并：Zucker (2003). [*Cross-correlation and maximum-likelihood analysis: a new approach to combining cross-correlation functions*](https://doi.org/10.1046/j.1365-8711.2003.06633.x). MNRAS, 342, 1291–1298.
- 从观测谱和模板中提取[展宽函数](analysis/broadening_function.md)：Rucinski (1999). [*Determination of Broadening Functions using the Singular Value Decomposition (SVD) Technique*](https://doi.org/10.1017/S0252921100048405). IAU Colloquium 170, 82–90.
- 谱线形状与光子噪声对[测速精度](analysis/velocity_precision.md)的影响：Beatty & Gaudi (2015). [*Astrophysical Sources of Statistical Uncertainty in Precision Radial Velocities and Their Approximations*](https://doi.org/10.1086/684264). PASP, 127, 1240–1262.
- 用 SERVAL 测量高精度视向速度和光谱变化：Zechmeister et al. (2018). [*Spectrum radial velocity analyser (SERVAL). High-precision radial velocities and two alternative spectral indicators*](https://doi.org/10.1051/0004-6361/201731483). A&A, 609, A12.

## 模型大气、光谱合成与拟合

- [太阳单线反演](tutorials/iron_abundance.md)使用的 [Castelli 太阳模型](https://wwwuser.oats.inaf.it/fiorella.castelli/sun.html)与 [ATLAS9 大气网格](https://wwwuser.oats.inaf.it/fiorella.castelli/grids.html)。
  组成取自 Grevesse & Sauval (1998). [*Standard Solar Composition*](https://doi.org/10.1023/A:1005161325181). Space Science Reviews, 85, 161–174.
- Gray 的 [SPECTRUM 软件记录](https://ascl.net/9910.002)与 [iSpec v2023.08.04 发布包](https://github.com/marblestation/iSpec/releases/tag/v2023.08.04)。
  [本次程序与输入](scripts/solar_iron/README.md)采用其中的 SPECTRUM 2.77 和 GESv6 原子线表。

- [模型光谱与参考图集](resources/spectral_atlases.md)：Mészáros et al. (2024). [*The updated BOSZ synthetic stellar spectral library*](https://doi.org/10.1051/0004-6361/202449306). A&A, 688, A197.
- 用 FASMA 2.0 测量恒星参数和化学丰度：Tsantaki et al. (2020). [*FASMA 2.0: A Python package for stellar parameters and chemical abundances*](https://doi.org/10.21105/joss.02048). JOSS, 5, 2048.

- iSpec 的分析方法（[作者公开稿](https://arxiv.org/abs/1407.2608)）：Blanco-Cuaresma et al. (2014b). [*Determining stellar atmospheric parameters and chemical abundances of FGK stars with iSpec*](https://doi.org/10.1051/0004-6361/201423945). A&A, 569, A111.
  安装步骤见 [iSpec 安装与入门](resources/ispec.md)。
- 合成程序、拟合方法和谱线选择对结果的影响（[作者公开稿](https://arxiv.org/abs/1902.09558)）：Blanco-Cuaresma (2019). [*Modern stellar spectroscopy caveats*](https://doi.org/10.1093/mnras/stz549). MNRAS, 486, 2075–2101.
  可配合[更换合成程序的实验方案](tutorials/synthesis_codes.md)阅读。
- [模型大气](resources/atmospheres.md)的几何与物理假设：Gustafsson et al. (2008). [*A grid of MARCS model atmospheres for late-type stars. I. Methods and general properties*](https://doi.org/10.1051/0004-6361:200809724). A&A, 486, 951–970.
- 用 Turbospectrum 计算非局部热动平衡辐射转移：Gerber et al. (2023). [*Non-LTE radiative transfer with Turbospectrum*](https://doi.org/10.1051/0004-6361/202243673). A&A, 669, A43.
- SME 光谱分析方法的演进：Piskunov & Valenti (2017). [*Spectroscopy Made Easy: Evolution*](https://doi.org/10.1051/0004-6361/201629124). A&A, 597, A16.
- 用 PySME 分析恒星光谱：Wehrhahn et al. (2023). [*PySME: Spectroscopy Made Easier*](https://doi.org/10.1051/0004-6361/202244482). A&A, 671, A171.
- 在合成光谱网格中[拟合恒星参数和元素丰度](analysis/fitting.md)：García Pérez et al. (2016). [*ASPCAP: The APOGEE Stellar Parameter and Chemical Abundances Pipeline*](https://doi.org/10.3847/0004-6256/151/6/144). AJ, 151, 144.
- 用 The Payne 拟合恒星光谱：Ting et al. (2019). [*The Payne: Self-consistent ab initio Fitting of Stellar Spectra*](https://doi.org/10.3847/1538-4357/ab2331). ApJ, 879, 69.
- 观测误差相关时的最小二乘估计与[参数协方差](analysis/responses.md)：Aitken (1936). [*IV.—On Least Squares and Linear Combination of Observations*](https://doi.org/10.1017/S0370164600014346). Proceedings of the Royal Society of Edinburgh, 55, 42–48.

[按测量目标选路线](OUTLINE.md#从观测量到恒星参数) · [动手练习](tutorials/README.md) · [首页](README.md)
