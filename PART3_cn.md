# 📐 UNIT 3: Trigonometric and Polar Functions

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories

> **选择题权重**　30%–35%  
> **建议课时**　35–50 课时  
> **核心主题**　三角函数与极坐标（3.1–3.15，共 15 个主题）

---

## 🔹 TOPIC 3.1 — Periodic Phenomena

### 3.1.1 核心概念

**周期函数（Periodic Function）** 是指输出值在等长输入区间上重复出现的函数。若存在最小正数 $k$ 使得对所有 $x$ 有：

$$
f(x + k) = f(x)
$$

则 $k$ 为最小正周期。

<a id="fix-3-01"></a>

**关键性质：**
- 周期函数在一个周期内的所有特征（增减区间、凹凸性、变化率）会在每个周期中完全重复。
- 只需知道一个完整周期的图像，即可通过平移画出整个函数图像。
- 对每周期只有一个峰的正弦模型，可以用相邻峰的横向间距估周期。一般波形若出现多个峰，应比较同一阶段的点，并检查平移后峰高、谷值、方向和整段形状是否重复。例如高峰和低峰每隔 3 小时交替出现，其他细节每 6 小时重复，则周期为 6 小时。

### 3.1.2 示例

> **例 1：** 某潮汐数据显示高潮在 $t=0$ 时出现，下一次高潮在 $t=12$ 小时后。估计周期。

$$
\text{周期} = 12 \text{ 小时}
$$

---

## 🔹 TOPIC 3.2 — Sine, Cosine, and Tangent

### 3.2.1 单位圆定义

在标准位置的角 $\theta$：
- **顶点**在原点
- **起始边**在正 $x$-轴上
- **终边**（terminal ray）为另一条射线

> **正角** = 逆时针旋转；**负角** = 顺时针旋转。

终边相同的角相差整数倍的 $2\pi$，即 $k \in \mathbb{Z}$：

$$
\theta + 2\pi k \quad (k \in \mathbb{Z})
$$

**弧度制：** 角的弧度 = 弧长 / 半径。对于单位圆（半径 $= 1$），弧度 = 弧长。

### 3.2.2 三角函数定义

对于单位圆上的交点 $P$：

$$
\sin\theta = y\text{-坐标 of } P
$$

$$
\cos\theta = x\text{-坐标 of } P
$$

$$
\tan\theta = \frac{\sin\theta}{\cos\theta} = \text{终边的斜率（当 } \cos\theta \neq 0 \text{ 时）}
$$

### 3.2.3 示例

> **例 2：** 求 $\theta = \frac{\pi}{6}$ 的正弦、余弦和正切值。

在单位圆上，$\theta = \frac{\pi}{6}$ 对应点 $P\left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$

$$
\sin\frac{\pi}{6} = \frac{1}{2}, \quad \cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}, \quad \tan\frac{\pi}{6} = \frac{1/2}{\sqrt{3}/2} = \frac{1}{\sqrt{3}} = \frac{\sqrt{3}}{3}
$$

---

## 🔹 TOPIC 3.3 — Sine and Cosine Function Values

### 3.3.1 圆上的坐标

<a id="fix-3-02"></a>

圆心在原点、半径为 $r>0$ 时，标准位置角 $\theta$ 的终边与圆相交于

$$
P = (r\cos\theta,\; r\sin\theta)
$$

若圆心为 $(h,k)$，从该圆心沿与正横轴成 $\theta$ 的方向量出半径，点的坐标为 $(h+r\cos\theta,k+r\sin\theta)$。

### 3.3.2 特殊角的精确值

利用等腰直角三角形（$45^\circ = \frac{\pi}{4}$）和等边三角形（$30^\circ = \frac{\pi}{6}$，$60^\circ = \frac{\pi}{3}$），结合象限符号可得精确值。

| $\theta$ | $\sin\theta$ | $\cos\theta$ | $\tan\theta$ |
|:--------:|:------------:|:------------:|:------------:|
| $0$ | $0$ | $1$ | $0$ |
| $\frac{\pi}{6}$ | $\frac{1}{2}$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{3}}{3}$ |
| $\frac{\pi}{4}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{2}}{2}$ | $1$ |
| $\frac{\pi}{3}$ | $\frac{\sqrt{3}}{2}$ | $\frac{1}{2}$ | $\sqrt{3}$ |
| $\frac{\pi}{2}$ | $1$ | $0$ | 无定义（垂直渐近线） |

> **例 3：** 求 $\sin\frac{5\pi}{4}$ 的值。

$\frac{5\pi}{4}$ 的终边在第三象限，参考角为 $\frac{\pi}{4}$。在第三象限 $\sin$ 为负：

