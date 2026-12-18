# 📐 UNIT 3: Trigonometric and Polar Functions

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories

> **Multiple-choice weighting**　30%–35%  
> **Suggested class periods**　35–50  
> **Core topics**　Trigonometric and polar functions (3.1–3.15, 15 topics)

---

## 🔹 TOPIC 3.1 — Periodic Phenomena

### 3.1.1 Core Concept

A **periodic function** repeats its output values over equal-length input intervals. If there exists a smallest positive number $k$ such that for all $x$:

$$
f(x + k) = f(x)
$$

then $k$ is the **minimum positive period**.

<a id="fix-3-01"></a>

**Key properties:**
- All features of a periodic function (intervals of increase/decrease, concavity, rate of change) repeat exactly in each period.
- Knowing the graph over one full period allows you to draw the entire graph via translations.
- For a sinusoidal model with one peak per cycle, consecutive peaks give the period. If a cycle contains several peaks, check that heights, troughs and direction repeat after the proposed shift. If high and low peaks alternate every 3 hours and the full pattern repeats every 6 hours, the period is 6 hours.

### 3.1.2 Example

> **Example 1:** Tide data shows high tide at $t=0$ and the next high tide at $t=12$ hours. Estimate the period.

$$
\text{Period} = 12 \text{ hours}
$$

---

## 🔹 TOPIC 3.2 — Sine, Cosine, and Tangent

### 3.2.1 Unit Circle Definition

For an angle $\theta$ in standard position:
- **Vertex** at the origin
- **Initial side** along the positive $x$-axis
- **Terminal ray** is the other side

> **Positive angle** = counterclockwise rotation; **Negative angle** = clockwise rotation.

Angles that are coterminal differ by integer multiples of $2\pi$, with $k \in \mathbb{Z}$:

$$
\theta + 2\pi k \quad (k \in \mathbb{Z})
$$

**Radian measure:** angle (radians) = arc length / radius. On the unit circle (radius $=1$), radians = arc length.

### 3.2.2 Trigonometric Definitions

For the intersection point $P$ on the unit circle:

$$
\sin\theta = y\text{-coordinate of } P
$$

$$
\cos\theta = x\text{-coordinate of } P
$$

$$
\tan\theta = \frac{\sin\theta}{\cos\theta} = \text{slope of terminal ray (when } \cos\theta \neq 0\text{)}
$$

### 3.2.3 Example

> **Example 2:** Find $\sin\frac{\pi}{6}$, $\cos\frac{\pi}{6}$, and $\tan\frac{\pi}{6}$.

On the unit circle, $\theta = \frac{\pi}{6}$ corresponds to $P\left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$

$$
\sin\frac{\pi}{6} = \frac{1}{2},\quad \cos\frac{\pi}{6} = \frac{\sqrt{3}}{2},\quad \tan\frac{\pi}{6} = \frac{1/2}{\sqrt{3}/2} = \frac{1}{\sqrt{3}} = \frac{\sqrt{3}}{3}
$$

---

## 🔹 TOPIC 3.3 — Sine and Cosine Function Values

### 3.3.1 Coordinates on a Circle

<a id="fix-3-02"></a>

For a circle of radius $r>0$ centered at the origin, the terminal ray of the standard-position angle $\theta$ meets the circle at

$$
P = (r\cos\theta,\; r\sin\theta)
$$

For a circle centered at $(h,k)$, measure the angle from the positive horizontal direction at the center. The point becomes $(h+r\cos\theta,k+r\sin\theta)$.

### 3.3.2 Exact Values for Special Angles

Use the isosceles right triangle ($45^\circ = \frac{\pi}{4}$) and the equilateral triangle ($30^\circ = \frac{\pi}{6}$, $60^\circ = \frac{\pi}{3}$), together with quadrant signs.

| $\theta$ | $\sin\theta$ | $\cos\theta$ | $\tan\theta$ |
|:--------:|:------------:|:------------:|:------------:|
| $0$ | $0$ | $1$ | $0$ |
| $\frac{\pi}{6}$ | $\frac{1}{2}$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{3}}{3}$ |
| $\frac{\pi}{4}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{2}}{2}$ | $1$ |
| $\frac{\pi}{3}$ | $\frac{\sqrt{3}}{2}$ | $\frac{1}{2}$ | $\sqrt{3}$ |
| $\frac{\pi}{2}$ | $1$ | $0$ | undefined (vertical asymptote) |

