# 怎样复算太阳 Fe I 615.162 nm 的结果？

[反演练习](../../tutorials/iron_abundance.md) · [不确定度算例](../../analysis/uncertainties.md#用一条太阳铁线测丰度该保留几位小数) · [数据出处](../../references.md#太阳练习的数据来源)

以下命令都从仓库根目录运行。
只核对插值、积分和误差预算时，第一步就够了。
从原始输入重新生成表格时，再做第二至四步。

## 只核对算术

```sh
python scripts/solar_iron/check.py
```

只用 Python 标准库。
程序检查 17 个网格点和 27 个计算条件，在 61 个模型采样点上重新积分，并核对反演插值、局部斜率、四份谱的散布和含协方差的误差预算。
应读到插值 7.393644、求根后的模型面积 48.067253 mÅ、局部对数斜率 0.4671 和示例标准不确定度 0.0468 dex。
这一步只读下面的计算结果，不执行辐射转移。

| 文件 | 可以怎样用 |
| --- | --- |
| [growth.csv](example/growth.csv) | 从 `W30_mA` 找到夹住观测面积的两行，再比较三个半宽 |
| [profile.csv](example/profile.csv) | `all`、`target_only`、`without_target` 是同一丰度下的三条合成谱 |
| [checks.csv](example/checks.csv) | 每行固定该次观测面积，重求丰度后再合成。`change_dex` 相对 HARPS 编号 1 的基准解 |
| [summary.json](example/summary.json) | `scenario` 只包含指定误差假设下的传播结果，其余字段记录观测面积、模型量和残差 |

`mA` 在这些列名中表示毫埃（mÅ），`air_nm` 是空气波长的 nm 数值。

## 准备 19 个输入文件

复算环境为 Python 3.9.19、NumPy 1.26.4、SciPy 1.13.1，绘图用 Matplotlib 3.8.4。
脚本用 `scipy.integrate.trapezoid`。
若要运行仓库的全部绘图脚本，另看[整套绘图环境](../figures/README.md)。

```sh
python -m pip install numpy scipy matplotlib
python scripts/solar_iron/prepare.py
```

[prepare.py](prepare.py) 默认把文件放在 `build/fe-inputs`，对 19 项输入逐一核对 SHA-256，并比较大气文件头中的逐元素组成。
首次运行需要联网。
[iSpec 的 v2023.08.04 发布页](https://github.com/marblestation/iSpec/releases/tag/v2023.08.04)提供的 `input.tar.gz` 整包约 1.55 GB。
程序按顺序读取，取到下表指定的两个文件就停止。
网络不稳时可以自行从发布页下载，在准备命令后加 `--archive /path/to/input.tar.gz`。
已经解压的两个文件也可按下表的相对路径放进 `build/fe-inputs`。
若校验失败，先核对版本或另选空目录，脚本不会覆盖已有文件。

| 来源 | 文件 |
| --- | --- |
| [Gaia FGK 基准星光谱库](https://www.blancocuaresma.com/s/benchmarkstars) 2025 目录 | `Sun_HARPS_1_R42KNorm.txt.gz` 及编号 2、3、4，另取编号 1 的 `R42K` 和 `RmaxNorm` |
| [Castelli 太阳专用模型](https://wwwuser.oats.inaf.it/fiorella.castelli/sun.html) | `ap00t5777g44377k1odfnew.dat`，72 层，一维平行平面，无对流超射 |
| [ATLAS9 网格](https://wwwuser.oats.inaf.it/fiorella.castelli/grids.html) | `k0` 与 `k2` 各取 (5500, 4.5)、(5750, 4.0)、(5750, 4.5)、(5750, 5.0)、(6000, 4.5)，坐标为有效温度（K）和 $\log g$（cgs） |
| iSpec 元素与原子数据 | `input/abundances/Grevesse.1998/stdatom.dat` |
| iSpec 采用的 Gaia-ESO 原子线表 | `input/linelists/transitions/GESv6_atom_nohfs_noiso.420_920nm/atomic_lines.tsv` |

只按文件名中的金属度挑选大气可能混入 α 元素丰度不同的模型。
在这里，太阳专用模型的氧和镁相对总粒子数的对数丰度分别是 −3.21 和 −4.46。
检查 `ABUNDANCE CHANGE` 各行后再比较。
用于温度、重力灵敏度的两套结构网格都通过了这项检查。

## 编译此次使用的 SPECTRUM

从上述 iSpec 发布页取得 v2023.08.04 的源代码。
本实验直接运行其中 [synthesizer/spectrum](https://github.com/marblestation/iSpec/tree/v2023.08.04/synthesizer/spectrum) 的 SPECTRUM 2.77。
不需要启动 iSpec 图形界面，也不调用它的 Python 封装。
这个版本的 [AO 线表读取顺序](https://github.com/marblestation/iSpec/blob/v2023.08.04/synthesizer/spectrum/linelst12b.c)很重要。

以下为已实测的 Windows 路径示例。
把源目录和 Zig 0.13.0 编译器的路径换成本机路径。
[build_spectrum.py](build_spectrum.py) 从该版 Makefile 的 `spectrum` 目标选取 81 个 C 文件，用 `zig cc -std=gnu89 -fcommon -O2` 编译，不改源文件。

```powershell
python scripts/solar_iron/build_spectrum.py C:/iSpec/synthesizer/spectrum --zig C:/zig/zig.exe
```

已有同一版独立程序可略过编译。
其他系统可按对应平台编译该目录的 `spectrum` 目标，核对程序启动信息含 `Version 2.77` 和 `Integrated Disk`，再将下方的可执行文件路径换成实际值。
本仓库不附带第三方程序、模型大气和线表。

## 重新合成并检查

```sh
python scripts/solar_iron/measure.py --spectrum build/spectrum.exe
python scripts/solar_iron/check.py build/fe-results
```

[measure.py](measure.py) 在 `build/fe-results` 写入四份结果文件。
可用 `--inputs` 和 `--out` 改目录。
检查程序要求重新合成的 17 个面积与示例相差小于约 0.01 mÅ，各条件解与示例相差小于约 0.001 dex。
这些容差只用于检查数值复现，不能用来估计天体物理测量精度。

### 核对程序实际读到的量

1. 读取 `spectrum_support=T` 且空气波长落在 6129–6174 Å 的记录，共 1146 条。
   不按预计算的线深删线，SPECTRUM 内部仍会筛选。
   使用不拆分超精细结构和同位素的原子表，不额外合并其他线表。
2. [synthesis.py](synthesis.py)给每次合成建立临时目录，运行 `spectrum txn`。
   `t` 读取 ATLAS9 文件头，`x` 读取[固定丰度文件](https://github.com/marblestation/iSpec/blob/v2023.08.04/synthesizer/spectrum/infix.c)，`n` 关闭逐点输出。
   固定丰度文件首行为 `HYDROGEN`，下一行为原子序数 26 和 $A(\mathrm{Fe})$，例如 `26 7.4000000`。
   输入的铁丰度同时作用于该表的其他铁线。
   `stdatom.dat` 中氢与铁的对数数目比以总量为分母，分别为 −0.036 和 −4.54，换到氢取 12 的标度约为 7.496。
   这个原始参考值不限制反演结果。
3. 在 6149–6154 Å 合成，步长 0.002 Å，使用全日面积分的归一化输出。
   代码没有启用逐层微观湍流开关，谱线计算采用传入的常数。
   将输出波长除以 10 转成 nm，按线心附近的速度间隔做局部卷积。
   仪器高斯核的半峰全宽为 $c/42000$，与宏观湍流高斯核的标准差按方差相加。
   自转核按[线性临边昏暗](../../parameters/rotation.md)逐格积分。
   各核分别归一化，只取有完整卷积支持的部分。
4. 将模型插到观测的 1 pm 网格，取 61 点积分。
   固定窗口面积求根，丰度搜索边界为 6.95 和 8.10。
   主网格在 7.10–7.90 之间，每隔 0.05 dex 合成一次。
   局部响应使用解两侧各 0.01 dex。
   步长减半到 0.001 Å 时，丰度变化小于 0.00001 dex。
   `checks.csv` 还给出额外的模型平移与宏观湍流测试。

### 重画图

```sh
python scripts/figures/make_solar_iron.py
```

默认读取 `example` 的合成结果，并从[配图缓存](../figures/README.md)读取编号 1 的观测谱。
如已运行输入准备步骤，可把环境变量 `STELLAR_SPEC_FIGURE_CACHE` 设为 `build/fe-inputs` 的绝对路径。
要改用本机重算结果，可把 `STELLAR_SPEC_IRON_RESULT` 设为 `build/fe-results` 的绝对路径。
图片写到 `assets/figures/solar_iron.png`。

> **参考**　[太阳练习数据](../../references.md#太阳练习的数据来源) · [模型大气、光谱合成与拟合](../../references.md#模型大气光谱合成与拟合) · [SPECTRUM 软件记录](https://ascl.net/9910.002)