$$
\sin\frac{5\pi}{4} = -\sin\frac{\pi}{4} = -\frac{\sqrt{2}}{2}
$$

---

## 🔹 TOPIC 3.4 — Sine and Cosine Function Graphs

### 3.4.1 正弦函数 $f(\theta) = \sin\theta$

- **定义域：** $\mathbb{R}$（全体实数）
- **值域：** $[-1, 1]$
- 给出单位圆上点 $P$ 的 $y$-坐标（垂直位移）
- 随 $\theta$ 增加，$\sin\theta$ 在 $-1$ 与 $1$ 之间振荡

### 3.4.2 余弦函数 $g(\theta) = \cos\theta$

- **定义域：** $\mathbb{R}$（全体实数）
- **值域：** $[-1, 1]$
- 给出单位圆上点 $P$ 的 $x$-坐标（水平位移）
- 随 $\theta$ 增加，$\cos\theta$ 在 $-1$ 与 $1$ 之间振荡

### 3.4.3 图像对称性

- $y = \sin\theta$：**奇函数**，图像关于原点对称（$\sin(-\theta) = -\sin\theta$）
- $y = \cos\theta$：**偶函数**，图像关于 $y$-轴对称（$\cos(-\theta) = \cos\theta$）
- 两者周期均为 $2\pi$

<a id="fix-3-03"></a>

### 3.4.4 从单位圆构造两条曲线

沿单位圆逆时针走一圈。每转四分之一圈，记录点 $P=(x,y)$ 的坐标。作图时把角 $\theta$ 放在横轴，依次用点的纵坐标画正弦、横坐标画余弦。

| $\theta$ | 0 | $\pi/2$ | $\pi$ | $3\pi/2$ | $2\pi$ |
|---|---:|---:|---:|---:|---:|
| $y=\sin\theta$ | 0 | 1 | 0 | −1 | 0 |
| $x=\cos\theta$ | 1 | 0 | −1 | 0 | 1 |

![左侧为单位圆，右侧为同一角度对应的正弦实线和余弦虚线](figures/unit-circle.svg)

用光滑曲线连接对应的五点，再平移 $2\pi$ 延续。检查 $\theta=\pi/2$ 处正弦达到最大值，余弦向下过零。

---

## 🔹 TOPIC 3.5 — Sinusoidal Functions

### 3.5.1 定义

**正弦型函数（Sinusoidal Function）** 是指通过加法和乘法变换从 $f(\theta) = \sin\theta$ 得到的任何函数。正弦和余弦都是正弦型函数，且二者可通过相位移动互相转化：

$$
\cos\theta = \sin\left(\theta + \frac{\pi}{2}\right)
$$

### 3.5.2 关键特征

**周期（Period）** 与 **频率（Frequency）** 互为倒数：

$$
\text{周期} = 2\pi, \quad \text{频率} = \frac{1}{2\pi}
$$

**振幅（Amplitude）** 是最大值与最小值之差的一半：

$$
\text{振幅} = \frac{\text{最大值} - \text{最小值}}{2}
$$

对 $f(\theta) = \sin\theta$ 和 $g(\theta) = \cos\theta$，振幅为 $1$。

**中线（Midline）** 是最大值与最小值的平均值：

$$
\text{中线： } y = \frac{\text{最大值} + \text{最小值}}{2}
$$

对 $y = \sin\theta$ 和 $y = \cos\theta$，中线为 $y = 0$。

**对称性：**
- $y = \sin\theta$：**奇函数**（原点对称，$\sin(-\theta) = -\sin\theta$）
- $y = \cos\theta$：**偶函数**（$y$-轴对称，$\cos(-\theta) = \cos\theta$）

---

## 🔹 TOPIC 3.6 — Sinusoidal Function Transformations

### 3.6.1 一般形式（标准写法）

正弦型函数最常用的标准形式为：

$$
f(\theta) = a\sin(b\theta - c) + d
$$

$$
g(\theta) = a\cos(b\theta - c) + d
$$

其中 $a, b, c, d$ 为实数，$a \neq 0$，$b \neq 0$。

### 3.6.2 各参数的作用

<a id="fix-3-04"></a>

| 参数 | 变换类型 | 效果 |
|:----:|:---------|:-----|
| $a$ | 垂直伸缩 | 振幅 $\lvert a\rvert$，若 $a<0$，先关于横轴反射，再作垂直平移 |
| $b$ | 水平伸缩 | 周期 $\dfrac{2\pi}{\lvert b\rvert}$ |
| $c$ | 水平平移 | **相位移动（phase shift）** $= \dfrac{c}{b}$（右移当 $\dfrac{c}{b} > 0$） |
| $d$ | 垂直平移 | **中线** $y = d$ |

