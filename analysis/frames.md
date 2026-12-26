# 测速度前，怎样核对波长标度和参考系？

两份光谱的横轴都写着 nm，整排铁线却错开了。
先检查两份数据用的是空气波长还是真空波长，再核对速度参考系。
直接把铁线移到一起，会掩盖这两种差异。

## 空气波长还是真空波长？

同一频率的光在空气中传播得较慢，波长也较短。
空气折射率为 $n$ 时，真空波长和空气波长满足

$$
\lambda_{\mathrm{vac}}=n\lambda_{\mathrm{air}}.
$$

可见光附近若取 $n\approx1.00028$，在 600 nm 附近两者相差约 0.17 nm。
若把这 0.17 nm 当成多普勒位移，速度偏差约 $84\ \mathrm{km\ s^{-1}}$。

上面的数用来估量级。
折射率随波长变化，实际转换要核对数据和线表采用的空气折射率公式。
练习用 FITS 文件头中的 `AWAV` 表示空气波长；文本练习文件的 `waveobs` 列同样采用空气波长。
对照[钠双线](../basics/identification.md)时，就查相应的空气波长。

精密测速时，多普勒因子 $1+z$ 严格作用于真空波长。
由于空气折射率随波长变化，宽波段的空气波长不能处处按同一个因子缩放。
先把模板和观测谱换到一致的真空波长标度，再计算位移。

## 谁在运动？

<div align="center">

| 文件说明 | 横轴相对哪个参考系？ | 还能从线心读出什么？ |
| --- | --- | --- |
| Topocentric | 观测站 | 包含观测站自转和地球公转等运动的投影 |
| Heliocentric / barycentric | 日心或太阳系质心 | 已分别换到相应参考系，两者在精密测量中有区别 |
| Stellar rest frame | 恒星静止系 | 处理时采用的整体速度已经扣除，剩下的是残余位移 |

</div>

例如，一份光谱在观测站系测得 $+18\ \mathrm{km\ s^{-1}}$。
若文档把**太阳系质心修正**（barycentric correction）定义为“加到观测速度上的数”，
且本次为 $+12\ \mathrm{km\ s^{-1}}$，低速近似下结果就是 $+30\ \mathrm{km\ s^{-1}}$。
有的管线只把修正量写进文件头，有的已经改过横轴。

<details>
<summary>精密测速时，为什么不能直接加？</summary>

定义红移因子 $1+z=\lambda_{\mathrm{obs}}\lambda_0^{-1}$，即观测波长相对静止波长的倍数。
若只有沿视线的相对运动，令 $\beta=v_r c^{-1}$，狭义相对论给出

<div align="center">

$\displaystyle 1+z=\sqrt{\frac{1+\beta}{1-\beta}},\qquad \beta=\frac{(1+z)^2-1}{(1+z)^2+1}.$

</div>

第二式由第一式平方后解出。
低速时只保留一次项就有 $z\simeq\beta$。
若质心修正定义为再将波长乘以 $1+z_B$，两次缩放相乘，得到

<div align="center">

$\displaystyle 1+z_{\mathrm{corr}}=(1+z)(1+z_B).$

$\displaystyle z_{\mathrm{corr}}=z+z_B+zz_B.$

</div>

把上例两数分别看作 $cz$ 和 $cz_B$，交叉项 $czz_B$ 约为 $0.72\ \mathrm{m\ s^{-1}}$。
精密质心修正还涉及观测时间、方向和引力效应，详见 [Wright & Eastman (2014)](https://doi.org/10.1086/678541) 的式（10）。

</details>

## 怎样确认这一步做对了？

挑选分布在不同波段的几条孤立线，分别算[视向速度](../parameters/radial_velocity.md)。
若结果随波长系统漂移，先查波长标度和定标。
如果所有线一齐偏移，再查参考系、速度符号和修正是否重复。
每次转换都保留原始波长列。

> **参考：** [Blanco-Cuaresma et al. (2014a)](https://doi.org/10.1051/0004-6361/201323153)，*The Gaia FGK benchmark stars: High resolution spectral library* · [NIST Atomic Spectra Database](https://www.nist.gov/pml/atomic-spectra-database)

参见：[视向速度](../parameters/radial_velocity.md) · 栏目：[分析方法](README.md) · [首页](../README.md)
