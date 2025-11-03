# Schwarzschild黑洞的物理理论与数学基础:度规、测地线与光线传播

## 引言与研究范围

本文系统梳理施瓦西(Schwarzschild)黑洞的物理理论与数学基础,围绕四条主线展开:第一,完整给出施瓦西度规的线元与矩阵表达,澄清各项系数的物理意义;第二,从拉格朗日作用量出发推导测地线方程,并明确第一积分与守恒量(能量、角动量);第三,聚焦零测地线(光线),推导有效势与轨道方程,讨论冲击参数与临界行为,以及光子球与强场透镜效应;第四,阐明事件视界与施瓦西半径、坐标奇点与曲率奇点的区分,并在弱场极限下与牛顿引力建立联系。文中同时整理常用公式、物理常数与边界/初始条件,供研究与教学参考。

施瓦西度规是爱因斯坦广义相对论真空场方程在球对称、静态、无电荷、无宇宙常数条件下的精确解,描述非旋转中心质量外部的时空几何;它在远距离处渐近平坦,弱场极限回归牛顿引力势。作为黑洞模型的基准解,施瓦西时空是理解更一般黑洞解(如Reissner–Nordstrøm、Kerr)及强引力场下光线传播与轨道动力学的出发点。[^1][^2]

本文结构如下:第1节给出度规与几何性质;第2节推导测地线与守恒量;第3节深入分析零测地线与强场光线传播;第4节讨论视界与奇点;第5节给出公式与常数汇编;第6节收束为结论与进一步研究方向。

[^1]: Sean Carroll, Spacetime and Geometry(第7章:Schwarzschild解与黑洞)。https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll7.html  
[^2]: Schwarzschild metric(维基百科)。https://en.wikipedia.org/wiki/Schwarzschild_metric

---

## 第1节:Schwarzschild度规与时空几何

施瓦西时空在 Schwarzschild 坐标系(t, r, θ, φ)中的线元可写为:

ds² = c² dτ² = (1 − r_s/r) c² dt² − (1 − r_s/r)⁻¹ dr² − r² dΩ²,

其中 dΩ² = dθ² + sin²θ dφ²,r_s = 2GM/c² 为施瓦西半径。[^2][^3]

这一定义包含了两个层面的“长度”:坐标时 t 是无穷远静止观测者记录的时间,固有时 τ 是随动观测者(自由落体或静止于 r)的自有时间。对静止观测者有 dτ² = g_tt dt² = (1 − r_s/r) dt²,表明引力时间膨胀。[^3][^4]

[^3]: UCSD PHYS 110B 讲义:The Schwarzschild Metric。https://hepweb.ucsd.edu/ph110b/110b_notes/node75.html  
[^4]: Schwarzschild Geometry(JILA)。https://jila.colorado.edu/~ajsh/bh/schwp.html

### 1.1 推导前提与弱场极限

推导从真空爱因斯坦场方程 R_μν = 0 出发,结合球对称与静态假设:度规不显含 t,角向部分保持标准球坐标结构,径向坐标 r 定义为“周长除以 2π”。在 r → ∞ 的渐近区,要求度规退化为平直闵可夫斯基时空。弱场极限下,度规时间分量 g_tt 与牛顿引力势 Φ 满足

g_tt ≈ −(1 + 2Φ/c²),Φ ≈ −GM/r,

据此可读出 g_tt = −(1 − r_s/r),并通过场方程确定其余分量,最终闭式解为上述施瓦西线元。[^5]

[^5]: Physics LibreTexts:施瓦西度规(Part 1)。https://phys.libretexts.org/Bookshelves/Relativity/General_Relativity_(Crowell)/06%3A_Vacuum_Solutions/6.02%3A_The_Schwarzschild_Metric_(Part_1)

### 1.2 度规张量与Christoffel符号

在几何单位制(c = G = 1)下,施瓦西度规矩阵(坐标顺序 t, r, θ, φ)为

