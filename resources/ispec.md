# 怎样安装 iSpec 并打开太阳光谱？

拿到一条太阳光谱，怎样把估计的连续谱画在吸收线上方，看看它有没有跟着线翼往下弯？

**iSpec** 是一套开源的恒星光谱分析工具。
你可以在图形界面里试着拟合连续谱、测量视向速度，再用 Python 脚本对一批光谱重复同样的操作。
要测量恒星大气参数和元素丰度，iSpec 也提供合成光谱拟合和等值宽度分析两条途径。

> **编者按：** 本文根据 2024 年研讨班讲义[《iSpec 安装指北》](https://spiffy-heliotrope-933.notion.site/iSpec-53cf364299a24bf0801d5bb1489fe919)修订。
> 讲义最初发布在 Notion 上，今后在本页更新。

## 下载安装包

从[官方下载页](https://www.blancocuaresma.com/s/iSpec/manual/installation/downloads)选择 Python 3 版。
下面以 `iSpec_v20230804.tar.gz`（v2023.08.04）为例。
把压缩包解压到自己有写入权限的目录，将解压后含 `iSpec.command`、`test.command` 和 `requirements.txt` 的目录命名为 `iSpec`，放在主目录下。

检查 `iSpec/input/spectra/examples/` 里有没有 `NARVAL_Sun_Vesta-1.txt.gz`。
如果从 GitHub 只下载了源码，缺少示例数据，请到[同一版本的发布页](https://github.com/marblestation/iSpec/releases/tag/v2023.08.04)下载 `input.tar.gz`，解压到 `iSpec` 目录下。
留意有没有多套一层 `input/`。

## 配置 Python 环境

下面以有桌面环境的 Ubuntu 或 Debian 为例，使用 Bash 和 Python 3 自带的虚拟环境。
先用系统包管理器安装 `python3`、`python3-venv`、`python3-tk`。
如果还要编译合成程序，按[官方 Linux 依赖清单](https://www.blancocuaresma.com/s/iSpec/manual/installation/linux/virtualenv)准备 C 和 Fortran 编译器及开发库，包名以发行版为准。
macOS 用户可按[官方 macOS 指南](https://www.blancocuaresma.com/s/iSpec/manual/installation/osx)配置环境，再做下面的太阳光谱测试。

在终端里依次运行：

```bash
cd "$HOME/iSpec"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

用下载包自带的 `requirements.txt`。
它列出的是依赖版本下限，安装时可能得到比研讨班时期更新的版本。
若安装失败，记录 `python --version` 的输出和最先报错的包名，排查时也要核对 iSpec 版本。

## 用太阳光谱检查安装

在刚才的终端里运行：

```bash
bash test.command
```

输入 `2`，按回车，打开 NARVAL 观测的太阳光谱。
把横轴放大到 588–591 nm，找一找 589.0 和 589.6 nm 附近的两条钠吸收线。
可以对照[太阳钠双线练习](../basics/README.md#练习一辨认太阳钠双线)认线。
练习用的是 HARPS 数据，两份光谱的分辨本领不同，线深也可能不同。

如果菜单出现了，选 `2` 后却提示找不到文件，先核对上面的示例数据路径。
若报错提到 `_tkinter`，检查系统的 Python 是否装有 Tk 支持。

以后新开终端，进入同一目录并重新激活环境，就能直接打开主界面：

```bash
cd "$HOME/iSpec"
source .venv/bin/activate
bash iSpec.command
```

## 怎样用滤波和样条拟合估计连续谱？

打开太阳光谱后，选择 `Operations → Fit continuum... → Splines`。
先用中值滤波抑制噪声，再用较宽的窗口做最大值滤波，最后对滤波后的光谱做样条拟合。

保持其他设置不变，只改变最大值滤波的窗口宽度，重新拟合。
观察钠双线附近的拟合曲线。
窗口太窄时，窗口内流量最高的像素也可能落在线翼内，导致连续谱估计偏低。
再选几段吸收线稀疏的波段，检查拟合曲线是否贴近连续谱。
若光谱已经归一化，先检查拟合值是否接近 1，避免重复归一化。

## 要自己合成光谱，还缺什么？

能看到太阳双线，说明界面能读入示例数据。
要用某个辐射转移程序计算光谱，还要单独检查它能否运行。
例如，在上述 Linux 环境中，回到 `iSpec` 目录，保持虚拟环境激活，按需选择一条编译命令：

<div align="center">

| 程序 | 编译命令 |
| --- | --- |
| SPECTRUM | `make spectrum` |
| Turbospectrum | `make turbospectrum` |
| MOOG | `make moog` |

</div>

编译后先选一个小波段，配好[模型大气](atmospheres.md)和[线表](line_lists.md)，试着合成一条铁线。
记下程序版本和输入文件，方便复算。
想先了解温度和丰度怎样改变线深，可以用[练习三的模拟光谱](../tutorials/synthetic.md)做比较。

> **参考：** iSpec [安装手册](https://www.blancocuaresma.com/s/iSpec/manual/installation)、[Linux 虚拟环境与编译命令](https://www.blancocuaresma.com/s/iSpec/manual/installation/linux/virtualenv)和[连续谱拟合说明](https://www.blancocuaresma.com/s/iSpec/manual/usage/continuum)。
> 示例菜单的编号以 [v2023.08.04 发布包](https://github.com/marblestation/iSpec/releases/tag/v2023.08.04)中的 `test.command` 为准。

> **参考：** [Blanco-Cuaresma et al. (2014b)](https://doi.org/10.1051/0004-6361/201423945)，*Determining stellar atmospheric parameters and chemical abundances of FGK stars with iSpec*。
> 从归一化步骤读起，再比较等值宽度法和合成光谱拟合各用到了哪些观测信息。

栏目：[工具与数据](README.md) · [首页](../README.md)