> **Example 3:** Find $\sin\frac{5\pi}{4}$.

$\frac{5\pi}{4}$ has its terminal side in the third quadrant, reference angle $\frac{\pi}{4}$. In QIII, $\sin$ is negative.

$$
\sin\frac{5\pi}{4} = -\sin\frac{\pi}{4} = -\frac{\sqrt{2}}{2}
$$

---

## 🔹 TOPIC 3.4 — Sine and Cosine Function Graphs

### 3.4.1 Sine function $f(\theta) = \sin\theta$

- **Domain:** $\mathbb{R}$ (all real numbers)
- **Range:** $[-1, 1]$
- Gives the $y$-coordinate (vertical displacement) of point $P$ on the unit circle
- As $\theta$ increases, $\sin\theta$ oscillates between $-1$ and $1$

### 3.4.2 Cosine function $g(\theta) = \cos\theta$

- **Domain:** $\mathbb{R}$ (all real numbers)
- **Range:** $[-1, 1]$
- Gives the $x$-coordinate (horizontal displacement) of point $P$ on the unit circle
- As $\theta$ increases, $\cos\theta$ oscillates between $-1$ and $1$

### 3.4.3 Graph Symmetry

- $y = \sin\theta$: **odd function**, symmetric about the origin ($\sin(-\theta) = -\sin\theta$)
- $y = \cos\theta$: **even function**, symmetric about the $y$-axis ($\cos(-\theta) = \cos\theta$)
- Both have period $2\pi$

<a id="fix-3-03"></a>

### 3.4.4 Build the curves from the unit circle

Move counterclockwise around the unit circle. Record $P=(x,y)$ at each quarter turn. On a new graph put angle $\theta$ on the horizontal axis. Plot the vertical coordinate for sine and the horizontal coordinate for cosine.

| $\theta$ | 0 | $\pi/2$ | $\pi$ | $3\pi/2$ | $2\pi$ |
|---|---:|---:|---:|---:|---:|
| $y=\sin\theta$ | 0 | 1 | 0 | −1 | 0 |
| $x=\cos\theta$ | 1 | 0 | −1 | 0 | 1 |

![Unit circle with the matching sine curve in solid blue and cosine curve dashed](figures/unit-circle.svg)

Connect the five points smoothly for each curve and repeat by translating $2\pi$. At $\theta=\pi/2$, sine reaches its maximum and cosine crosses zero downward.

---

## 🔹 TOPIC 3.5 — Sinusoidal Functions

### 3.5.1 Definition

A **sinusoidal function** is any function obtained by applying additive and multiplicative transformations to $f(\theta) = \sin\theta$. Both sine and cosine are sinusoidal, and they can be converted via a phase shift:

$$
\cos\theta = \sin\left(\theta + \frac{\pi}{2}\right)
$$

### 3.5.2 Key Features

**Period** and **frequency** are reciprocals:

$$
\text{Period} = 2\pi,\qquad \text{Frequency} = \frac{1}{2\pi}
$$

**Amplitude** is half the difference between maximum and minimum:

$$
\text{Amplitude} = \frac{\text{max} - \text{min}}{2}
$$

For $f(\theta) = \sin\theta$ and $g(\theta) = \cos\theta$, amplitude $=1$.

**Midline** is the average of maximum and minimum:

$$
\text{Midline: } y = \frac{\text{max} + \text{min}}{2}
$$

For $y = \sin\theta$ and $y = \cos\theta$, midline is $y = 0$.

**Symmetry:**
- $y = \sin\theta$: **odd** ($\sin(-\theta) = -\sin\theta$)
- $y = \cos\theta$: **even** ($\cos(-\theta) = \cos\theta$)

---

## 🔹 TOPIC 3.6 — Sinusoidal Function Transformations

### 3.6.1 General Form (Standard Notation)

The most common standard form is:

$$
f(\theta) = a\sin(b\theta - c) + d
$$

$$
g(\theta) = a\cos(b\theta - c) + d
$$

where $a, b, c, d$ are real numbers, $a \neq 0$, $b \neq 0$.

### 3.6.2 Role of Each Parameter

<a id="fix-3-04"></a>