g_μν = diag(−(1 − 2M/r), (1 − 2M/r)⁻¹, r², r² sin²θ),

其逆 g^μν = diag(−(1 − 2M/r)⁻¹, (1 − 2M/r), r⁻², (r² sin²θ)⁻¹)。[^1][^2]

Christoffel符号(非零分量)为:

Γ^t_{tr} = Γ^t_{rt} = M/(r(r − 2M)),  
Γ^r_{tt} = M(r − 2M)/r³,  
Γ^r_{rr} = −M/(r(r − 2M)),  
Γ^r_{θθ} = −(r − 2M),  
Γ^r_{φφ} = −(r − 2M) sin²θ,  
Γ^θ_{rθ} = Γ^θ_{θr} = 1/r,  
Γ^θ_{φφ} = − sinθ cosθ,  
Γ^φ_{rφ} = Γ^φ_{φr} = 1/r,  
Γ^φ_{θφ} = Γ^φ_{φθ} = cotθ。

它们用于构造测地线方程、曲率张量与不变量。[^1]

为便于比较,下表汇总两种单位制下的关键表达式。

为展示度规在不同单位制下的形式,表1给出线元与矩阵表达的对照。

表1:Schwarzschild度规与矩阵(几何单位 vs SI单位)

| 项目 | 几何单位(c=G=1) | SI单位(c,G恢复) |
|---|---|---|
| 线元 | ds² = −(1 − 2M/r) dt² + (1 − 2M/r)⁻¹ dr² + r² dΩ² | ds² = c² dτ² = (1 − r_s/r) c² dt² − (1 − r_s/r)⁻¹ dr² − r² dΩ² |
| 度规矩阵 g_μν | diag(−(1 − 2M/r), (1 − 2M/r)⁻¹, r², r² sin²θ) | diag(−(1 − r_s/r), (1 − r_s/r)⁻¹, r², r² sin²θ) |
| 逆变矩阵 g^μν | diag(−(1 − 2M/r)⁻¹, (1 − 2M/r), r⁻², (r² sin²θ)⁻¹) | diag(−(1 − r_s/r)⁻¹, (1 − r_s/r), r⁻², (r² sin²θ)⁻¹) |

注:M = GM/c² 为几何质量;r_s = 2GM/c²。[^1][^3]

为便于后续轨道动力学使用,表2列出主要Christoffel符号。

表2:Christoffel符号(几何单位)

| 指标 | 表达式 |
|---|---|
| Γ^t_{tr} = Γ^t_{rt} | M/(r(r − 2M)) |
| Γ^r_{tt} | M(r − 2M)/r³ |
| Γ^r_{rr} | −M/(r(r − 2M)) |
| Γ^r_{θθ} | −(r − 2M) |
| Γ^r_{φφ} | −(r − 2M) sin²θ |
| Γ^θ_{rθ} = Γ^θ_{θr} | 1/r |
| Γ^θ_{φφ} | − sinθ cosθ |
| Γ^φ_{rφ} = Γ^φ_{φr} | 1/r |
| Γ^φ_{θφ} = Γ^φ_{φθ} | cotθ |

[^1]

### 1.3 曲率不变量与奇点判据

曲率张量的独立不变量可用来区分“坐标奇点”与“真实曲率奇点”。施瓦西时空中,Kretschmann不变量为

K ≡ R^αβγδ R_αβγδ = 12 r_s² / r⁶ = 48 G² M² / (c⁴ r⁶),

在 r → 0 时发散,标志着真实的物理曲率奇点;而在 r = r_s 处 K 有限,对应坐标奇点,可经坐标变换消除。[^2]

进一步,Riemann 张量的若干非零分量(在正交归一基下)给出径向与角向曲率行为,例如:

R^r̂_t̂r̂t̂ = −r_s / r³,  
R^θ̂_φ̂θ̂φ̂ = −r_s / r³,  
R^θ̂_t̂θ̂t̂ = R^φ̂_t̂φ̂t̂ = r_s / (2r³),  
R^r̂_θ̂r̂θ̂ = R^r̂_φ̂r̂φ̂ = r_s / (2r³)。

