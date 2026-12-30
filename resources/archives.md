# 怎样查找和下载一颗恒星的历史观测光谱？

想看织女星的氢吸收线，搜到同一天、同一台仪器、同一个观测编号下的 `1116778o` 和 `1116778i`。
这是两次曝光吗？
下载 `1116778i.fits`，打开后又看到 12 行数据。
画一条光谱究竟要选哪几行？

这里先找一份可见光光谱，再看一份红外光谱。
两份文件都能直接下载，图下给出了核对读数的方法。

## 从哪里找起？

**观测档案**（observational archive）按观测计划、仪器、时间和天区等信息保存观测记录及其数据产品。
一次曝光可以对应多份文件。
反过来，一份叠加光谱也可能用到多个夜晚的曝光。
想知道一颗星在某晚有没有人观测过，先查档案里的观测时间和编号。

| 想看什么？ | 档案入口 | 英文名称 | 仪器举例 |
| --- | --- | --- | --- |
| 织女星的可见光吸收线或偏振信号 | [加拿大天文数据中心（CADC）](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/) | Canadian Astronomy Data Centre | CFHT/ESPaDOnS |
| 同一颗星在不同夜晚的谱线位移 | [欧洲南方天文台（ESO）科学档案](https://archive.eso.org/scienceportal/home?data_collection=HARPS) | ESO Science Archive Facility | HARPS、UVES、ESPRESSO |
| 热星的紫外共振线或星周物质的红外特征 | [米库尔斯基空间望远镜档案（MAST）](https://archive.stsci.edu/) | Mikulski Archive for Space Telescopes | HST/COS、STIS，JWST/MIRI |
| 约 10 μm 处的宽谱带 | [红外科学档案（IRSA）](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/overview.html) | NASA/IPAC Infrared Science Archive | Spitzer/IRS |
| 可见光或近红外的高分辨率光谱 | [凯克天文台档案（KOA）](https://koa.ipac.caltech.edu/) | Keck Observatory Archive | HIRES、NIRSPEC |
| 星团成员的可见光或近红外光谱 | [双子座天文台档案（GOA）](https://archive.gemini.edu/) | Gemini Observatory Archive | GMOS、GNIRS |

望远镜、仪器和巡天的中英文全称见[数据页面上的缩写](../glossary.md#在数据页面遇到缩写)。

想按统一的选样条件找一批恒星，可以从**光谱巡天**（spectroscopic survey）入手。
可见光有 [LAMOST](https://www.lamost.org/) 和 [GALAH](https://www.galah-survey.org/)，近红外 H 波段有 [SDSS/APOGEE](https://www.sdss4.org/dr17/irspec/spectro_data/)。
在 [Gaia 档案](https://gea.esac.esa.int/archive/)中，先分清要找的是 BP/RP 低分辨率光谱还是 RVS 光谱，再核对该次数据发布中哪些源有相应产品。

只想查一颗星的参考参数或比较两条线的轮廓？
**星表**（catalog）列出天体的位置、星等和其他测量结果。
论文附带的星表可以在 [VizieR](https://vizier.cds.unistra.fr/) 查找。
[光谱库](benchmarks.md)把选好的光谱整理成一套数据，[光谱图集](spectral_atlases.md)方便按波长查谱线。
要复核星表里的铁丰度，可以用源编号或观测编号查找当初测量用的光谱。

## 在 CADC 找织女星

1. **确认目标。**
   在 [SIMBAD 天体数据库（SIMBAD Astronomical Database）](https://simbad.cds.unistra.fr/)查 `Vega`，记下别名 `HD 172167` 和位置。
   观测者填写的目标名可能不同，用坐标还可以找到以别名登记的曝光。
2. **限定天区和仪器。**
   打开 [CADC 的 CFHT/ESPaDOnS 检索页](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/search/?collection=CFHT&Observation.instrument.name=ESPaDOnS&noexec=true)，
   以赤经 279.2347°、赤纬 +38.7837°（ICRS）为中心，搜索半径取 0.01°，即 36 角秒。
   这个半径用来找候选记录，双星还要核对分量。
   自行较大的恒星在不同年代的位置会变，漏搜时可先把坐标推算到观测历元。
3. **核对观测。**
   找观测编号 `1116778`，目标名为 `HD 172167 (Vega)`。
   观测日期为 2009 年 9 月 10 日（UTC），曝光 4 秒，分辨本领约 65 000。
   记录可查的观测仍可能在专有期（proprietary period）内，下载前先看公开日期或访问权限。
4. **选产品。**
   `1116778o` 和 `1116778i` 对应同一次曝光。
   前者是原始观测，后者是单次曝光的强度谱。
   这次选 [1116778i.fits](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1116778i.fits)（约 10 MB）。
   文件头的 `INSTMODE` 写着偏振模式，`REDUCTIO` 却写着 `Intensity`。
   若要看偏振信号，另查由四次曝光组合而成的 [`p` 产品](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/extensions.html)。

## 12 行数据，画哪几行？

用 [fv 查看 FITS 文件](../basics/files.md#不写程序怎样查看-fits-文件)，先看主数组的文件头，再打开数据表。
文件头的 `NAXIS1` 是 213 578，`NAXIS2` 是 12。
这里的 `COL1` 到 `COL12` 依次说明数组的 12 行，每三行一组。
下面从 1 开始数行号。

| 波长、强度、误差 | 连续谱归一化 | 管线的自动波长校正 |
| --- | --- | --- |
| 第 1、2、3 行 | 已做 | 已做 |
| 第 4、5、6 行 | 未做 | 已做 |
| 第 7、8、9 行 | 已做 | 未做 |
| 第 10、11、12 行 | 未做 | 未做 |

先取第 1 行作横轴、第 2 行作纵轴，截取 655–657 nm，找氢的 Hα 吸收线。
这里相邻谱级有重叠，按文件顺序会两次经过这段波长。
画到波长跳回短波端时停下，只保留第一段。
再用第 4、5 行重复一次。

<p align="center">
  <img src="../assets/figures/archive_vega.png" width="820" alt="织女星 Hα 吸收线。左图归一化强度最低约 0.189，右图未归一化强度最低约 1.221，两图分别用各自的波长数组。"><br>
  <sub>数据：CADC，CFHT/ESPaDOnS，1116778i，Upena 1.0；本仓库自绘。</sub>
</p>

两图的最低点都在第 126 706 个采样点。
左图读到 656.2545 nm，归一化强度为 0.1891，第 3 行给出的误差约为 0.0010。
右图同一点却在 656.2574 nm。
仅仅除以连续谱不会移动横坐标，为什么波长也变了？

文件头的两段处理记录给出了从地球大气吸收线估计的速度修正，分别为 0.499 和 1.834 km/s。
两者相差 1.335 km/s，在 Hα 附近相当于约 0.0029 nm，正好能解释横坐标的差别。
**每组强度都要配本组的波长。**
第 7–12 行虽未做自动波长校正，文件头仍有日心修正的记录。
图中沿用文件里的波长值。
文件头没有注明用的是空气波长还是真空波长，测速度前还需查仪器和管线文档，核对[波长标度与参考系](../analysis/frames.md)。

刚才画图时，我们只保留了第一个谱级。
第二个谱级也记录了同一条 Hα，采样点却更稀疏。
用两个谱级分别量[同一段波长内的吸收面积](../tutorials/archive_to_measurement.md)，结果会相差多少？

## 在 IRSA 找一份红外光谱

打开 [Spitzer/IRS 增强光谱测光产品（IRS Enhanced Spectrophotometric Products）](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/overview.html)，选择 **Spectra** 下的 **Browseable Directories**。
依次进入 `IRSX001800`、`r7459328`、`enhanced`，下载 [SPITZER_S5_7459328_01_merge.tbl](https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/spectra/IRSX001800/r7459328/enhanced/SPITZER_S5_7459328_01_merge.tbl)。
也可从同页的 **Primary Data Access** 按目标位置检索。

用文本编辑器打开表格。
文件头的 `OBJECT` 是 `HD268835`，观测请求编号 `AORKEY` 是 `7459328`，`EXPTYPE` 是 `wav`。
这次观测用于波长标定，我们用它练习读表和检查标记。
从列名下方的第一条数据读起：波长 5.21725 μm，流量密度 0.482723 Jy，误差 0.002503 Jy。
横轴换成了微米，纵轴用央斯基（Jy）表示每单位频率的流量密度。

<p align="center">
  <img src="../assets/figures/archive_irs.png" width="820" alt="HD 268835 的红外流量密度随波长变化，两个谱级用不同颜色标出。9.8 微米附近有两个带标记的点，长波端还有一个。"><br>
  <sub>数据：NASA/IPAC IRSA，Spitzer/IRS，AOR 7459328，<a href="https://doi.org/10.26131/IRSA399">IRS_Enh</a>；本仓库自绘。</sub>
</p>

按 `order` 区分谱级，画出 `wavelength` 和 `flux_density`，把 `bit-flag` 非零的点圈出来。
表中流量密度最大的点在 9.81401 μm，标记值为 `12288`。
先查标记含义，再决定这个点能否用于测量谱带峰值。
还要核对源的空间范围：这套产品的流量标定严格适用于点源。

## 换一颗星，怎样选文件？

| 想做什么？ | 先找哪一类产品？ | 还要查什么？ |
| --- | --- | --- |
| 从探测器计数重新归算 | 原始曝光（raw data）和定标帧（calibration frames） | 偏置、平场、波长标定曝光是否与仪器设置匹配 |
| 画一条谱线 | 已归算（reduced）、已提取（extracted）的一维光谱 | 是否已拼接谱级（order-merged），重叠处和缺口怎样处理 |
| 量等值宽度 | 归一化光谱（normalized spectrum）或保留连续谱的强度谱 | [连续谱怎样确定](../analysis/normalization.md)，误差和坏点如何记录 |
| 比较不同夜晚的速度 | 逐次曝光的光谱 | 叠加光谱（co-added spectrum）合并了哪些曝光，叠加前是否已对齐 |

记下档案、望远镜、仪器、观测计划、日期、观测编号、文件名、管线版本和筛选条件。
例如，织女星这次观测的计划号是 `09BC15`，只写目标名和日期，别人还会找到当晚的其他曝光。
发表时按[档案的引用和致谢要求](../references.md#观测档案与数据产品)注明来源。

下一步：[检查哪些采样点能用于拟合](../analysis/quality.md) · [核对波长标度](../analysis/frames.md) · [选择分析软件](software.md)

[工具与数据](README.md) · [总目](../OUTLINE.md) · [首页](../README.md)