### 3.6.3 完整公式

$$
\text{振幅} = |a|, \quad \text{周期} = \frac{2\pi}{|b|}, \quad \text{相位移动} = \frac{c}{b}, \quad \text{中线： } y = d
$$

> **注意：** 若使用另一种形式 $f(\theta) = a\sin\bigl(b(\theta + c)\bigr) + d$，则相位移动为 $-c$（即当 $c>0$ 时图像左移 $c$ 单位）。本讲义采用 $f(\theta) = a\sin(b\theta - c) + d$ 形式，使相位移动直接为 $c/b$，更便于理解。

### 3.6.4 示例

> **例 4：** 求函数 $f(x) = 3\sin(2x - \pi) + 1$ 的振幅、周期、相位移动和中线。

$$
a = 3,\quad b = 2,\quad c = \pi,\quad d = 1
$$

$$
\text{振幅} = |3| = 3,\quad \text{周期} = \frac{2\pi}{2} = \pi,\quad \text{相位移动} = \frac{c}{b} = \frac{\pi}{2}\text{（右移）},\quad \text{中线： } y = 1
$$

---

## 🔹 TOPIC 3.7 — Sinusoidal Function Context and Data Modeling

### 3.7.1 建模步骤

1. **确定周期：** 相邻最大值（或相邻最小值）之间的水平距离
2. **计算振幅和垂直位移：**

   $$
   \text{振幅} = \frac{\text{最大值} - \text{最小值}}{2}, \quad \text{垂直位移} = \frac{\text{最大值} + \text{最小值}}{2}
   $$

3. **确定相位移动：** 将实际数据点与标准正弦/余弦曲线进行比较
4. **选择工具**　允许计算器时可用正弦回归（sinusoidal regression）拟合数据。FRQ 第 3 题禁用计算器，应从给定情境和图形确定参数。
5. **预测：** 仅在情境定义域内进行内插和外推

<a id="fix-3-05"></a>

### 3.7.2 无计算器练习　从无刻度图还原模型

> **例 5**　某地气温以 12 个月为周期。1 月最低，为 10°C，7 月最高，为 30°C。令 1 月为 $t=0$。求图中 F、G、J、K、P 的坐标，按 $T(t)=a\sin(b(t+c))+d$ 建模，并描述从 F 到 G 的变化。

![温度曲线的五个四分之一周期点和中线，突出从 F 到 G 的区间](figures/temperature.svg)

**先找五点。** 最低点 F 对应 1 月。相邻标记间隔四分之一周期，即 $12/4=3$ 个月。中线高度为 $(30+10)/2=20$，振幅为 $(30-10)/2=10$。G 和 K 在中线上，J 在最高处。

| 点 | F | G | J | K | P |
|---|---:|---:|---:|---:|---:|
| $t$（月） | 0 | 3 | 6 | 9 | 12 |
| $T(t)$（°C） | 10 | 20 | 30 | 20 | 10 |

**改写为指定正弦式。** 由周期得 $b=2\pi/12=\pi/6$。G 是向上穿过中线的点，正弦的相位在此可以取 0。于是

$$
T(t)=10\sin\left(\frac{\pi}{6}(t-3)\right)+20.
$$

若题式为 $a\sin(b(t+c))+d$，则 $(a,b,c,d)=(10,\pi/6,-3,20)$。代入 $t=0$ 得 10，接下来上升，符合题意。以 7 月的最高点为参照，也可写成 $T(t)=10\cos(\pi(t-6)/6)+20$。

<a id="fix-3-06"></a>