这些结果表明:曲率随 r⁻³ 衰减,随质量 M 线性增长;K 随 r⁻⁶ 衰减,说明靠近奇点时潮汐效应迅速增强。[^2]

### 1.4 坐标奇点与事件视界

在 Schwarzschild 坐标系中,r = r_s 处 g_tt → 0、g_rr → ∞,似乎是“奇点”,但这不是曲率发散,而是坐标选择造成的坐标奇点。事件视界作为零超曲面,由 g_μν 决定的局部光锥结构发生关键变化:在 r > r_s 区域,t 方向为类时、r 为类空;跨越 r = r_s 后,t 变为类空、r 变为类时,导致任何粒子(包括光子)只能沿 r 减小的方向不可逆地落向奇点。因此,事件视界是“信息不可逃逸”的边界,而非物理表面。[^1][^4]

---

## 第2节:测地线方程与第一积分(拉格朗日方法)

测地线是自由粒子在弯曲时空中的“最直”路径。以作用量 S = −mc ∫ dλ √(−g_μν ẋ^μ ẋ^ν) 为起点,采用仿射参数 λ(对类光曲线用仿射参数,类时曲线可用固有时 τ)得到欧拉–拉格朗日方程,等价于

d²x^μ/dλ² + Γ^μ_{νρ} dx^ν/dλ dx^ρ/dλ = 0。

对于施瓦西时空,利用球对称性与静态性可获得两个第一积分:能量与角动量守恒。[^6][^7]

[^6]: David Tong:General Relativity(Lecture Notes),测地线与作用量。https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S1.html  
[^7]: Schwarzschild geodesics(维基百科)。https://en.wikipedia.org/wiki/Schwarzschild_geodesics

### 2.1 拉格朗日与欧拉–拉格朗日方程

构造拉格朗日 L = √(−g_μν ẋ^μ ẋ^ν),对 t, r, θ, φ 应用欧拉–拉格朗日方程 d/dλ(∂L/∂ẋ^μ) − ∂L/∂x^μ = 0。由于度规不显含 t 与 φ,得到循环坐标对应的守恒量:能量 E 与角动量 L(或比角动量 h)。[^6]

### 2.2 第一积分与守恒量

在几何单位下,类时测地线(质量 m)的守恒量取如下形式(读者可依需要恢复 c):

E/m = (1 − 2M/r) ṫ,  
h = r² φ̇,

其中上标点表示对仿射参数 λ 的导数(对类时测地线亦可用 τ 参数化)。能量守恒对应时间平移不变性(类时 Killing 矢量),角动量守恒对应轴对称性(类 Killing 矢量)。[^7]

径向运动可用“有效势”形式表示:

(ṙ)² = E² − (1 − 2M/r)(c² + h²/r²),

或以固有时 τ 形式写为

(dr/dτ)² = E² − (1 − 2M/r)(c² + h²/r²),

从而揭示“离心势”与“引力势”耦合导致的近日点进动、轨道稳定性等结构。[^7]

为便于使用,表3汇总守恒量与运动方程。

表3:守恒量与第一积分(几何单位,类时测地线)

| 量 | 定义 | 方程/意义 |
|---|---|---|
| 比能量 E | E/m | (1 − 2M/r) ṫ = E |
| 比角动量 h | L/m | h = r² φ̇ |
| 径向方程 | ṙ² | ṙ² = E² − (1 − 2M/r)(c² + h²/r²) |
| 角向方程 | φ̇ | φ̇ = h/r² |

在 c, G 显式恢复的SI形式中,E/m 的量纲为速度,可通过 t ̇ 与 g_tt 的耦合体现引力时间膨胀:固定 r 处,固有时与坐标时的关系为 dτ² = g_tt dt²。[^3][^6]

