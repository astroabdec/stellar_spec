# 中英术语表

第一次遇到 nm、Å、mÅ 和归一化流量？
用[五行数据](basics/first_steps.md)做一次换算。
看论文里的参数表时，先查[恒星参数的单位和物理意义](parameters/README.md)。

下表按英文全称排列。
查缩写时可用页内搜索，例如输入 `EW` 可找到等值宽度。
中文栏列出本项目采用的译名，括号内补充使用说明。
译名参考[英汉天文学名词数据库](https://nadc.china-vo.org/astrodict/)，取舍见[术语核对说明](CONTRIBUTING.md#中英文术语怎么核对)。

| 英文与缩写 | 中文 | 查阅 |
| --- | --- | --- |
| Abundance / Elemental abundance | 丰度 / 元素丰度 | [丰度标度](parameters/elemental_abundances.md) |
| Air / vacuum wavelength | 空气波长与真空波长 | [统一波长标度](analysis/frames.md) |
| Alpha-shape and Lab Source Fitting to Spectrum, ALSFS | 用实验室光源谱辅助拟合连续谱（方法说明） | [逐谱级归一化](analysis/normalization.md#如何选择归一化方法) |
| Alpha-shape Fitting to Spectrum, AFS | 基于 α 形状的连续谱拟合 | [从上边界筛选连续谱点](analysis/afs.md) |
| Autocorrelation | 自相关 | [模板和自身比较](analysis/broadening_function.md) |
| Barycentric correction | 太阳系质心修正 | [速度参考系](analysis/frames.md) |
| Benchmark star | 基准星 | [对照光谱](resources/benchmarks.md) |
| Blaze function | 闪耀函数 | [谱级内的仪器响应](analysis/afs.md) |
| Blend | 混合线 | [分辨邻线](basics/identification.md) |
| Boltzmann distribution | 玻尔兹曼分布 | [同一电离级的能级布居](physics/populations.md) |
| Broadening function, BF | 展宽函数 | [不同速度的模板各占多少](analysis/broadening_function.md) |
| Chi-square | 卡方 | [误差加权的残差平方和](analysis/fitting.md) |
| Collisional broadening | 碰撞致宽（碰撞展宽） | [压强与线翼](parameters/gravity.md) |
| Column density | 柱密度 | [沿光路累积的粒子数面密度](analysis/abundance.md) |
| Continuum | 连续谱 | [物理背景](basics/continuum.md) |
| Continuum normalization | 连续谱归一化 | [用窗口估计背景](analysis/normalization.md) |
| Continuum window | 连续谱窗口 | [寻找背景采样点](basics/continuum.md#怎样估计连续谱) |
| Convective blueshift | 对流蓝移 | [恒星本身造成的位移](parameters/radial_velocity.md#这是谁相对谁的速度) |
| Convolution | 卷积 | [加权叠加平移后的轮廓](physics/broadening.md) |
| Convolution kernel | 卷积核 | [各位移的权重](physics/broadening.md) |
| Covariance | 协方差 | [两个量怎样一起变化](analysis/uncertainties.md) |
| Cross-correlation function, CCF | 互相关函数 | [相似程度随位移怎样变化](analysis/ccf.md) |
| Curve of growth | 生长曲线 | [从线强到丰度](analysis/abundance.md) |
| Data reduction | 数据归算 | [检查观测产品](analysis/quality.md) |
| Decimal exponent, dex | 对数增量（以 10 为底） | [从对数差换算倍数](parameters/elemental_abundances.md) |
| Degrees of freedom | 自由度 | [拟合后剩余的独立约束](analysis/fitting.md) |
| Departure coefficient | 偏离系数 | [实际布居与 LTE 布居之比](physics/lte.md) |
| Disk-centre spectrum | 日面中心光谱 | [观测位置与线强](tutorials/README.md#换成太阳光谱) |
| Disk-integrated spectrum | 全日面积分光谱 | [整个可见日面的光](tutorials/README.md#换成太阳光谱) |
| Doppler effect | 多普勒效应 | [从波长位移求速度](parameters/radial_velocity.md) |
| Effective temperature | 有效温度 | [测温方法](parameters/temperature.md) |
| Equivalent width, EW | 等值宽度 | [定义与测量](analysis/equivalent_width.md) |
| Excitation | 激发 | [能级布居](physics/populations.md) |
| Extinction | 消光 | [吸收和散射](physics/transfer.md) |
| Fast Fourier transform, FFT | 快速傅里叶变换 | [加速互相关计算](analysis/ccf.md#怎样用快速傅里叶变换加速互相关计算) |
| Flexible Image Transport System, FITS | 普适图像传输系统 | [文件头与坐标](basics/files.md) |
| Flux density | 流量密度 | [光谱文件中的流量与坐标](basics/spectrum.md) |
| Fourier transform spectrometer, FTS | 傅里叶变换分光仪 | [太阳光谱图集](resources/spectral_atlases.md) |
| Full width at half-maximum, FWHM | 半峰全宽 | [线形测量](basics/identification.md#线宽从哪里量) |
| Gravitational redshift | 引力红移 | [恒星表面到远处的波长变化](parameters/radial_velocity.md#这是谁相对谁的速度) |
| Infrared flux method, IRFM | 红外流量法 | [用多波段测光估计温度](parameters/temperature.md) |
| Instrumental profile | 仪器轮廓 | [单色光经光谱仪记录后呈现的谱线形状](basics/resolution.md#能分开多近的两条线) |
| Ionization | 电离 | [电离平衡](physics/populations.md) |
| iSpec | 恒星光谱分析软件 | [安装与太阳光谱测试](resources/ispec.md) |
| Jacobian matrix | 雅可比矩阵 | [每个像素对各参数的响应](analysis/responses.md) |
| J, H, K bands | J、H、K 近红外波段 | [与 Ca II H、K 谱线的区别](basics/README.md#选哪个波段) |
| Level population | 能级布居 | [处于某个能级的粒子数](physics/populations.md) |
| Likelihood | 似然（似然度） | [固定观测后比较参数](analysis/fitting.md) |
| Limb darkening | 临边昏暗 | [日面边缘为什么较暗](physics/atmosphere.md) |
| Line broadening / Spectral line broadening | [谱线展宽](https://nadc.china-vo.org/astrodict/termdetails?id=17524) | [谱线展宽的成因](physics/broadening.md) |
| Line centre / Line core | 线心 | [谱线轮廓](basics/identification.md) |
| Line depth | 线深（吸收深度） | [连续谱与归一化](basics/continuum.md) |
| Line identification | 谱线证认（谱线辨认） | [钠双线](basics/identification.md) |
| Line list | 线表 | [原子与分子线表](resources/line_lists.md) |
| Line profile | 谱线轮廓 | [从线心到线翼](basics/identification.md) |
| Line spread function, LSF | 线扩散函数 | [描述仪器轮廓的函数](basics/resolution.md#能分开多近的两条线) |
| Line wing / Line wings | 线翼 | [辨认线翼](basics/identification.md) · [用线翼测速](analysis/velocity_precision.md) |
| Local regression, LOESS | 局部回归 | [在每个波长附近拟合](analysis/afs.md) |
| Local thermodynamic equilibrium, LTE | 局部热动平衡 | [适用条件](physics/lte.md) |
| Macroturbulence | 宏观湍流 | [轮廓卷积](parameters/turbulence.md) |
| Mask | 掩膜 | [选择参与比较的点](analysis/quality.md) |
| Mass fraction | 质量分数（用百分数表示时为质量百分比） | [从原子数换算质量占比](parameters/elemental_abundances.md) |
| Maximum likelihood estimation, MLE | 极大似然估计（最大似然估计） | [互相关峰的统计解释](analysis/ccf.md) |
| Measurement error | 测量误差 | [误差与不确定度](analysis/uncertainties.md) |
| Measurement uncertainty | 测量不确定度 | [怎样报告测量结果](analysis/uncertainties.md) |
| Metallicity | 金属度（常称金属丰度） | [丰度标度](parameters/metallicity.md) |
| Microturbulence | 微观湍流 | [强弱线检验](parameters/turbulence.md) |
| Model atmosphere | 模型大气 | [选择网格](resources/atmospheres.md) |
| NLTE abundance correction | 非局部热动平衡丰度修正 | [检查修正量的符号和标度](physics/lte.md) |
| Non-local thermodynamic equilibrium, NLTE | 非局部热动平衡 | [丰度修正](physics/lte.md) |
| Opacity | 不透明度 | [单位质量的消光截面](physics/transfer.md) |
| Optical depth | 光深（光学深度） | [光能穿过多远](physics/transfer.md) |
| Oscillator strength | 振子强度 | [读线表](resources/line_lists.md) |
| Parameter degeneracy | 参数简并 | [不同参数组合给出相似的谱](analysis/responses.md) |
| Partition function | 配分函数 | [把能级权重换成粒子比例](physics/populations.md) |
| Projected rotational velocity | 投影自转速度 | [倾角](parameters/rotation.md) |
| Pseudo-continuum | 伪连续谱 | [谱线密集时怎样估计背景](basics/continuum.md) |
| Radial velocity, RV | 视向速度 | [多普勒位移](parameters/radial_velocity.md) |
| Radial velocity precision | 视向速度精度 | [哪些像素最有助于测速](analysis/velocity_precision.md) |
| Radiative transfer | 辐射转移 | [吸收与发射](physics/transfer.md) |
| Reduced chi-square | 约化卡方 | [每个自由度分到的卡方](analysis/fitting.md) |
| Residual | 残差 | [观测减模型](analysis/fitting.md) |
| Resolving power, R | 分辨本领 | [分辨单元](basics/resolution.md) |
| Saha equation | 萨哈方程 | [相邻电离级的粒子数比](physics/populations.md) |
| Signal-to-noise ratio, S/N 或 SNR | 信噪比 | [识别噪声](basics/resolution.md) |
| Solar reference abundances | 太阳参考丰度 | [换算零点](parameters/elemental_abundances.md) |
| Source function | 源函数 | [气层的发射](physics/transfer.md) |
| Spectral analysis | 光谱分析 | [按测量目标选软件](resources/software.md) |
| Spectral atlas | 光谱图集 | [参考光谱与太阳光谱图集](resources/spectral_atlases.md) |
| Spectral resolution | 谱分辨率 | [分辨本领与波长间隔](basics/resolution.md) |
| Spectral synthesis | 光谱合成 | [模型与拟合](analysis/fitting.md) · [合成程序](resources/synthesis_codes.md) |
| Statistical equilibrium | 统计平衡 | [能级的流入与流出](physics/lte.md) |
| Stellar atmosphere | 恒星大气 | [光的来源](physics/atmosphere.md) |
| Stellar spectrum | 恒星光谱 | [如何读谱](basics/spectrum.md) |
| Surface gravity | 表面重力 | [压强与电离](parameters/gravity.md) |
| Synthetic spectrum | 合成光谱 | [基准星与光谱库](resources/benchmarks.md) |
| Telluric absorption | 地球大气吸收 | [质量检查](analysis/quality.md) |
| Template spectrum / Template | 模板光谱（模板） | [作为位移参照的光谱](parameters/radial_velocity.md) |
| Two-window method | 双窗口法 | [连接两个窗口的平均流量](analysis/normalization.md) |
| Uncertainty | 不确定性（测量中常说“不确定度”） | [测量不确定度](analysis/uncertainties.md) |
| Voigt profile | 福格特轮廓（沃伊特轮廓） | [高斯和洛伦兹轮廓的卷积](physics/broadening.md) |
| Weighted least squares | 加权最小二乘 | [按各点精度拟合](analysis/fitting.md) |

## 符号与宽度

公式中 $\ln$ 表示自然对数， $\log_{10}$ 表示常用对数， $\exp(x)=e^x$。
$\Delta$ 常表示两个值之差， $\delta$ 常表示小改变量，帽号如 $\hat v$ 表示估计值。
$\propto$ 表示成正比， $\simeq$ 表示近似相等。
上下文会决定同一个字母的含义，例如 $g$ 在恒星参数里是重力加速度，在原子能级表里是统计权重。

<div align="center">

| 符号 | 可能含义 |
| --- | --- |
| $\epsilon$ | 铁氢数比（[激发温度诊断](parameters/temperature.md)）、临边昏暗系数（[自转](parameters/rotation.md)）、连续谱相对偏差（[误差](analysis/uncertainties.md)）或噪声 |
| $\sigma$ | 斯特藩–玻尔兹曼常数（[有效温度](parameters/temperature.md)）、高斯标准差（[展宽](physics/broadening.md)）或测量标准差 |
| $R$ | 分辨本领（[光谱基础](basics/resolution.md)）或萨哈电离比 $\frac{n_{\mathrm{II}}}{n_{\mathrm I}}$（[激发与电离](physics/populations.md)） |
| $K$ | 互相关拟合中的常数（[CCF](analysis/ccf.md)）或自转展宽核（[自转](parameters/rotation.md)） |
| $C$ | 归一化互相关（[CCF](analysis/ccf.md)）或协方差（[误差](analysis/uncertainties.md)） |
| $h$ | 普朗克常数（[激发与电离](physics/populations.md)）或对数波长步长（[CCF](analysis/ccf.md)） |

</div>

下面列出常用谱线宽度； $\sigma$ 是高斯轮廓在相应横轴（速度或波长）上的标准差。

<div align="center">

| 名称 | 常见符号 | 换算 |
| --- | --- | --- |
| 高斯标准差 | $\sigma$ | 定义本身 |
| 半峰全宽 | FWHM | $2\sqrt{2\ln2}\ \sigma\approx2.355\sigma$ |
| $e^{-1}$ 时的半宽 | $b$（速度）或 $\Delta\lambda_D$（波长） | $\sqrt2\ \sigma$ |
| 洛伦兹轮廓的半高半宽 | $\gamma$ | 不属于高斯换算；见[谱线展宽](physics/broadening.md) |

</div>

同一条轮廓用速度或波长作横轴时，数值会随之改变；表里的每一行都要在同一横轴下使用。

## 在数据页面遇到缩写

**仪器、巡天和档案各指什么？**
仪器记录光，巡天按计划观测一批目标，档案保存并发布数据。
点击表中的缩写可查看官方介绍或数据说明，也可按[观测波段](basics/README.md#选哪个波段)查找数据入口。

### 望远镜与观测阵列

<div align="center">

| 标记 | 英文名称 | 中文与说明 |
| --- | --- | --- |
| [CFHT](https://www.cfht.hawaii.edu/) | Canada-France-Hawaii Telescope | 加拿大–法国–夏威夷望远镜，简称加法夏望远镜 |
| [VLT](https://www.eso.org/public/teles-instr/paranal-observatory/vlt/) | Very Large Telescope | 甚大望远镜 |
| [LAMOST](https://www.lamost.org/) | Large Sky Area Multi-Object Fiber Spectroscopic Telescope | 大天区面积多目标光纤光谱天文望远镜，又名郭守敬望远镜 |
| [Chandra](https://chandra.harvard.edu/) | Chandra X-ray Observatory | 钱德拉 X 射线天文台 |
| [XMM-Newton](https://www.cosmos.esa.int/web/xmm-newton) | X-ray Multi-Mirror Mission – Newton | 牛顿 X 射线多镜面卫星 |
| [HST](https://science.nasa.gov/mission/hubble/) | Hubble Space Telescope | 哈勃空间望远镜 |
| [JWST](https://science.nasa.gov/mission/webb/) | James Webb Space Telescope | 詹姆斯·韦布空间望远镜 |
| [Spitzer](https://irsa.ipac.caltech.edu/Missions/spitzer.html) | Spitzer Space Telescope | 斯皮策空间望远镜 |
| [Gaia](https://gea.esac.esa.int/archive/) | Gaia | 盖亚天体测量卫星 |
| [ALMA](https://www.almaobservatory.org/en/home/) | Atacama Large Millimeter/submillimeter Array | 阿塔卡马大型毫米波/亚毫米波阵列，由多台天线联合观测 |
| [VLA](https://aui.edu/vla/) | Karl G. Jansky Very Large Array | 卡尔·央斯基甚大阵列，由多台射电天线联合观测 |
| [EVN](https://www.evlbi.org/) | European VLBI Network | 欧洲甚长基线干涉测量网 |

</div>

### 仪器与观测模式

| 标记 | 英文名称 | 中文与说明 |
| --- | --- | --- |
| [ESPaDOnS](resources/archives.md) | Echelle SpectroPolarimetric Device for the Observation of Stars | CFHT 的恒星阶梯光栅光谱偏振仪 |
| [IRS](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/overview.html) | Infrared Spectrograph | 斯皮策空间望远镜的红外光谱仪 |
| [HARPS](https://www.eso.org/sci/facilities/lasilla/instruments/harps.html) | High Accuracy Radial velocity Planet Searcher | 高精度视向速度行星搜寻器，安装在拉西拉天文台 3.6 米望远镜上。[太阳钠双线练习](basics/README.md#怎样认出太阳光谱中的钠双线)使用它观测的太阳光谱。 |
| [UVES](https://www.eso.org/sci/facilities/paranal/instruments/uves.html) | Ultraviolet and Visual Echelle Spectrograph | VLT 的紫外和可见光阶梯光栅光谱仪 |
| [ESPRESSO](https://www.eso.org/sci/facilities/paranal/instruments/espresso.html) | Echelle Spectrograph for Rocky Exoplanets and Stable Spectroscopic Observations | 用于岩质系外行星研究和高稳定性观测的阶梯光栅光谱仪 |
| [CRIRES+](https://www.eso.org/sci/facilities/paranal/instruments/crires.html) | CRyogenic high-resolution InfraRed Echelle Spectrograph | VLT 的低温高分辨率红外阶梯光栅光谱仪升级版 |
| [HIRES](https://koa.ipac.caltech.edu/) | High Resolution Echelle Spectrometer | 凯克高分辨率阶梯光栅光谱仪 |
| [NIRSPEC](https://koa.ipac.caltech.edu/) | Near Infrared Spectrometer | 凯克近红外光谱仪 |
| [GMOS](https://archive.gemini.edu/) | Gemini Multi-Object Spectrograph | 双子座多目标光谱仪 |
| [GNIRS](https://archive.gemini.edu/) | Gemini Near-Infrared Spectrograph | 双子座近红外光谱仪 |
| [BP/RP](https://gea.esac.esa.int/archive/) | Blue Photometer / Red Photometer | 盖亚卫星的蓝光和红光测光仪 |
| [RVS](https://gea.esac.esa.int/archive/) | Radial Velocity Spectrometer | 盖亚卫星的视向速度光谱仪 |
| [HETG](https://cxc.harvard.edu/proposer/POG/html/chap8.html) | High Energy Transmission Grating | Chandra 的高能透射光栅 |
| [RGS](https://xmm-tools.cosmos.esa.int/external/xmm_user_support/documentation/uhb/rgs.html) | Reflection Grating Spectrometer | XMM-Newton 的反射光栅光谱仪 |
| [COS](https://www.stsci.edu/hst/instrumentation/cos) | Cosmic Origins Spectrograph | HST 的宇宙起源光谱仪 |
| [STIS](https://www.stsci.edu/hst/instrumentation/stis) | Space Telescope Imaging Spectrograph | HST 的空间望远镜成像光谱仪 |
| [MIRI](https://jwst-docs.stsci.edu/jwst-mid-infrared-instrument) | Mid-Infrared Instrument | JWST 的中红外仪器 |
| [MRS（JWST）](https://jwst-docs.stsci.edu/jwst-mid-infrared-instrument/miri-observing-modes/miri-medium-resolution-spectroscopy) | Medium Resolution Spectroscopy | MIRI 的中分辨率光谱模式 |

### 巡天项目

<div align="center">

| 标记 | 英文名称 | 中文与说明 |
| --- | --- | --- |
| [LAMOST](https://www.lamost.org/dr10/) | LAMOST Spectroscopic Survey | 郭守敬望远镜光谱巡天 |
| [MRS（LAMOST）](https://www.lamost.org/dr10/v2.0/doc/mr-data-production-description_cn) | Medium-Resolution Survey | 郭守敬望远镜中分辨率巡天 |
| [GALAH](https://www.galah-survey.org/) | Galactic Archaeology with HERMES | 使用 HERMES 光谱仪的银河系考古巡天 |
| [SDSS](https://www.sdss.org/) | Sloan Digital Sky Survey | 斯隆数字巡天 |
| [APOGEE](https://www.sdss4.org/surveys/apogee-2/) | Apache Point Observatory Galactic Evolution Experiment | 阿帕奇点天文台银河系演化实验，在近红外 H 波段观测恒星 |

</div>

### 天文机构

<div align="center">

| 标记 | 英文名称 | 中文与说明 |
| --- | --- | --- |
| [ESO](https://www.eso.org/) | European Southern Observatory | 欧洲南方天文台 |
| [NRAO](https://aui.edu/nrao/) | National Radio Astronomy Observatory | 美国国家射电天文台 |
| [NASA](https://www.nasa.gov/) | National Aeronautics and Space Administration | 美国国家航空航天局 |
| [NIST](https://www.nist.gov/) | National Institute of Standards and Technology | 美国国家标准与技术研究院 |
| [NADC](https://nadc.china-vo.org/) | National Astronomical Data Center | 国家天文科学数据中心 |

</div>

### 观测档案与光谱数据库

<div align="center">

| 标记 | 英文名称 | 中文与说明 |
| --- | --- | --- |
| [MAST](https://archive.stsci.edu/) | Mikulski Archive for Space Telescopes | 米库尔斯基空间望远镜档案 |
| [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/) | Canadian Astronomy Data Centre | 加拿大天文数据中心 |
| [IRSA](https://irsa.ipac.caltech.edu/) | NASA/IPAC Infrared Science Archive | 红外科学档案 |
| [KOA](https://koa.ipac.caltech.edu/) | Keck Observatory Archive | 凯克天文台档案 |
| [GOA](https://archive.gemini.edu/) | Gemini Observatory Archive | 双子座天文台档案 |
| [SIMBAD](https://simbad.cds.unistra.fr/) | SIMBAD Astronomical Database | SIMBAD 天体数据库 |
| [VizieR](https://vizier.cds.unistra.fr/) | VizieR Catalogue Service | VizieR 星表服务 |
| [NIST ASD](https://www.nist.gov/pml/atomic-spectra-database) | NIST Atomic Spectra Database | 美国国家标准与技术研究院的原子光谱数据库 |
| [VALD](https://www.astro.uu.se/valdwiki/) | Vienna Atomic Line Database | 维也纳原子线数据库 |

</div>

选择跃迁数据时，先看[怎样读线表](resources/line_lists.md)。

### 数据产品中的标记

<div align="center">

| 标记 | 英文名称 | 中文与说明 |
| --- | --- | --- |
| [ObsID](resources/archives.md) | Observation ID | 观测编号，同一次观测可有多份数据产品 |
| JD | Julian Date | 儒略日，以日为单位连续计时 |
| MJD | Modified Julian Date | 修正儒略日，MJD = JD − 2 400 000.5 |
| HJD | Heliocentric Julian Date | 日心儒略日，将光到达的时刻换算到太阳中心 |
| BJD | Barycentric Julian Date | 太阳系质心儒略日，将光到达的时刻换算到太阳系质心 |
| [SPECSYS](analysis/frames.md#谁在运动) | Spectral reference frame | FITS 光谱坐标的参考系，例如 `BARYCENT` 表示太阳系质心系 |
| [Coadd](resources/archives.md) | Co-added spectrum | 叠加光谱，由多份光谱合并而成 |
| DR | Data Release | 数据发布版本，例如 [SDSS DR17](https://www.sdss4.org/dr17/) 表示斯隆数字巡天第 17 次数据发布 |
| [ASPCAP](https://www.sdss4.org/dr17/irspec/aspcap/) | APOGEE Stellar Parameters and Chemical Abundances Pipeline | APOGEE 恒星参数与化学丰度分析管线 |
| FGK | F-, G- and K-type stars | F、G、K 三类恒星光谱型，典型有效温度依次降低，太阳属于 G 型 |

</div>

比较两次曝光的时间，先查记录的是曝光开始、中点还是结束时刻，再核对时间尺度，如协调世界时（Coordinated Universal Time，UTC）或质心动力学时（Barycentric Dynamical Time，TDB）。
即使两份数据都写着 BJD，也要确认时间尺度相同。

总目：[全部词条与学习路线](OUTLINE.md) · [首页](README.md)