| Parameter | Transformation | Effect |
|:---------:|:--------------|:-------|
| $a$ | Vertical scaling | Amplitude $\lvert a\rvert$. For $a<0$, reflect across the horizontal axis before the vertical shift. |
| $b$ | Horizontal scaling | Period $\dfrac{2\pi}{\lvert b\rvert}$ |
| $c$ | Horizontal shift | **Phase shift** $= \dfrac{c}{b}$ (right if $\dfrac{c}{b} > 0$) |
| $d$ | Vertical shift | **Midline** $y = d$ |

### 3.6.3 Complete Formula Summary

$$
\text{Amplitude} = |a|,\quad \text{Period} = \frac{2\pi}{|b|},\quad \text{Phase shift} = \frac{c}{b},\quad \text{Midline: } y = d
$$

> **Note:** If you encounter the form $f(\theta) = a\sin\bigl(b(\theta + c)\bigr) + d$, then the phase shift is $-c$ (so when $c>0$ the graph shifts left by $c$ units). This document uses $f(\theta) = a\sin(b\theta - c) + d$, which makes the phase shift directly $c/b$ and is easier to interpret.

### 3.6.4 Example

> **Example 4:** Find the amplitude, period, phase shift, and midline of $f(x) = 3\sin(2x - \pi) + 1$.

$$
a = 3,\; b = 2,\; c = \pi,\; d = 1
$$

$$
\text{Amplitude} = |3| = 3,\quad \text{Period} = \frac{2\pi}{2} = \pi,\quad \text{Phase shift} = \frac{\pi}{2} \text{ (right)},\quad \text{Midline: } y = 1
$$

---

## 🔹 TOPIC 3.7 — Sinusoidal Function Context and Data Modeling

### 3.7.1 Modeling Steps

1. **Determine the period:** horizontal distance between consecutive maxima (or minima)
2. **Compute amplitude and vertical shift:**

   $$
   \text{Amplitude} = \frac{\text{max} - \text{min}}{2},\qquad \text{Vertical shift} = \frac{\text{max} + \text{min}}{2}
   $$

3. **Find the phase shift:** compare actual data points to a standard sine/cosine curve
4. **Choose a method.** Use sinusoidal regression when calculators are permitted. On FRQ 3, work without a calculator and determine the parameters from the context and graph.
5. **Predict:** interpolate and extrapolate only within the context-appropriate domain

<a id="fix-3-05"></a>

### 3.7.2 No-calculator practice with an unscaled graph

> **Example 5.** The temperature has a 12-month cycle. It reaches a minimum of 10°C in January and a maximum of 30°C in July. Let $t=0$ in January. Find the coordinates of F, G, J, K and P. Model the temperature as $T(t)=a\sin(b(t+c))+d$ and describe the change from F to G.

![Five quarter-cycle points, the temperature midline, and the highlighted interval from F to G](figures/temperature.svg)

**Find the five points.** F is the January minimum. Adjacent marks are a quarter period apart, or $12/4=3$ months. The midline is $(30+10)/2=20$ and the amplitude is $(30-10)/2=10$. G and K lie on the midline. J is the maximum.

| Point | F | G | J | K | P |
|---|---:|---:|---:|---:|---:|
| $t$ (months) | 0 | 3 | 6 | 9 | 12 |
| $T(t)$ (°C) | 10 | 20 | 30 | 20 | 10 |

**Use the required sine form.** The period gives $b=2\pi/12=\pi/6$. G is the rising midline crossing, so set the sine argument to 0 there.

$$
T(t)=10\sin\left(\frac{\pi}{6}(t-3)\right)+20.
$$

In the form $a\sin(b(t+c))+d$, the parameters are $(a,b,c,d)=(10,\pi/6,-3,20)$. The function starts at 10 and then rises.

The July maximum gives the equivalent form $T(t)=10\cos(\pi(t-6)/6)+20$.

<a id="fix-3-06"></a>