### 2.3 类时、类光测地线的参数化

对类时测地线,常用固有时 τ 参数化世界线,作用量极值等价于固有时极值。对类光测地线,固有时无物理意义,需采用仿射参数 λ 保证测地线方程的线性齐次性质与数值稳定。对径向自由落体,经典结果给出坐标时与固有时的显式积分,揭示接近视界时坐标时的发散与固有时有限之间的差异(详见第3.4节与附录B)。[^7]

---

## 第3节:零测地线(光线)与强场光线传播

零测地线对应 m = 0,光子的世界线满足 g_μν dx^μ dx^ν = 0。以作用量变分或拉格朗日方法可得守恒量与有效势,进而推导出轨道方程(首次积分与Binet型二阶方程)。强场下,光线可能出现多次绕转、冲击参数临界行为与光子球附近的高度放大。[^7][^8]

[^8]: Photon sphere(维基百科)。https://en.wikipedia.org/wiki/Photon_sphere

### 3.1 零测地线的守恒量与有效势

零测地线的守恒量形式为

(1 − 2M/r) ṫ = E_γ,  
r² φ̇ = L_γ,

其中 E_γ, L_γ 分别为光子的比能量与比角动量。引入冲击参数 b ≡ L_γ/E_γ(几何单位下量纲为长度),径向有效势的首次积分写为

(1 − 2M/r) ṙ² + V_eff(r) = E_γ²,V_eff(r) = L_γ² (1 − 2M/r)/r²。

在远距离处 V_eff ≈ L_γ²/r²,恢复牛顿极限;在视界附近 g_tt → 0 强引力时,有效势的结构导致光路显著弯曲。[^7]

为清晰对比,表4汇总零测地线的关键公式。

表4:零测地线关键量与方程(几何单位)

| 量 | 定义/方程 | 说明 |
|---|---|---|
| 比能量 E_γ | (1 − 2M/r) ṫ = E_γ | 时间 Killing 守恒 |
| 比角动量 L_γ | r² φ̇ = L_γ | 轴对称守恒 |
| 冲击参数 b | b ≡ L_γ/E_γ | 决定弯曲程度 |
| 首次积分 | ṙ² = E_γ² − (1 − 2M/r) (L_γ²/r²) | 由 g_μν dx^μ dx^ν = 0 约束 |
| 有效势 | V_eff(r) = L_γ² (1 − 2M/r)/r² | 强场下显著影响轨道 |

[^7]

### 3.2 轨道方程与稳定性

令 u ≡ 1/r,将首次积分开方后平方,可得Binet型方程:

(du/dφ)² = r_s u³ − u² + 1/b²,  
d²u/dφ² = (3/2) r_s u² − u。

其中 r_s = 2M(几何单位)。该方程描述光子轨道弯曲的全局几何,在弱场下近似为 du/dφ ≈ (GM/c²)/b,给出经典偏转角 δφ ≈ 4GM/(c² b)。在强场下,方程非线性增强,靠近 r ≈ 1.5 r_s 处出现不稳定圆轨。[^7]

为直观比较牛顿与广义相对论(GR)光偏转,表5给出近似与适用范围。

表5:弱场光偏转(牛顿 vs GR)

| 近似 | 公式 | 适用条件 | 说明 |
|---|---|---|---|
| 牛顿(非相对论) | δφ ≈ 2GM/(c² b) | 远方掠过,弱场 | 约为GR值的一半 |
| GR | δφ ≈ 4GM/(c² b) | 远方掠过,弱场 | 与观测一致 |
| 强场 | 用Binet方程数值积分 | b 接近临界 | 出现多次绕转与高放大 |

在弱场范围,采用更精细的分析可获得高精度的光弯曲解析近似公式,与数值积分结果偏差优于千分级,有利于与天文观测比对。[^9]

[^9]: Accurate analytic formula for light bending in Schwarzschild metric(A&A, 2020)。https://www.aanda.org/articles/aa/full_html/2020/08/aa37471-20/aa37471-20.html

