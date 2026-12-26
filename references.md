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

- David F. Gray. [*The Observation and Analysis of Stellar Photospheres*](https://doi.org/10.1017/9781009082136). 谱线轮廓、展宽与生长曲线。
- Robert J. Rutten. [*Radiative Transfer in Stellar Atmospheres*](https://robrutten.nl/Radiative_Transfer.html). 源函数、辐射场与能级布居。
- Paletou (2018). [*On Milne–Barbier–Unsöld relationships*](https://doi.org/10.1515/astro-2018-0018). Open Astronomy, 27, 76–79. [出射强度与光深](physics/transfer.md)的关系。
- Hansen et al. (2013). [*LTE or non-LTE, that is the question. The NLTE chemical evolution of strontium in extremely metal-poor stars*](https://doi.org/10.1051/0004-6361/201220584). A&A, 551, A57.
- Lind et al. (2022). [*Non-LTE abundance corrections for late-type stars from 2000 Å to 3 µm. I. Na, Mg, and Al*](https://doi.org/10.1051/0004-6361/202142195). A&A, 665, A33. 钠、镁和铝的[非局部热动平衡丰度修正](physics/lte.md)。
- Zhang et al. (2016). [*NLTE Analysis of High-resolution H-band Spectra. I. Neutral Silicon*](https://doi.org/10.3847/1538-4357/833/2/137). ApJ, 833, 137.

## 太阳练习的数据来源

练习一和练习二使用 [Gaia FGK Benchmark Stars 光谱库](https://www.blancocuaresma.com/s/benchmarkstars)于 2025 年发布的太阳光谱。

[四份 HARPS 光谱](tutorials/project.md)的编号对应库中的文件名。
表内的积分结果由本百科按指定窗口复算。

- Blanco-Cuaresma et al. (2014a). [*The Gaia FGK benchmark stars: High resolution spectral library*](https://doi.org/10.1051/0004-6361/201323153). A&A, 566, A98. 光谱库的建立、分辨率匹配与重采样。
- Casamiquela et al. (2026). [*Gaia FGK benchmark stars: Spectral library and abundances of α and Fe-peak elements of the third version*](https://doi.org/10.1051/0004-6361/202555211). A&A, 705, A167. 第三版光谱库和元素丰度。
- Scott et al. (2015). [*The elemental composition of the Sun. II. The iron group elements Sc to Ni*](https://doi.org/10.1051/0004-6361/201424110). A&A, 573, A26. [练习二](tutorials/README.md#练习二量一条吸收线)所用的 Fe I 615.1618 nm 跃迁。

### 太阳光谱图集与波长校准

- Reiners et al. (2016). [*The IAG solar flux atlas: Accurate wavelengths and absolute convective blueshift in standard solar spectra*](https://doi.org/10.1051/0004-6361/201527530). A&A, 587, A65. 太阳光谱的波长零点和对流蓝移。
- Baker et al. (2020). [*The IAG Solar Flux Atlas: Telluric Correction with a Semiempirical Model*](https://doi.org/10.3847/1538-4365/ab6a1c). ApJS, 247, 24. 地球大气吸收的校正方法。

## 恒星温度与表面重力

- Heiter et al. (2015). [*Gaia FGK benchmark stars: Effective temperatures and surface gravities*](https://doi.org/10.1051/0004-6361/201526319). A&A, 582, A49. 利用角直径、总流量和质量估计确定[基准星参数](parameters/gravity.md)。
- Davis et al. (2007). [*The Emergent Flux and Effective Temperature of δ Canis Majoris*](https://doi.org/10.1071/AS07017). PASA, 24, 151–158.
- González Hernández & Bonifacio (2009). [*A new implementation of the infrared flux method using the 2MASS catalogue*](https://doi.org/10.1051/0004-6361/200810904). A&A, 497, 497–509.
- Casagrande et al. (2010). [*An absolutely calibrated T<sub>eff</sub> scale from the infrared flux method. Dwarfs and subgiants*](https://doi.org/10.1051/0004-6361/200913204). A&A, 512, A54.
- Amarsi et al. (2018). [*Effective temperature determinations of late-type stars based on 3D non-LTE Balmer line formation*](https://doi.org/10.1051/0004-6361/201732546). A&A, 615, A139. 利用巴耳末线翼测量[有效温度](parameters/temperature.md)。
- Matsunaga et al. (2021). [*Line-depth ratios as indicators of effective temperature and surface gravity*](https://doi.org/10.1093/mnras/stab1770). MNRAS, 506, 1031–1044.

## 化学组成与丰度标度

- Asplund et al. (2009). [*The Chemical Composition of the Sun*](https://doi.org/10.1146/annurev.astro.46.060407.145222). ARA&A, 47, 481–522. 表 1 列出太阳元素丰度，
  表 4 列出质量分数。
- Asplund et al. (2021). [*The chemical make-up of the Sun: A 2020 vision*](https://doi.org/10.1051/0004-6361/202140445). A&A, 653, A141. 表 2 给出更新后的太阳丰度，见[参考标度换算](parameters/elemental_abundances.md)。
- Bressan et al. (2012). [*PARSEC: stellar tracks and isochrones with the PAdova and TRieste Stellar Evolution Code*](https://doi.org/10.1111/j.1365-2966.2012.21948.x). MNRAS, 427, 127–145. 表 4 脚注 a 给出[整体金属度](parameters/metallicity.md)的换算关系。
- Heiter et al. (2021). [*Atomic data for the Gaia-ESO Survey*](https://doi.org/10.1051/0004-6361/201936291). A&A, 645, A106. [跃迁数据](resources/line_lists.md)的可靠性和谱线混合程度。
- Mucciarelli (2011). [*Microturbulent velocity from stellar spectra: a comparison between different approaches*](https://doi.org/10.1051/0004-6361/201015814). A&A, 528, A44. [微观湍流速度](parameters/turbulence.md)的测量偏差。
- Jofré et al. (2019). [*Accuracy and Precision of Industrial Stellar Abundances*](https://doi.org/10.1146/annurev-astro-091918-104509). ARA&A, 57, 571–616. 丰度测量的[随机误差与系统偏差](analysis/uncertainties.md)。

## 连续谱、视向速度与展宽

先区分[单个谱级与已拼接的光谱](analysis/normalization.md#如何选择归一化方法)。
比较 AFS 和 RASSINE 时，先查论文中输入光谱的处理阶段。
比较速度时，先确认两篇论文采用相同的参考系和速度零点。

- Cretignier et al. (2020). [*RASSINE: Interactive tool for normalising stellar spectra. I. Description and performance of the code*](https://doi.org/10.1051/0004-6361/202037722). A&A, 640, A42. [作者公开稿](https://arxiv.org/abs/2006.13098)的第 2 节介绍平滑、局部极大值和连续谱点的筛选。
- Barklem et al. (2000). [*Self-broadening in Balmer line wing formation in stellar atmospheres*](https://articles.adsabs.harvard.edu/pdf/2000A%26A...363.1091B). A&A, 363, 1091–1105. [氢线翼的碰撞致宽](physics/broadening.md)。

- Xu et al. (2019). [*Modeling the Echelle Spectra Continuum with Alpha Shapes and Local Regression Fitting*](https://doi.org/10.3847/1538-3881/ab1b47). AJ, 157, 243.
  [AFS 连续谱拟合算法](analysis/afs.md)（原文算法 1）分两次做局部拟合，图 2 展示了选点过程。
- Wright & Eastman (2014). [*Barycentric Corrections at 1 cm s⁻¹ for Precise Doppler Velocities*](https://doi.org/10.1086/678541). PASP, 126, 838–852. [质心速度修正](analysis/frames.md)中的交叉项。
- Zucker (2003). [*Cross-correlation and maximum-likelihood analysis: a new approach to combining cross-correlation functions*](https://doi.org/10.1046/j.1365-8711.2003.06633.x). MNRAS, 342, 1291–1298. [互相关与极大似然估计](analysis/ccf.md)的联系及多谱级合并。
- Rucinski (1999). [*Determination of Broadening Functions using the Singular Value Decomposition (SVD) Technique*](https://doi.org/10.1017/S0252921100048405). IAU Colloquium 170, 82–90. 从观测谱和模板中提取[展宽函数](analysis/broadening_function.md)。
- Beatty & Gaudi (2015). [*Astrophysical Sources of Statistical Uncertainty in Precision Radial Velocities and Their Approximations*](https://doi.org/10.1086/684264). PASP, 127, 1240–1262. 谱线形状与光子噪声对[测速精度](analysis/velocity_precision.md)的影响。
- Zechmeister et al. (2018). [*Spectrum radial velocity analyser (SERVAL). High-precision radial velocities and two alternative spectral indicators*](https://doi.org/10.1051/0004-6361/201731483). A&A, 609, A12.

## 模型大气、光谱合成与拟合

- Mészáros et al. (2024). [*The updated BOSZ synthetic stellar spectral library*](https://doi.org/10.1051/0004-6361/202449306). A&A, 688, A197. [模型光谱与参考图集](resources/spectral_atlases.md)。
- Tsantaki et al. (2020). [*FASMA 2.0: A Python package for stellar parameters and chemical abundances*](https://doi.org/10.21105/joss.02048). JOSS, 5, 2048.

- Blanco-Cuaresma et al. (2014b). [*Determining stellar atmospheric parameters and chemical abundances of FGK stars with iSpec*](https://doi.org/10.1051/0004-6361/201423945). A&A, 569, A111. [作者公开稿](https://arxiv.org/abs/1407.2608)介绍 iSpec 的分析方法。
  安装步骤见 [iSpec 安装与入门](resources/ispec.md)。
- Blanco-Cuaresma (2019). [*Modern stellar spectroscopy caveats*](https://doi.org/10.1093/mnras/stz549). MNRAS, 486, 2075–2101. [作者公开稿](https://arxiv.org/abs/1902.09558)比较合成程序、拟合方法和谱线选择的影响，可配合[更换合成程序的实验方案](tutorials/synthesis_codes.md)阅读。
- Gustafsson et al. (2008). [*A grid of MARCS model atmospheres for late-type stars. I. Methods and general properties*](https://doi.org/10.1051/0004-6361:200809724). A&A, 486, 951–970. [模型大气](resources/atmospheres.md)的几何与物理假设。
- Gerber et al. (2023). [*Non-LTE radiative transfer with Turbospectrum*](https://doi.org/10.1051/0004-6361/202243673). A&A, 669, A43.
- Piskunov & Valenti (2017). [*Spectroscopy Made Easy: Evolution*](https://doi.org/10.1051/0004-6361/201629124). A&A, 597, A16.
- Wehrhahn et al. (2023). [*PySME: Spectroscopy Made Easier*](https://doi.org/10.1051/0004-6361/202244482). A&A, 671, A171.
- García Pérez et al. (2016). [*ASPCAP: The APOGEE Stellar Parameter and Chemical Abundances Pipeline*](https://doi.org/10.3847/0004-6256/151/6/144). AJ, 151, 144. 在合成光谱网格中[拟合恒星参数和元素丰度](analysis/fitting.md)。
- Ting et al. (2019). [*The Payne: Self-consistent ab initio Fitting of Stellar Spectra*](https://doi.org/10.3847/1538-4357/ab2331). ApJ, 879, 69.
- Aitken (1936). [*IV.—On Least Squares and Linear Combination of Observations*](https://doi.org/10.1017/S0370164600014346). Proceedings of the Royal Society of Edinburgh, 55, 42–48. 观测误差相关时的最小二乘估计与[参数协方差](analysis/responses.md)。

[按测量目标选路线](OUTLINE.md#从观测量到恒星参数) · [动手练习](tutorials/README.md) · [首页](README.md)