**分开写四个判断。** 在 F 到 G 的开区间 $0<t<3$，温度为正且递增，图像上凹，升温速率递增。温度低于中线 20°C，不代表温度为负。对照 [2025 Q3](https://apcentral.collegeboard.org/media/pdf/ap25-frq-precalculus.pdf)，琴弦位移为负且递减时，变化率仍可递增。

---

## 🔹 TOPIC 3.8 — The Tangent Function

### 3.8.1 定义

正切函数 $f(\theta) = \tan\theta$ 表示终边的斜率：

$$
\tan\theta = \frac{\sin\theta}{\cos\theta}, \quad \cos\theta \neq 0
$$

### 3.8.2 关键特征

- **周期：** $\pi$（因为斜率每半圈重复一次）
- **垂直渐近线：** $\cos\theta = 0$，即 $\theta = \frac{\pi}{2} + k\pi,\; k\in\mathbb{Z}$
- 在相邻渐近线之间：$\tan$ 从 $-\infty$ 递增到 $+\infty$，图像从下凹（concave down）变为上凹（concave up）
- **定义域：** $\theta \neq \frac{\pi}{2} + k\pi,\; k\in\mathbb{Z}$

### 3.8.3 变换形式

$$
f(\theta) = a\tan(b\theta - c) + d
$$

<a id="fix-3-07"></a>

- 设 $ab\ne0$。垂直伸缩因子为 $\lvert a\rvert$，$a<0$ 时图像关于横轴反射。当 $b<0$ 时，内角随输入增加而减小。再考虑外层乘数 $a$，每个连续分支在 $ab>0$ 时递增、$ab<0$ 时递减。
- **周期** $= \dfrac{\pi}{|b|}$
- **相位移动** $= \dfrac{c}{b}$
- 垂直平移 $d$（拐点所在直线 $y = d$）

**自检**　$-\tan(-\theta)=\tan\theta$。两次反射抵消，因此各连续分支递增。令 $b\theta-c=\pi/2+k\pi$ 可找出分隔各支的渐近线。

---

## 🔹 TOPIC 3.9 — Inverse Trigonometric Functions

### 3.9.1 定义

反三角函数的输入和输出与相应三角函数互换：
- **输入：** 一个数值（原函数值域中的值）
- **输出：** 一个角度

### 3.9.2 常用记法

$$
\arcsin x = \sin^{-1} x,\quad \arccos x = \cos^{-1} x,\quad \arctan x = \tan^{-1} x
$$

### 3.9.3 定义域限制

由于三角函数是周期性的，必须限制定义域才能得到一一对应：

| 函数 | 输入定义域 | 输出值域 |
|:----:|:----------:|:--------:|
| $\sin^{-1} x$ | $[-1, 1]$ | $\left[-\dfrac{\pi}{2},\; \dfrac{\pi}{2}\right]$ |
| $\cos^{-1} x$ | $[-1, 1]$ | $[0,\; \pi]$ |
| $\tan^{-1} x$ | $\mathbb{R}$ | $\left(-\dfrac{\pi}{2},\; \dfrac{\pi}{2}\right)$ |

> **注意：** $\arctan x$ 的图像有**水平渐近线** $y = \dfrac{\pi}{2}$ 和 $y = -\dfrac{\pi}{2}$，表示当 $x \to +\infty$ 时 $\arctan x \to \dfrac{\pi}{2}$，$x \to -\infty$ 时 $\arctan x \to -\dfrac{\pi}{2}$。

### 3.9.4 示例

> **例 6：** 求 $\sin^{-1}\left(\frac{1}{2}\right)$。

因为 $\sin\frac{\pi}{6} = \frac{1}{2}$ 且 $\frac{\pi}{6} \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$：

$$
\sin^{-1}\left(\frac{1}{2}\right) = \frac{\pi}{6}
$$

<a id="fix-3-08"></a>

### 3.9.5 画出反正弦图像

1. 只保留正弦图像的 $[-\pi/2,\pi/2]$ 部分。图像在这段严格递增，每个输出只对应一个输入。
2. 将点 $(0,0)$、$(\pi/6,1/2)$、$(\pi/2,1)$ 的横纵坐标互换，得到 $(0,0)$、$(1/2,\pi/6)$、$(1,\pi/2)$。
3. 把整段曲线关于 $y=x$ 反射，得到 $y=\arcsin x$。

![限制后的正弦与其关于 y=x 的反射，标出互换坐标的一对点](figures/inverse-sine.svg)

例如 $\sin(5\pi/6)=1/2$，但 $\arcsin(\sin(5\pi/6))=\pi/6$。只有 $\pi/6$ 落在反正弦的主值范围。

---

## 🔹 TOPIC 3.10 — Trigonometric Equations and Inequalities

### 3.10.1 求解三角方程

1. 使用反三角函数找到**基本解**（主值）
2. 由于三角函数是**周期性的**，通常有**无穷多解**
3. 若问题有定义域限制（如 $[0, 2\pi)$），需在范围内筛选所有解
4. 注意反函数只给出**一个主值**，需根据象限自行补充其他解

> **例 7a：** 在 $[0, 2\pi)$ 上解 $\sin\theta = \frac{\sqrt{2}}{2}$。

基本解：$\theta = \frac{\pi}{4}$。因 $\sin$ 在第二象限也为正，另一解为 $\pi - \frac{\pi}{4} = \frac{3\pi}{4}$。

$$
\theta = \frac{\pi}{4},\; \frac{3\pi}{4}
$$

> **例 7b：** 解 $\cos\theta = -\frac{1}{2}$，$\theta \in [0, 2\pi)$。

基本解（主值）：$\cos^{-1}\left(-\frac{1}{2}\right) = \frac{2\pi}{3}$。因 $\cos$ 在第三象限也为负，另一解为 $2\pi - \frac{2\pi}{3} = \frac{4\pi}{3}$。

$$
\theta = \frac{2\pi}{3},\; \frac{4\pi}{3}
$$

<a id="fix-3-09"></a>

### 3.10.2 复角方程的区间全解

以 [2026 Q4C](https://apcentral.collegeboard.org/media/pdf/ap26-frq-precalculus.pdf) 为例，在 $0\le x\le\pi/2$ 上解 $\tan^2(3x)=1$。

1. 令 $u=3x$，先把区间改为 $0\le u\le3\pi/2$。
2. 解 $\tan u=\pm1$。在上述范围内有 $u=\pi/4,3\pi/4,5\pi/4$。$u=\pi/2,3\pi/2$ 处正切无定义。
3. 全部除以 3，得 $x=\pi/12,\pi/4,5\pi/12$。逐一代回，平方后都得 1。左端点 0 不满足，右端点无定义。

### 3.10.3 求解三角不等式

利用**单位圆**或**函数图像**来解不等式：

> **例 7c：** 在 $[0, 2\pi)$ 上解 $\sin\theta > \frac{1}{2}$。

**步骤：**
1. 先找等号成立的点：$\sin\theta = \frac{1}{2}$ 的解为 $\theta = \frac{\pi}{6}$ 和 $\frac{5\pi}{6}$。
2. 在单位圆上，$\sin\theta > \frac{1}{2}$ 对应 $y$-坐标大于 $\frac{1}{2}$ 的弧段。
3. 在 $[0, 2\pi)$ 上，解为 $\left(\frac{\pi}{6},\; \frac{5\pi}{6}\right)$。
4. 若考虑所有实数，加上周期性：$\left(\frac{\pi}{6} + 2\pi k,\; \frac{5\pi}{6} + 2\pi k\right),\; k \in \mathbb{Z}$。

> **例 7d：** 在 $[0, 2\pi)$ 上解 $\cos\theta \le -\frac{1}{2}$。

1. 等号成立处：$\theta = \frac{2\pi}{3}$ 和 $\frac{4\pi}{3}$。
2. 在单位圆上，$\cos\theta \le -\frac{1}{2}$ 对应 $x$-坐标 $\le -\frac{1}{2}$ 的弧段。
3. 解为 $\left[\frac{2\pi}{3},\; \frac{4\pi}{3}\right]$。

### 3.10.4 重要原则

- 解不等式时，先在 $[0, 2\pi)$ 或 $[0, \pi)$（对 $\tan$）上找到区间，再结合周期性推广。
- 涉及 $\tan$ 的不等式时，在单个周期 $(-\pi/2, \pi/2)$ 上分析后再通过 $+\pi k$ 推广。

<a id="fix-3-10"></a>

**跨渐近线的例子。** 在 $[0,\pi)$ 上解 $\tan x>1$。在第一支，$\tan(\pi/4)=1$，其后递增至渐近线。第二支函数值为负。因此解为 $(\pi/4,\pi/2)$。左端因严格不等号排除，右端因函数无定义排除。

---

## 🔹 TOPIC 3.11 — The Secant, Cosecant, and Cotangent Functions

### 3.11.1 定义

**正割（Secant）：**

$$
\sec\theta = \frac{1}{\cos\theta},\quad \cos\theta \neq 0
$$

**余割（Cosecant）：**

$$
\csc\theta = \frac{1}{\sin\theta},\quad \sin\theta \neq 0
$$

**余切（Cotangent）：**

<a id="fix-3-11"></a>

$$
\cot\theta=\frac{\cos\theta}{\sin\theta},\qquad \sin\theta\ne0.
$$

只有当 $\cos\theta$ 也非零时，才能改写成 $1/\tan\theta$。例如 $\cot(\pi/2)=0$，而 $\tan(\pi/2)$ 无定义。

### 3.11.2 关键特征

| 函数 | 定义域限制 | 垂直渐近线 | 值域 | 周期 |
|:----:|:----------:|:----------:|:----:|:----:|
| $\sec\theta$ | $\cos\theta \neq 0$ | $\theta = \frac{\pi}{2} + k\pi$ | $(-\infty, -1] \cup [1, \infty)$ | $2\pi$ |
| $\csc\theta$ | $\sin\theta \neq 0$ | $\theta = k\pi$ | $(-\infty, -1] \cup [1, \infty)$ | $2\pi$ |
| $\cot\theta$ | $\sin\theta \neq 0$ | $\theta = k\pi$ | $\mathbb{R}$，相邻渐近线间**递减** | $\pi$ |

> **注意：** $\sec\theta$ 和 $\csc\theta$ 的图像永远不会取到 $(-1, 1)$ 之间的值，其图形是 $\cos$ 和 $\sin$ 图像取倒数后得到的 U 形曲线。

---

## 🔹 TOPIC 3.12 — Equivalent Representations of Trigonometric Functions

### 3.12.1 毕达哥拉斯恒等式（Pythagorean Identity）

由单位圆上的勾股定理：

$$
\sin^2\theta + \cos^2\theta = 1
$$

**常用变形：**

$$
\tan^2\theta + 1 = \sec^2\theta \quad\Longrightarrow\quad \tan^2\theta = \sec^2\theta - 1
$$

$$
\cot^2\theta + 1 = \csc^2\theta \quad\Longrightarrow\quad \cot^2\theta = \csc^2\theta - 1
$$

### 3.12.2 和角公式（Sum Identities）

**正弦和角公式：**

$$
\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta
$$

**余弦和角公式：**

$$
\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta
$$

### 3.12.3 差角公式（Difference Identities）

$$
\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta
$$

$$
\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta
$$

### 3.12.4 倍角公式（Double-Angle Identities）

令 $\alpha = \beta = \theta$：

$$
\sin(2\theta) = 2\sin\theta\cos\theta
$$

$$
\cos(2\theta) = \cos^2\theta - \sin^2\theta = 1 - 2\sin^2\theta = 2\cos^2\theta - 1
$$

### 3.12.5 示例

> **例 8：** 使用和角公式求 $\sin\frac{7\pi}{12}$。

$$
\frac{7\pi}{12} = \frac{\pi}{3} + \frac{\pi}{4}
$$

$$
\sin\frac{7\pi}{12} = \sin\left(\frac{\pi}{3} + \frac{\pi}{4}\right) = \sin\frac{\pi}{3}\cos\frac{\pi}{4} + \cos\frac{\pi}{3}\sin\frac{\pi}{4}
$$

$$
= \frac{\sqrt{3}}{2} \cdot \frac{\sqrt{2}}{2} + \frac{1}{2} \cdot \frac{\sqrt{2}}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}
$$

<a id="fix-3-12"></a>

### 3.12.6 用恒等式解方程

在 $[0,2\pi)$ 内解 $\sin(2x)=\sin x$。使用倍角公式并移项，得

$$
2\sin x\cos x-\sin x=\sin x(2\cos x-1)=0.
$$

$\sin x=0$ 给出 $0,\pi$。$\cos x=1/2$ 给出 $\pi/3,5\pi/3$。合并得到 $0,\pi/3,\pi,5\pi/3$。若一开始就除以 $\sin x$，会漏掉 $0,\pi$ 两个解，且 $2\pi$ 不在题给区间内。

---

## 🔹 TOPIC 3.13 — Trigonometry and Polar Coordinates

### 3.13.1 极坐标系

<a id="fix-3-13"></a>

极坐标点写成 $(r,\theta)$。角 $\theta$ 决定终边，$r$ 是**有符号径向位移**，到原点的距离为 $\lvert r\rvert$。

- $r>0$ 时沿终边走 $r$ 个单位。$r<0$ 时沿反向射线走 $\lvert r\rvert$ 个单位。$r=0$ 时点在原点。
- $(r,\theta)$ 与 $(-r,\theta+\pi)$ 表示同一点。例如极坐标 $(-2,0)$ 与 $(2,\pi)$ 都对应直角坐标 $(-2,0)$。角还可增加任意整数倍的 $2\pi$。

### 3.13.2 极坐标 ↔ 直角坐标 转换

**极坐标 → 直角坐标：**

$$
\begin{cases}
x = r\cos\theta \\[4pt]
y = r\sin\theta
\end{cases}
$$

<a id="fix-3-14"></a>

**直角坐标转为极坐标。** 先选非负半径。原点取 $r=0$，角可任取。对非原点，按下式确定一组表示。

$$
\begin{cases}
r = \sqrt{x^2 + y^2} \\[6pt]
\theta =
\begin{cases}
\arctan\dfrac{y}{x}, & x > 0 \\[8pt]
\arctan\dfrac{y}{x} + \pi, & x < 0 \\[8pt]
\dfrac{\pi}{2}, & x = 0,\; y > 0 \\[8pt]
-\dfrac{\pi}{2}\;\left(\text{或 } \dfrac{3\pi}{2}\right), & x = 0,\; y < 0
\end{cases}
\end{cases}
$$

> 对非原点，上式的选角与 $\operatorname{atan2}(y,x)$ 所给的角可相差 $2\pi$ 的整数倍。例如 $(-1,-1)$ 可取 $5\pi/4$ 或 $-3\pi/4$。

### 3.13.3 复数与极坐标

非零复数 $a+bi$ 可以写成下列极形式。复数 0 的模为 0，没有唯一的幅角。

$$
a + bi = r(\cos\theta + i\sin\theta),\quad \text{其中 } r = \sqrt{a^2 + b^2},\quad \theta = \operatorname{atan2}(b, a)
$$

### 3.13.4 示例

> **例 9：** 将 $(x, y) = (1, \sqrt{3})$ 转换为极坐标。

$$
r = \sqrt{1^2 + (\sqrt{3})^2} = \sqrt{4} = 2
$$

$$
\theta = \arctan\frac{\sqrt{3}}{1} = \frac{\pi}{3}\quad (\text{因 } x > 0)
$$

极坐标为 $\left(2,\; \dfrac{\pi}{3}\right)$。

---

## 🔹 TOPIC 3.14 — Polar Function Graphs

### 3.14.1 极函数 $r = f(\theta)$

作为函数，输入输出对写成 $(\theta,r)$。输入是角度，输出为有符号极径。把它画到平面上时，极坐标点按 $(r,\theta)$ 的约定书写。

### 3.14.2 图像特征

<a id="fix-3-16"></a>

- 改变 $\theta$ 会转动终边。输出从 $-2$ 变成 2 时，极径净增 4，到原点的距离净变化却是 0。
- 限制角域可以选取一段曲线，也可能只减少重复描绘。例如 $r=1$ 从 $[0,4\pi]$ 限制到 $[0,2\pi]$，仍画出整个圆。

### 3.14.3 常见极函数图形

| 类型 | 形式示例 | 图像特征 |
|:----:|:---------|:---------|
| **圆** | $r=a$，$a\ne0$ | 圆心在原点，半径为 $\lvert a\rvert$ |
| **心形线** | $r=a(1\pm\sin\theta)$ 或 $r=a(1\pm\cos\theta)$，$a\ne0$ | 观察极径为零时的尖点 |

<a id="fix-3-17"></a>

**选读**　玫瑰线 $r=a\sin(n\theta)$ 或 $a\cos(n\theta)$ 中，若 $a\ne0$ 且 $n$ 为正整数，奇数 $n$ 对应 $n$ 瓣，偶数 $n$ 对应 $2n$ 瓣。作图仍应先找零点，再按极径正负和大小描点。

<a id="fix-3-18"></a>

**固定角的极坐标关系。** $\theta=\alpha$ 允许同一个角对应多个 $r$，因此不能写成单值函数 $r=f(\theta)$。若 $r$ 可取任意实数，轨迹是过原点的直线。限制 $r\ge0$ 才得到射线。

<a id="fix-3-15"></a>

### 3.14.4 描出指定弧段

取 $r=2\cos\theta$，限制 $0\le\theta\le\pi/2$。

| $\theta$ | $r$ | 直角坐标 $(x,y)$ |
|---|---:|---|
| 0 | 2 | $(2,0)$ |
| $\pi/4$ | $\sqrt2$ | $(1,1)$ |
| $\pi/2$ | 0 | $(0,0)$ |

由 $r^2=2r\cos\theta$ 得 $(x-1)^2+y^2=1$。又有 $x=1+\cos(2\theta),y=\sin(2\theta)$，所以 $2\theta$ 从 0 走到 $\pi$，按箭头从右向左经过上半圆。

![实线为题给角区间画出的上半圆，虚线为未选取的下半圆](figures/polar-arc.svg)

---

## 🔹 TOPIC 3.15 — Rates of Change in Polar Functions

### 3.15.1 极径变化与到原点的距离

对于极函数 $r = f(\theta)$：

| $f(\theta)$ 符号 | 增减性 | 距离原点 |
|:---------------:|:------:|:--------:|
| $> 0$ | 递增 | **增加** |
| $< 0$ | 递减 | **增加** |
| $> 0$ | 递减 | **减少** |
| $< 0$ | 递增 | **减少** |

<a id="fix-3-19"></a>

极径 $r$ 由增转减或由减转增，可定位 $r$ 的局部极值。判断最近或最远时应比较 $\lvert r\rvert$，还要检查 $r=0$ 的点和包含在域内的端点。例如 $r=\theta$ 在 $[-1,1]$ 上一直递增，距离 $\lvert\theta\rvert$ 却先减后增，在 $\theta=0$ 时离原点最近。

### 3.15.2 平均变化率

$r$ 关于 $\theta$ 在区间 $[\theta_1, \theta_2]$ 上的**平均变化率**为：

$$
\frac{\Delta r}{\Delta \theta} = \frac{f(\theta_2) - f(\theta_1)}{\theta_2 - \theta_1}
$$

- 它表示每弧度有符号极径的平均变化量。距离的平均变化率则用 $\Delta\lvert r\rvert/\Delta\theta$。
- 可用于估计区间内函数的值

### 3.15.3 示例

> **例 10：** 对极函数 $r = 2 + 3\sin\theta$，求 $\theta$ 从 $0$ 到 $\dfrac{\pi}{2}$ 的平均变化率。

$$
f(0) = 2 + 3\sin(0) = 2,\quad f\left(\frac{\pi}{2}\right) = 2 + 3\sin\left(\frac{\pi}{2}\right) = 2 + 3 = 5
$$

$$
\text{平均变化率} = \frac{5 - 2}{\frac{\pi}{2} - 0} = \frac{3}{\frac{\pi}{2}} = \frac{6}{\pi} \approx 1.91
$$

在此区间内，极径每弧度平均增加约 $1.91$ 个单位。

<a id="fix-3-20"></a>

**利用平均率估值。** 从 $\theta=0$ 出发，用割线估算 $\theta=\pi/4$ 时的极径。

$$
\widehat r=2+\frac6\pi\cdot\frac\pi4=3.5.
$$

代回原式得 $r=2+3\sqrt2/2\approx4.121$。在这个区间内 $r$ 关于 $\theta$ 的图像下凹，故割线给出低估。

---

## 📊 Unit 3 核心公式速览

### 基本定义

$$
\sin\theta = y,\quad \cos\theta = x,\quad \tan\theta = \frac{y}{x} = \frac{\sin\theta}{\cos\theta}
$$

### 正弦型函数一般形式

$$
f(\theta) = a\sin(b\theta - c) + d \quad\text{或}\quad f(\theta) = a\cos(b\theta - c) + d
$$

$$
\text{振幅} = |a|,\quad \text{周期} = \frac{2\pi}{|b|},\quad \text{相位移动} = \frac{c}{b},\quad \text{中线 } y = d
$$

### 正切函数

$$
\tan\theta = \frac{\sin\theta}{\cos\theta},\quad \text{周期} = \pi
$$

$$
f(\theta) = a\tan(b\theta - c) + d,\quad \text{周期} = \frac{\pi}{|b|}
$$

### 倒数三角函数

$$
\sec\theta = \frac{1}{\cos\theta},\quad \csc\theta = \frac{1}{\sin\theta},\quad \cot\theta = \frac{\cos\theta}{\sin\theta}
$$

### 毕达哥拉斯恒等式

$$
\sin^2\theta + \cos^2\theta = 1,\quad \tan^2\theta + 1 = \sec^2\theta,\quad \cot^2\theta + 1 = \csc^2\theta
$$

### 和/差/倍角公式

$$
\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta
$$

$$
\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta
$$

$$
\sin(2\theta) = 2\sin\theta\cos\theta,\quad \cos(2\theta) = \cos^2\theta - \sin^2\theta
$$

### 极坐标与直角坐标

右侧反算式针对非原点并选取非负极径。原点取 $r=0$，角任意。

$$
\begin{cases}
x = r\cos\theta \\[2pt]
y = r\sin\theta
\end{cases}
\qquad
\begin{cases}
r = \sqrt{x^2 + y^2} \\[2pt]
\theta = \operatorname{atan2}(y, x)
\end{cases}
$$

### 平均变化率（极函数）

$$
\frac{\Delta r}{\Delta \theta} = \frac{f(\theta_2) - f(\theta_1)}{\theta_2 - \theta_1}
$$

---

<a id="fix-3-21"></a>

> **复习范围**　Unit 3 占 AP Precalculus 选择题的 30%–35%。自由作答部分，Q3 考周期建模，Q4 可能结合 Unit 2 和 Unit 3 的符号运算。两题均禁用计算器。

> **总结：** Unit 3 从**周期现象**出发，通过**单位圆**引入三角函数，深入探讨**正弦型函数**的变换与建模，再拓展到**正切函数**、**倒数三角函数**、**三角恒等式**、**反三角函数**与**三角方程（含不等式）**，最后走进**极坐标系**。