临界冲击参数与不稳定圆轨半径:

b_crit = (3√3 / 2) r_s ≈ 2.598 r_s,  
r_crit = (3/2) r_s。

当 b → b_crit⁺,光线在 r ≈ r_crit 附近多次绕转,偏折角趋于发散;小于 b_crit 的光线被黑洞俘获。r = r_crit 处对应不稳定的圆形光子轨道,是“最后光子轨道”的临界半径。[^7][^8]

### 3.3 光子球与强场透镜效应

光子球是非旋转黑洞在 r = 1.5 r_s 处的球面,光子可围绕黑洞做不稳定圆轨。强场透镜下,观测者接收到的光子可能绕黑洞多次(两圈、三圈……)后出射,形成多像与极大的流量放大。越靠近临界轨道,绕转次数越多,放大率按对数发散趋势增长;数值与解析研究均显示围绕光子球存在“发散反射”与“多回旋”几何光学现象。[^8][^10][^11]

近期研究表明,若光源位于光子球内部,出射光线的传播与时间延迟呈现新的几何与动力学特征;某些模型中(如带电或非线性电动力学黑洞)可出现多个光子球层,导致更复杂的多重像与阴影结构。[^12][^13]

[^10]: Divergent reflections around the photon sphere of a black hole(Nature, 2021)。https://www.nature.com/articles/s41598-021-93595-w  
[^11]: Gravitational lensing by black holes with multiple photon spheres(Phys. Rev. D)。https://link.aps.org/doi/10.1103/PhysRevD.105.124064  
[^12]: Analytical description for light propagation with the source inside the photon sphere(EPJC, 2025)。https://ui.adsabs.harvard.edu/abs/2025EPJC...85..794G/abstract  
[^13]: Gravitational lensing and shadow around a non-minimally coupled black hole(EPJC, 2025)。https://link.springer.com/article/10.1140/epjc/s10052-025-14793-8

为帮助识别不同 b 范围的轨道行为,表6给出分类与特征。

表6:冲击参数 b 与轨道类型

| b 范围 | 轨道行为 | 观测特征 |
|---|---|---|
| b > b_crit | 偏折但不俘获 | 弱到中等偏折,引力透镜单像或双像 |
| b = b_crit | 临界绕转 | 高度放大,多重像趋于重合 |
| b < b_crit | 俘获 | 无出射,入射光被黑洞吞没(阴影边界) |

### 3.4 径向光子的时间行为

径向光子(h = 0)的零测地线在 SI 单位下由

t = const ± (1/c) [r + r_s ln|r/r_s − 1|],  
τ = const(仿射参数 λ 下 r = c₁ λ + c₂)

描述。前者揭示了坐标时 t 在接近 r = r_s 时的对数发散,而仿射参数下光子的坐标线性推进,反映视界附近的坐标效应与实际光传播的“仿射正规化”之间的差异。[^7]

---

## 第4节:事件视界、施瓦西半径与奇点

施瓦西半径 r_s = 2GM/c² 标记事件视界的半径尺度。事件视界是零超曲面 r = r_s,一旦越过此边界,任何信号都不能返回外部时空。球对称真空解的唯一性由 Birkhoff 定理保证:外部时空必为施瓦西几何,中心天体的径向脉动不会影响外部稳态度规(只要保持真空与球对称)。[^1]

区分两类奇点至关重要:坐标奇点 r = r_s 与真实曲率奇点 r = 0。前者是坐标选择导致的光锥结构变化,不伴随曲率发散;后者则由 Kretschmann 不变量发散表征,物理上表示时空曲率的无限增长。[^1][^2]

潮汐力是质量梯度引起的相对论效应,在 r ≈ r_s 附近尤为显著。对自由落体观测者,潮汐加速度大致按 c⁶/(G² M²) 标度增长,说明小质量黑洞的事件视界处潮汐强烈,而超大质量黑洞的事件视界处潮汐相对温和(因 r_s 增大,曲率标量 K ∝ M²/r⁶ 减小)。[^14][^2]