**Make four separate judgments.** Between F and G, $0<t<3$, the temperature is positive and increasing. The graph is concave up and the rate of change increases. A temperature below the midline of 20°C can still be positive. Compare [2025 Q3](https://apcentral.collegeboard.org/media/pdf/ap25-frq-precalculus.pdf), where the displacement is negative and decreasing while its rate of change increases.

---

## 🔹 TOPIC 3.8 — The Tangent Function

### 3.8.1 Definition

$\tan\theta$ represents the slope of the terminal ray:

$$
\tan\theta = \frac{\sin\theta}{\cos\theta},\quad \cos\theta \neq 0
$$

### 3.8.2 Key Features

- **Period:** $\pi$ (slope repeats every half-circle)
- **Vertical asymptotes:** where $\cos\theta = 0$, i.e., $\theta = \frac{\pi}{2} + k\pi,\; k\in\mathbb{Z}$
- Between consecutive asymptotes: $\tan$ increases from $-\infty$ to $+\infty$, the graph changes from concave down to concave up
- **Domain:** $\theta \neq \frac{\pi}{2} + k\pi,\; k\in\mathbb{Z}$

### 3.8.3 Transformed Form

$$
f(\theta) = a\tan(b\theta - c) + d
$$

<a id="fix-3-07"></a>

- Assume $ab\ne0$. The vertical scale factor is $\lvert a\rvert$, and $a<0$ reflects the graph across the horizontal axis. If $b<0$, the argument decreases as the input increases. Including the outer multiplier $a$, each continuous branch increases when $ab>0$ and decreases when $ab<0$.
- **Period** $= \dfrac{\pi}{|b|}$
- **Phase shift** $= \dfrac{c}{b}$
- Vertical shift $d$ (the inflection line becomes $y = d$)

**Check.** $-\tan(-\theta)=\tan\theta$. The two reflections cancel, so each continuous branch increases. Solve $b\theta-c=\pi/2+k\pi$ for the asymptotes separating the branches.

---

## 🔹 TOPIC 3.9 — Inverse Trigonometric Functions

### 3.9.1 Definition

Inverse trigonometric functions swap the input and output of the corresponding trig functions:
- **Input:** a number (from the range of the original trig function)
- **Output:** an angle

### 3.9.2 Common Notation

$$
\arcsin x = \sin^{-1} x,\quad \arccos x = \cos^{-1} x,\quad \arctan x = \tan^{-1} x
$$

### 3.9.3 Domain Restrictions (to make them invertible)

| Function | Domain (input) | Range (output) |
|:--------:|:--------------:|:---------------:|
| $\sin^{-1} x$ | $[-1, 1]$ | $\left[-\dfrac{\pi}{2},\; \dfrac{\pi}{2}\right]$ |
| $\cos^{-1} x$ | $[-1, 1]$ | $[0,\; \pi]$ |
| $\tan^{-1} x$ | $\mathbb{R}$ | $\left(-\dfrac{\pi}{2},\; \dfrac{\pi}{2}\right)$ |

> **Note:** $\arctan x$ has **horizontal asymptotes** $y = \dfrac{\pi}{2}$ and $y = -\dfrac{\pi}{2}$: as $x \to +\infty$, $\arctan x \to \dfrac{\pi}{2}$; as $x \to -\infty$, $\arctan x \to -\dfrac{\pi}{2}$.

### 3.9.4 Example

> **Example 6:** Find $\sin^{-1}\left(\frac{1}{2}\right)$.

Because $\sin\frac{\pi}{6} = \frac{1}{2}$ and $\frac{\pi}{6} \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$:

$$
\sin^{-1}\left(\frac{1}{2}\right) = \frac{\pi}{6}
$$

<a id="fix-3-08"></a>

### 3.9.5 Graph the inverse sine

1. Keep the portion of the sine graph with inputs in $[-\pi/2,\pi/2]$. It increases strictly, so each output has a unique input.
2. Swap the coordinates of $(0,0)$, $(\pi/6,1/2)$ and $(\pi/2,1)$ to obtain $(0,0)$, $(1/2,\pi/6)$ and $(1,\pi/2)$.
3. Reflect the entire restricted curve across $y=x$ to obtain $y=\arcsin x$.

![Restricted sine and its reflection in y=x with a pair of reversed coordinates](figures/inverse-sine.svg)

Although $\sin(5\pi/6)=1/2$, $\arcsin(\sin(5\pi/6))=\pi/6$. Only $\pi/6$ lies in the principal range of inverse sine.

---

## 🔹 TOPIC 3.10 — Trigonometric Equations and Inequalities

### 3.10.1 Solving Trigonometric Equations

1. Use inverse trig functions to find a **principal solution**
2. Because trig functions are **periodic**, there are usually infinitely many solutions
3. If the problem restricts the domain (e.g., $[0, 2\pi)$), find all solutions within that interval
4. Remember that the inverse function gives only **one** value; you must find additional solutions using quadrant analysis

> **Example 7a:** Solve $\sin\theta = \frac{\sqrt{2}}{2}$ on $[0, 2\pi)$.

Principal solution: $\theta = \frac{\pi}{4}$. Since sine is also positive in QII, another solution is $\pi - \frac{\pi}{4} = \frac{3\pi}{4}$.

$$
\theta = \frac{\pi}{4},\; \frac{3\pi}{4}
$$

> **Example 7b:** Solve $\cos\theta = -\frac{1}{2}$ on $[0, 2\pi)$.

Principal value (from $\cos^{-1}$): $\frac{2\pi}{3}$. Cosine is also negative in QIII, so $2\pi - \frac{2\pi}{3} = \frac{4\pi}{3}$.

$$
\theta = \frac{2\pi}{3},\; \frac{4\pi}{3}
$$

<a id="fix-3-09"></a>

### 3.10.2 Find every solution for a multiple angle

In [2026 Q4C](https://apcentral.collegeboard.org/media/pdf/ap26-frq-precalculus.pdf), solve $\tan^2(3x)=1$ on $0\le x\le\pi/2$.

1. Set $u=3x$. Scale the interval to $0\le u\le3\pi/2$.
2. Solve $\tan u=\pm1$. The angles are $\pi/4,3\pi/4,5\pi/4$. Tangent is undefined at $\pi/2$ and $3\pi/2$.
3. Divide all three by 3 to obtain $x=\pi/12,\pi/4,5\pi/12$. Each yields 1 after squaring. The left endpoint gives zero and the right endpoint is undefined.

### 3.10.3 Solving Trigonometric Inequalities

Use the **unit circle** or **function graphs**.

> **Example 7c:** Solve $\sin\theta > \frac{1}{2}$ on $[0, 2\pi)$.

**Steps:**
1. Find equality solutions: $\sin\theta = \frac{1}{2}$ gives $\theta = \frac{\pi}{6}$ and $\frac{5\pi}{6}$.
2. On the unit circle, $\sin\theta > \frac{1}{2}$ corresponds to $y$-coordinate $> \frac{1}{2}$.
3. On $[0, 2\pi)$, the solution is $\left(\frac{\pi}{6},\; \frac{5\pi}{6}\right)$.
4. For all real numbers, add periodicity: $\left(\frac{\pi}{6} + 2\pi k,\; \frac{5\pi}{6} + 2\pi k\right),\; k \in \mathbb{Z}$.

> **Example 7d:** Solve $\cos\theta \le -\frac{1}{2}$ on $[0, 2\pi)$.

1. Equality: $\cos\theta = -\frac{1}{2}$ at $\theta = \frac{2\pi}{3}$ and $\frac{4\pi}{3}$.
2. $\cos\theta \le -\frac{1}{2}$ means $x$-coordinate $\le -\frac{1}{2}$.
3. Solution on $[0, 2\pi)$: $\left[\frac{2\pi}{3},\; \frac{4\pi}{3}\right]$.

### 3.10.4 Important Principles

- For inequalities, first find the solution set on one fundamental period (e.g., $[0, 2\pi)$ or $[0, \pi)$ for tangent), then extend using periodicity.
- For $\tan$ inequalities, work on $(-\pi/2, \pi/2)$ and then add $k\pi$.

<a id="fix-3-10"></a>

**An interval containing an asymptote.** Solve $\tan x>1$ on $[0,\pi)$. The first branch increases past 1 at $\pi/4$. On the second branch tangent is negative. The answer is $(\pi/4,\pi/2)$. The strict inequality excludes the left endpoint, and the function is undefined at the right endpoint.

---

## 🔹 TOPIC 3.11 — The Secant, Cosecant, and Cotangent Functions

### 3.11.1 Definitions

**Secant:**

$$
\sec\theta = \frac{1}{\cos\theta},\quad \cos\theta \neq 0
$$

**Cosecant:**

$$
\csc\theta = \frac{1}{\sin\theta},\quad \sin\theta \neq 0
$$

**Cotangent:**

<a id="fix-3-11"></a>

$$
\cot\theta=\frac{\cos\theta}{\sin\theta},\qquad \sin\theta\ne0.
$$

The alternative $1/\tan\theta$ also requires $\cos\theta\ne0$. For example, $\cot(\pi/2)=0$ even though $\tan(\pi/2)$ is undefined.

### 3.11.2 Key Features

| Function | Domain restrictions | Vertical asymptotes | Range | Period |
|:--------:|:-------------------:|:-------------------:|:-----:|:------:|
| $\sec\theta$ | $\cos\theta \neq 0$ | $\theta = \frac{\pi}{2} + k\pi$ | $(-\infty, -1] \cup [1, \infty)$ | $2\pi$ |
| $\csc\theta$ | $\sin\theta \neq 0$ | $\theta = k\pi$ | $(-\infty, -1] \cup [1, \infty)$ | $2\pi$ |
| $\cot\theta$ | $\sin\theta \neq 0$ | $\theta = k\pi$ | $\mathbb{R}$ (decreasing between asymptotes) | $\pi$ |

> **Note:** $\sec\theta$ and $\csc\theta$ never take values in $(-1, 1)$; their graphs are U-shaped curves obtained by taking reciprocals of the cosine and sine graphs.

---

## 🔹 TOPIC 3.12 — Equivalent Representations of Trigonometric Functions

### 3.12.1 Pythagorean Identities

From the unit circle (Pythagorean theorem):

$$
\sin^2\theta + \cos^2\theta = 1
$$

**Common variations:**

$$
\tan^2\theta + 1 = \sec^2\theta \quad\Longrightarrow\quad \tan^2\theta = \sec^2\theta - 1
$$

$$
\cot^2\theta + 1 = \csc^2\theta \quad\Longrightarrow\quad \cot^2\theta = \csc^2\theta - 1
$$

### 3.12.2 Sum Identities

**Sine sum:**

$$
\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta
$$

**Cosine sum:**

$$
\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta
$$

### 3.12.3 Difference Identities

$$
\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta
$$

$$
\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta
$$

### 3.12.4 Double-Angle Identities

Set $\alpha = \beta = \theta$:

$$
\sin(2\theta) = 2\sin\theta\cos\theta
$$

$$
\cos(2\theta) = \cos^2\theta - \sin^2\theta = 1 - 2\sin^2\theta = 2\cos^2\theta - 1
$$

### 3.12.5 Example

> **Example 8:** Use a sum identity to find $\sin\frac{7\pi}{12}$.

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

### 3.12.6 Solve an equation using an identity

Solve $\sin(2x)=\sin x$ on $[0,2\pi)$. Apply the double-angle identity and collect terms.

$$
2\sin x\cos x-\sin x=\sin x(2\cos x-1)=0.
$$

The first factor gives $0,\pi$. The second gives $\pi/3,5\pi/3$. Together the solutions are $0,\pi/3,\pi,5\pi/3$. Dividing by $\sin x$ at the start loses the solutions $0$ and $\pi$. The given interval excludes $2\pi$.

---

## 🔹 TOPIC 3.13 — Trigonometry and Polar Coordinates

### 3.13.1 Polar Coordinate System

<a id="fix-3-13"></a>

A polar point is written $(r,\theta)$. The angle determines a terminal ray. The **signed radial displacement** is $r$, and the distance from the origin is $\lvert r\rvert$.

- For $r>0$ move along the ray. For $r<0$ move $\lvert r\rvert$ units along the opposite ray. For $r=0$ the point is the origin.
- $(r,\theta)$ and $(-r,\theta+\pi)$ represent the same point. For example, polar $(-2,0)$ and $(2,\pi)$ both give rectangular $(-2,0)$. Adding any integer multiple of $2\pi$ to the angle also preserves the point.

### 3.13.2 Conversion Between Polar and Rectangular Coordinates

**Polar → Rectangular:**

$$
\begin{cases}
x = r\cos\theta \\[4pt]
y = r\sin\theta
\end{cases}
$$

<a id="fix-3-14"></a>

**Rectangular to polar.** Choose a nonnegative radius. At the origin use $r=0$ with any angle. Away from the origin the following gives one representation.

$$
\begin{cases}
r = \sqrt{x^2 + y^2} \\[6pt]
\theta =
\begin{cases}
\arctan\dfrac{y}{x}, & x > 0 \\[8pt]
\arctan\dfrac{y}{x} + \pi, & x < 0 \\[8pt]
\dfrac{\pi}{2}, & x = 0,\; y > 0 \\[8pt]
-\dfrac{\pi}{2}\;\left(\text{or } \dfrac{3\pi}{2}\right), & x = 0,\; y < 0
\end{cases}
\end{cases}
$$

> Away from the origin, this choice of angle and $\operatorname{atan2}(y,x)$ can differ by an integer multiple of $2\pi$. For $(-1,-1)$, both $5\pi/4$ and $-3\pi/4$ work.

### 3.13.3 Complex Numbers in Polar Form

A nonzero complex number $a+bi$ has the following polar form. Zero has modulus zero and no distinguished argument.

$$
a + bi = r(\cos\theta + i\sin\theta),\quad \text{where } r = \sqrt{a^2 + b^2},\; \theta = \operatorname{atan2}(b, a)
$$

### 3.13.4 Example

> **Example 9:** Convert $(x, y) = (1, \sqrt{3})$ to polar coordinates.

$$
r = \sqrt{1^2 + (\sqrt{3})^2} = \sqrt{4} = 2
$$

$$
\theta = \arctan\frac{\sqrt{3}}{1} = \frac{\pi}{3}\quad (\text{since } x > 0)
$$

Polar coordinates: $\left(2,\; \dfrac{\pi}{3}\right)$.

---

## 🔹 TOPIC 3.14 — Polar Function Graphs

### 3.14.1 Polar Function $r = f(\theta)$

For the function $r=f(\theta)$, the input-output pair is $(\theta,r)$. The output is a signed radius. When plotting the point in the plane, use the polar coordinate order $(r,\theta)$.

### 3.14.2 Graph Features

<a id="fix-3-16"></a>

- Changing $\theta$ rotates the terminal ray. If the output changes from $-2$ to 2, the signed radius increases by 4, while the net change in distance is zero.
- Restricting the angle interval can select part of a curve or reduce retracing. For $r=1$, changing $[0,4\pi]$ to $[0,2\pi]$ still gives the whole circle.

### 3.14.3 Common Polar Curves

| Type | Example form | Graph description |
|:----:|:-------------|:------------------|
| **Circle** | $r=a$ with $a\ne0$ | Center at the origin, radius $\lvert a\rvert$ |
| **Cardioid** | $r=a(1\pm\sin\theta)$ or $r=a(1\pm\cos\theta)$ with $a\ne0$ | Look for the cusp where the radius vanishes |

<a id="fix-3-17"></a>

**Optional extension.** For a rose $r=a\sin(n\theta)$ or $a\cos(n\theta)$ with $a\ne0$ and positive integer $n$, odd $n$ gives $n$ petals and even $n$ gives $2n$. Start a sketch by locating zeros and checking the sign and size of the radius.

<a id="fix-3-18"></a>

**A fixed-angle relation.** The equation $\theta=\alpha$ assigns many radii to one angle, so it cannot be a single-valued function $r=f(\theta)$. All real $r$ trace a line through the origin. Restricting $r\ge0$ gives a ray.

<a id="fix-3-15"></a>

### 3.14.4 Trace a specified arc

Let $r=2\cos\theta$ with $0\le\theta\le\pi/2$.

| $\theta$ | $r$ | Rectangular $(x,y)$ |
|---|---:|---|
| 0 | 2 | $(2,0)$ |
| $\pi/4$ | $\sqrt2$ | $(1,1)$ |
| $\pi/2$ | 0 | $(0,0)$ |

From $r^2=2r\cos\theta$ we get $(x-1)^2+y^2=1$. Since $x=1+\cos(2\theta),y=\sin(2\theta)$, the angle $2\theta$ runs from 0 to $\pi$. Trace the upper semicircle from right to left.

![The solid upper semicircle is traced in the given interval. The dashed lower semicircle is excluded.](figures/polar-arc.svg)

---

## 🔹 TOPIC 3.15 — Rates of Change in Polar Functions

### 3.15.1 Analyzing Radius Change and Distance from the Origin

For $r = f(\theta)$:

| Sign of $f(\theta)$ | Monotonicity | Distance from origin |
|:-------------------:|:------------:|:--------------------:|
| $> 0$ | Increasing | **Increasing** |
| $< 0$ | Decreasing | **Increasing** |
| $> 0$ | Decreasing | **Decreasing** |
| $< 0$ | Increasing | **Decreasing** |

<a id="fix-3-19"></a>

A change in direction of $r$ locates a local extremum of the signed radius. To find the closest and farthest points, compare $\lvert r\rvert$ and include zeros and any endpoints in the domain. For $r=\theta$ on $[-1,1]$, the radius increases throughout, but $\lvert\theta\rvert$ decreases and then increases. The point is closest to the origin at $\theta=0$.

### 3.15.2 Average Rate of Change

The **average rate of change** of $r$ with respect to $\theta$ on $[\theta_1, \theta_2]$ is:

$$
\frac{\Delta r}{\Delta \theta} = \frac{f(\theta_2) - f(\theta_1)}{\theta_2 - \theta_1}
$$

- This measures average change in signed radius per radian. For distance, use $\Delta\lvert r\rvert/\Delta\theta$.
- Can be used to estimate values of $r$ within the interval.

### 3.15.3 Example

> **Example 10:** For the polar function $r = 2 + 3\sin\theta$, find the average rate of change of $r$ as $\theta$ goes from $0$ to $\dfrac{\pi}{2}$.

$$
f(0) = 2 + 3\sin(0) = 2,\qquad f\left(\frac{\pi}{2}\right) = 2 + 3\sin\left(\frac{\pi}{2}\right) = 2 + 3 = 5
$$

$$
\text{Average rate of change} = \frac{5 - 2}{\frac{\pi}{2} - 0} = \frac{3}{\frac{\pi}{2}} = \frac{6}{\pi} \approx 1.91
$$

Over this interval, the signed radius increases by about $1.91$ units per radian on average.

<a id="fix-3-20"></a>

**Estimate using the average rate.** Starting at $\theta=0$, use the secant line to estimate the radius at $\theta=\pi/4$.

$$
\widehat r=2+\frac6\pi\cdot\frac\pi4=3.5.
$$

The actual value is $r=2+3\sqrt2/2\approx4.121$. The graph of $r$ against $\theta$ is concave down over this interval, so the secant estimate is low.

---

## 📊 Unit 3 Quick Reference

### Basic Definitions

$$
\sin\theta = y,\quad \cos\theta = x,\quad \tan\theta = \frac{y}{x} = \frac{\sin\theta}{\cos\theta}
$$

### Sinusoidal Function (Standard Form)

$$
f(\theta) = a\sin(b\theta - c) + d \quad\text{or}\quad f(\theta) = a\cos(b\theta - c) + d
$$

$$
\text{Amplitude} = |a|,\quad \text{Period} = \frac{2\pi}{|b|},\quad \text{Phase shift} = \frac{c}{b},\quad \text{Midline } y = d
$$

### Tangent Function

$$
\tan\theta = \frac{\sin\theta}{\cos\theta},\quad \text{Period} = \pi
$$

$$
f(\theta) = a\tan(b\theta - c) + d,\quad \text{Period} = \frac{\pi}{|b|}
$$

### Reciprocal Trigonometric Functions

$$
\sec\theta = \frac{1}{\cos\theta},\quad \csc\theta = \frac{1}{\sin\theta},\quad \cot\theta = \frac{\cos\theta}{\sin\theta}
$$

### Pythagorean Identities

$$
\sin^2\theta + \cos^2\theta = 1,\quad \tan^2\theta + 1 = \sec^2\theta,\quad \cot^2\theta + 1 = \csc^2\theta
$$

### Sum / Difference / Double-Angle Identities

$$
\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta
$$

$$
\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta
$$

$$
\sin(2\theta) = 2\sin\theta\cos\theta,\quad \cos(2\theta) = \cos^2\theta - \sin^2\theta
$$

### Polar and rectangular coordinates

The inverse formula on the right chooses a nonnegative radius away from the origin. At the origin use $r=0$ and any angle.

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

### Average Rate of Change (Polar Function)

$$
\frac{\Delta r}{\Delta \theta} = \frac{f(\theta_2) - f(\theta_1)}{\theta_2 - \theta_1}
$$

---

<a id="fix-3-21"></a>

> **Exam scope.** Unit 3 accounts for 30%–35% of the multiple-choice section. Free-response Q3 covers periodic modeling, and Q4 can combine symbolic work from Units 2 and 3. Both are completed without a calculator.

> **Summary.** Unit 3 starts with **periodic phenomena**, introduces trigonometric functions through the **unit circle**, develops **sinusoidal transformations and modeling**, and then extends to **tangent**, **reciprocal trigonometric functions**, **trigonometric identities**, **inverse trigonometric functions**, and **trigonometric equations and inequalities**. It closes with the **polar coordinate system**.
