# 激发与电离

两颗星的铁氢比相同，为什么其中一颗的 Fe I 线弱得多？
要算出有多少铁原子能吸收这个波长的光，先求出中性铁所占的比例，再看其中有多少处在这条跃迁的下能级。

中性铁原子（Fe I）失去一个电子，变成一价铁离子（Fe II），这叫**电离**（ionization）。
如果电子跃迁到较高能级，依然束缚在原子里，就发生了**激发**（excitation）。
某个能级上的粒子数称为**能级布居**（level population）。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Energy-Level_Diagrams_for_Hydrogen.png/960px-Energy-Level_Diagrams_for_Hydrogen.png" alt="氢原子的能级和跃迁，右图中指向同一能级的一组向下箭头对应一个发射线系" width="720"><br>
  <sub>图源：<a href="https://commons.wikimedia.org/wiki/File:Energy-Level_Diagrams_for_Hydrogen.png">Ivan Ramirez，据 OpenStax《Astronomy》图 5.20 修订，氢原子能级图</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></sub>
</p>

先用结构较简单的氢原子读能级图。
右图的横线代表能级，越高能量越大。
找到巴耳末系（Balmer series）的箭头，它们都指向第二能级。
沿箭头读是发射，反过来读是吸收。
氢原子要吸收巴耳末系的光子，起初就得处在第二能级。

## 同一电离级内：玻尔兹曼分布

[局部热动平衡](lte.md)（local thermodynamic equilibrium，LTE）中的“局部”，
指逐层用当地的温度和电子密度计算布居。
不同层的温度可以不同。
热运动的粒子碰撞时能把原子激发到高能级，也能使它退回低能级。
若这些碰撞比辐射过程更快地恢复平衡，各能级的布居就接近当地的热平衡值。

在 LTE 下，**玻尔兹曼分布**（Boltzmann distribution）给出同一电离级内两个能级的粒子数密度之比：

$$
\frac{n_2}{n_1}=\frac{g_2}{g_1}
\exp\left(-\frac{E_2-E_1}{kT}\right).
$$

$n$ 是单位体积内的粒子数， $g$ 是能级的统计权重，即同一能量对应的量子态数。
$E$ 是能量， $k$ 是玻尔兹曼常数， $T$ 是当地温度。
计算时 $E$ 和 $kT$ 要用同一能量单位；取 eV 时， $k\simeq8.617\times10^{-5}\ \mathrm{eV\ K^{-1}}$。
若两级权重相同，能量差为 2 eV（电子伏特），
这个比值从 5000 K 时的约 0.010 升到 6000 K 时的约 0.021。

挑几条下能级激发能不同的 Fe I 线，检查它们给出的铁丰度是否随激发能变化，就能检验模型温度。
比较前还得查[线表](../resources/line_lists.md)：下能级粒子数相同、入射辐射相同时，吸收跃迁几率越大，粒子吸收光子的速率就越高。
线表用**振子强度**（oscillator strength） $f$ 衡量这种吸收能力。

## 相邻电离级之间：萨哈方程

在局部热动平衡（LTE）下，**萨哈方程**（Saha equation）给出相邻电离级的比例。
固定温度时，Fe II 与 Fe I 的数密度之比和电子数密度成反比。
电子越多，离子俘获电子而复合的机会越多。
固定电子密度时，在太阳光球的典型条件附近，升温会提高这个电离比。

<details>
<summary>给定总铁丰度，怎样算出下能级上有多少铁？</summary>

同一电离级 $r$ 内，各能级的相对权重为 $g_i\exp(-\frac{E_i}{kT})$，其中 $E_i$ 从该级最低能量的基态算起。
把权重加起来叫**配分函数**（partition function） $U_r$。
用每项除以总和，就把相对权重换成了比例：

<div align="center">

$\displaystyle U_r(T)=\sum_i g_i\exp\left(-\frac{E_i}{kT}\right).$

$\displaystyle n_{r,i}=n_r\frac{g_i}{U_r}\exp\left(-\frac{E_i}{kT}\right).$

</div>

这里 $n_r$ 是电离级 $r$ 的总数密度， $n_{r,i}$ 是其中处于能级 $i$ 的粒子数密度。
把同一电离级的两个能级布居相除， $n_r$ 和 $U_r$ 就会消去，得到上面的玻尔兹曼公式。

要算铁在不同电离级之间的分配，可用理想、非简并气体的萨哈方程。
其中 $n_{\mathrm I}$ 和 $n_{\mathrm{II}}$ 分别是中性铁与一价铁离子的总数密度， $U_{\mathrm I}$ 和 $U_{\mathrm{II}}$ 是各自的配分函数，
均以本电离级的基态为零点； $n_e$、 $m_e$ 是自由电子的数密度和质量， $h$ 是普朗克常数，
$\chi_{\mathrm I}$ 是从中性基态移走一个电子所需的能量。
相邻两级的数密度比为

<div align="center">

$\displaystyle R=\frac{n_{\mathrm{II}}}{n_{\mathrm I}}$

$\displaystyle =\frac{2U_{\mathrm{II}}}{n_e U_{\mathrm I}} \left(\frac{2\pi m_e kT}{h^2}\right)^{\frac32} \exp\left(-\frac{\chi_{\mathrm I}}{kT}\right).$

</div>

这里电子足够稀薄，量子态的占据限制可以忽略。
电子密度 $n_e$ 在分母，电子越多越容易复合；温度越高，指数里的 $e^{-\chi_{\mathrm I}(kT)^{-1}}$ 越大，越有利于电离。
因子 2 来自电子的两种自旋态。
括号内的因子描述自由电子可占据多少量子态；它和 $n_e$ 一起决定电离与复合的平衡，计算时两项要采用一致单位。

若只需考虑 Fe I 和 Fe II，总铁数密度 $n_{\mathrm{Fe}}=n_{\mathrm I}(1+R)$。
把它代入布居式，就得到中性铁下能级 $l$ 的数密度：

<div align="center">

$\displaystyle n_{\mathrm I,l}=\frac{n_{\mathrm{Fe}}}{1+R} \frac{g_l}{U_{\mathrm I}}\exp\left(-\frac{E_l}{kT}\right).$

</div>

例如 $R=9$ 时，中性铁只占一成。
固定温度，电子密度翻倍， $R$ 降至 4.5，中性铁比例升到约 18%。
即使总铁量没变，能吸收的原子也多了。

</details>

升温可以增加中性铁中处于高激发态的比例，同时又减少中性铁的总数。
要判断某条线最终变深还是变浅，还得算下能级的实际布居、连续谱不透明度和辐射转移。

在[两条模拟铁线的练习](../tutorials/synthetic.md)中，电离比例保持不变，可以单独考察激发温度的影响。

> **参考：** Rutten 的 [*Radiative Transfer in Stellar Atmospheres*](https://robrutten.nl/Radiative_Transfer.html)（能级布居与电离平衡） · [Scott et al. (2015)](https://doi.org/10.1051/0004-6361/201424110)，
> *The elemental composition of the Sun. II. The iron group elements Sc to Ni*

参见：[局部热动平衡与偏离](lte.md) · 栏目：[谱线物理](README.md) · [首页](../README.md)