嵌入图(Flamm 抛物面)为理解空间弯曲提供直观图景:在 t = 常数、θ = π/2 的切片上,空间度规为 −ds² = (1 − r_s/r)⁻¹ dr² + r² dφ²,将其等距嵌入欧氏三维空间可得到曲面 w = 2√(r_s(r − r_s)),展示引力井的“空间几何”。此图仅为空间切片的几何表示,不可与引力势的牛顿直观混同。[^2]

[^14]: Black Holes and Tidal Forces(NASA Space Math)。https://spacemath.gsfc.nasa.gov/stars/4Page33.pdf

---

## 第5节:公式与常数汇编(便于查阅)

为便于研究与教学,本节汇总关键公式、物理常数与边界/初始条件。

### 5.1 关键公式清单

表7:施瓦西度规与曲率不变量

| 主题 | 公式 | 说明 |
|---|---|---|
| 线元(SI) | ds² = (1 − r_s/r) c² dt² − (1 − r_s/r)⁻¹ dr² − r² dΩ² | Schwarzschild 坐标 |
| 线元(几何) | ds² = −(1 − 2M/r) dt² + (1 − 2M/r)⁻¹ dr² + r² dΩ² | c=G=1 |
| dΩ² | dθ² + sin²θ dφ² | 球面度量 |
| r_s | r_s = 2GM/c² | 施瓦西半径 |
| Kretschmann | K = 12 r_s² / r⁶ = 48 G² M² / (c⁴ r⁶) | 曲率奇性判据 |

[^2][^3]

表8:测地线与零测地线

| 类别 | 公式 | 说明 |
|---|---|---|
| 类时守恒 | (1 − 2M/r) ṫ = E;h = r² φ̇ | 第一积分 |
| 径向有效势 | ṙ² = E² − (1 − 2M/r)(c² + h²/r²) | 类时 |
| 零测地守恒 | (1 − 2M/r) ṫ = E_γ;r² φ̇ = L_γ | m = 0 |
| 冲击参数 | b ≡ L_γ/E_γ | 决定偏折 |
| 首次积分(光) | ṙ² = E_γ² − (1 − 2M/r)(L_γ²/r²) | g_μν dx^μ dx^ν = 0 |
| Binet 方程 | (du/dφ)² = r_s u³ − u² + 1/b²;u ≡ 1/r | 光轨道 |
| 临界参数 | b_crit = (3√3/2) r_s;r_crit = (3/2) r_s | 不稳定圆轨 |

[^7][^8]

表9:弱场近似与时间膨胀

| 主题 | 公式 | 说明 |
|---|---|---|
| 时间膨胀 | dτ² = g_tt dt² = (1 − r_s/r) dt² | 固定 r 处 |
| 弱场度规 | g_tt ≈ −(1 + 2Φ/c²),Φ = −GM/r | 牛顿极限 |
| 光偏转(GR) | δφ ≈ 4GM/(c² b) | 远方掠过 |
| 光偏转(牛顿) | δφ ≈ 2GM/(c² b) | 约 GR 一半 |

[^6][^9]

### 5.2 物理常数与单位换算

表10:常用常数与符号

| 符号 | 名称 | 数值(约) | 单位 |
|---|---|---|---|
| c | 光速 | 2.99792458 × 10⁸ | m·s⁻¹ |
| G | 引力常数 | 6.67430 × 10⁻¹¹ | m³·kg⁻¹·s⁻² |
| M | 中心质量 | — | kg |
| r_s | 施瓦西半径 | 2GM/c² | m |
| M(几何) | 几何质量 | GM/c² | m |

施瓦西半径与质量成正比,典型数量级:太阳质量 M☉ 的 r_s ≈ 2.95 km;地球质量的 r_s ≈ 9 mm。[^3][^15]

[^15]: Black Holes(HyperPhysics)。http://hyperphysics.phy-astr.gsu.edu/hbase/Astro/blkhol.html

### 5.3 边界条件与初始条件

在数值或解析研究中,通常指定如下条件以保证物理一致性与数值稳定:

- 渐近条件:r → ∞ 时度规 → 闵可夫斯基,时间膨胀因子 → 1。
- 视界边界:r = r_s 处采用仿射参数,避免坐标发散带来的数值不稳定。
- 零测地线初值:给定冲击参数 b 与入射方向;临界轨道 b = b_crit 附近需提高数值精度。
- 对称性与守恒量:利用球对称与静态性,仅在赤道面(θ = π/2)研究轨道,角动量守恒保证 φ 方向运动闭合。

---

## 结论与进一步研究方向

本文围绕施瓦西黑洞的度规、测地线与光线传播给出了系统化的推导与解释。度规的时间与径向分量分别编码引力时间膨胀与空间弯曲;测地线的两个第一积分(能量与角动量)揭示轨道动力学的核心结构;零测地线的Binet方程在强场下呈现非线性特征,决定光子是否被俘获或绕转,并自然引出光子球的临界半径 r = 1.5 r_s 与临界冲击参数 b_crit。弱场下,光偏折角 δφ ≈ 4GM/(c² b) 与时间膨胀公式 dτ = √(1 − r_s/r) dt 清晰体现 GR 与牛顿极限的差异。

从理论与观测的交叉看,强场透镜效应的高精度解析近似与数值模拟在近年取得显著进展,为事件视界望远镜(EHT)等多波段观测提供更精细的理论对照框架。进一步研究方向包括:将分析延展到带电(Reissner–Nordstrøm)与旋转(Kerr)黑洞,系统比较不同度规下的光子球与阴影半径;探索多光子球现象与非常规电磁耦合对强场透镜的影响;发展更高阶近似与统一符号的数值工具,以降低跨模型比对的系统误差。[^1][^9][^11]

---

## 附录A:Christoffel符号与曲率不变量(几何单位)

为便于查阅,补充 Christoffel 符号与曲率不变量的清单。

表A1:Christoffel符号(几何单位)

| 分量 | 值 |
|---|---|
| Γ^t_{tr} = Γ^t_{rt} | M/(r(r − 2M)) |
| Γ^r_{tt} | M(r − 2M)/r³ |
| Γ^r_{rr} | −M/(r(r − 2M)) |
| Γ^r_{θθ} | −(r − 2M) |
| Γ^r_{φφ} | −(r − 2M) sin²θ |
| Γ^θ_{rθ} = Γ^θ_{θr} | 1/r |
| Γ^θ_{φφ} | − sinθ cosθ |
| Γ^φ_{rφ} = Γ^φ_{φr} | 1/r |
| Γ^φ_{θφ} = Γ^φ_{φθ} | cotθ |

[^1]

表A2:曲率不变量与分量示例

| 不变量/分量 | 表达式 | 说明 |
|---|---|---|
| Kretschmann K | 12 r_s² / r⁶ | r → 0 发散 |
| R^r̂_t̂r̂t̂ | −r_s / r³ | 径向时间曲率 |
| R^θ̂_φ̂θ̂φ̂ | −r_s / r³ | 角向曲率 |
| R^θ̂_t̂θ̂t̂ = R^φ̂_t̂φ̂t̂ | r_s / (2r³) | 混合项 |
| R^r̂_θ̂r̂θ̂ = R^r̂_φ̂r̂φ̂ | r_s / (2r³) | 混合项 |

[^2]

---

## 附录B:径向自由落体与时间坐标显式解

在类时、径向、无角动量(E = mc², h = 0)的条件下,径向自由落体的坐标时 t(τ) 与固有时 τ 的显式积分如下(几何单位恢复 c 与 r_s):

τ = ± (2/3) (r_s/c) (r/r_s)^{3/2},  
t = const ± (r_s/c) [ (2/3)(r/r_s)^{3/2} + 2√(r/r_s) + ln( (√(r/r_s) − 1) / (√(r/r_s) + 1) ) ]。

前式显示固有时随 r^{3/2} 变化,意味着自由落体在有限固有时内穿越事件视界;后式的坐标时在 r → r_s⁺ 时呈对数发散,反映 Schwarzschild 坐标在视界处的坐标奇异性。对照可见:以仿射参数 λ 参数化的径向零测地线 r = c₁ λ + c₂ 避免此发散,强调仿射参数化在数值与解析中的重要性。[^7]

---

## 参考文献

[^1]: Sean Carroll. Spacetime and Geometry(Chapter 7: The Schwarzschild Solution and Black Holes). https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll7.html  
[^2]: Schwarzschild metric - Wikipedia. https://en.wikipedia.org/wiki/Schwarzschild_metric  
[^3]: The Schwarzschild Metric - UCSD PHYS 110B notes. https://hepweb.ucsd.edu/ph110b/110b_notes/node75.html  
[^4]: Schwarzschild Geometry - JILA. https://jila.colorado.edu/~ajsh/bh/schwp.html  
[^5]: 6.02: The Schwarzschild Metric (Part 1) - Physics LibreTexts. https://phys.libretexts.org/Bookshelves/Relativity/General_Relativity_(Crowell)/06%3A_Vacuum_Solutions/6.02%3A_The_Schwarzschild_Metric_(Part_1)  
[^6]: David Tong. General Relativity(Lecture Notes). https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S1.html  
[^7]: Schwarzschild geodesics - Wikipedia. https://en.wikipedia.org/wiki/Schwarzschild_geodesics  
[^8]: Photon sphere - Wikipedia. https://en.wikipedia.org/wiki/Photon_sphere  
[^9]: Accurate analytic formula for light bending in Schwarzschild metric(A&A, 2020). https://www.aanda.org/articles/aa/full_html/2020/08/aa37471-20/aa37471-20.html  
[^10]: Divergent reflections around the photon sphere of a black hole(Scientific Reports, 2021). https://www.nature.com/articles/s41598-021-93595-w  
[^11]: Gravitational lensing by black holes with multiple photon spheres(Physical Review D). https://link.aps.org/doi/10.1103/PhysRevD.105.124064  
[^12]: Analytical description for light propagation with the source inside the photon sphere(European Physical Journal C, 2025). https://ui.adsabs.harvard.edu/abs/2025EPJC...85..794G/abstract  
[^13]: Gravitational lensing and shadow around a non-minimally coupled black hole(European Physical Journal C, 2025). https://link.springer.com/article/10.1140/epjc/s10052-025-14793-8  
[^14]: Black Holes and Tidal Forces - NASA Space Math. https://spacemath.gsfc.nasa.gov/stars/4Page33.pdf  
[^15]: Black Holes - HyperPhysics. http://hyperphysics.phy-astr.gsu.edu/hbase/Astro/blkhol.html

---

## 信息说明与未覆盖议题

- 视界附近潮汐力的定量数值演示与单位换算示例(不同质量黑洞)未系统覆盖,若需,请提供质量范围与场景设定。  
- 坐标变换(Eddington–Finkelstein、Kruskal–Szekeres)消除 r = r_s 坐标奇点的完整推导未包含。  
- 零测地线数值求解的稳定算法与误差控制策略未展开,建议结合高阶辛积分器与自适应步长。  
- 强场极限下引力透镜的完整高阶表达式与多圈绕转公式(阴影半径、放大率、发散行为)未系统汇总。  
- 与Reissner–Nordstrøm/Kerr解的系统性对比未在主线展开,本文聚焦施瓦西基准模型。  
- 观测数据(太阳系内光偏折、EHT阴影)与误差棒未包含,建议结合权威数据源进行模型–观测拟合。  

上述议题可根据需要追加材料与推导。