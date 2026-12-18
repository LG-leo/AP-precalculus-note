# 📐 UNIT 1: Polynomial and Rational Functions

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories

> **Multiple-choice weighting**　30%–40%  
> **Suggested class periods**　30–40, Topics 1.1–1.14  
> **Core topics**　Polynomial and rational functions

---

<a id="fix-1-01"></a>

## 🔹 TOPIC 1.1 — Change in Tandem

### 1.1.1 What Is a Function?

A **function** is a mathematical relation that maps a set of input values to a set of output values such that **each input value maps to exactly one output value**.

$$
f:X\to Y,\qquad \operatorname{range}(f)=\{f(x):x\in X\}\subseteq Y
$$

- **Domain**: the set of all input values
- **Range**: the set of outputs actually attained; it can be smaller than the target set $Y$.
- **Independent variable**: the variable representing the input, usually written $x$
- **Dependent variable**: the variable representing the output, usually written $y$ or $f(x)$

> A function rule can be expressed in four ways:
> 1. **Analytical** — $f(x) = x^2 + 1$
> 2. **Graphical** — a curve in the coordinate plane
> 3. **Numerical** — pairs of values in a table
> 4. **Verbal** — "how distance changes over time"

### 1.1.2 Covariation

<a id="fix-1-02"></a>

Two quantities vary together according to a function rule. Even when the input changes, the output may stay the same. For $f(x)=x^2$, the **image** of the input $2$ is $4$, and the **preimage** of the output $4$ is the set $\{-2,2\}$.

**To decide whether two functions are equal**, first compare their domains, then check whether every input gives the same output. For example, $\frac{x^2-1}{x-1}$ and $x+1$ take the same value whenever $x\ne1$. The first expression is undefined at $1$, so with their natural domains they are two different functions.

### 1.1.3 Increasing and Decreasing

**Increasing function**: on an interval of the domain, the output always increases as the input increases.

$$
\text{For all } a, b \text{ in the interval, if } a < b, \text{ then } f(a) < f(b).
$$

**Decreasing function**: on an interval of the domain, the output always decreases as the input increases.

$$
\text{For all } a, b \text{ in the interval, if } a < b, \text{ then } f(a) > f(b).
$$

### 1.1.4 Features of a Graph

**Concavity**:
- **Concave up**: an interval on which the rate of change is increasing
- **Concave down**: an interval on which the rate of change is decreasing

**Zeros**: when the output is $0$, the graph meets the $x$-axis, and the corresponding input is called a zero of the function:

$$
f(x) = 0 \;\Longrightarrow\; x \text{ is a zero of } f
$$

### 1.1.5 Examples

<a id="fix-1-04"></a>

> **Example 1.** Given the function $f(x) = x^2 - 4$, is the function increasing or decreasing on the interval $[-3, 0]$?
>
> **Solution** Take any $-3\le u<v\le0$. Then $v-u>0$ and $u+v<0$. Since $f(v)-f(u)=(v-u)(u+v)<0$, the function is strictly decreasing on the entire interval.
>
> Comparing the endpoints alone is not enough. On $[-2,1]$, the endpoint values of $x^2$ drop from 4 to 1, yet the graph first falls and then rises.

<a id="fix-1-05"></a>

> **Example 2.** Can the table below alone establish that the function is increasing on the entire interval $[1,5]$?
>
> | $x$ | 1 | 2 | 3 | 4 | 5 |
> |:---:|:---:|:---:|:---:|:---:|:---:|
> | $f(x)$ | 3 | 7 | 12 | 18 | 25 |
>
> **Solution** We can only say that the five sampled values increase in order. If $(1.5,2)$ is inserted into the original table and the points are joined in order by line segments, the curve first drops from $(1,3)$ to $(1.5,2)$ and still passes through every original data point. The table does not guarantee that the function increases between the sample points.

<a id="fix-1-03"></a>

### 1.1.6 Sketching a Graph from a Description

**Task** A tank initially holds 2 L of water. For the first 3 minutes, water flows in at 2 L per minute; the pump then stops for 2 minutes; finally, the tank drains at an increasing rate for 3 minutes until it is empty. Use time $t$ on the horizontal axis and volume $V$ on the vertical axis.

First mark $(0,2),(3,8),(5,8),(8,0)$. For constant-rate filling, draw a line segment of slope 2; for the pause, draw a horizontal segment; while draining, the slope becomes increasingly negative, so draw a decreasing, concave-down curve. The final segment can be drawn in several ways; one of them is shown below.

![Water volume rises at a constant rate, stays level, then falls at an increasing rate](figures/tank.svg)

---

## 🔹 TOPIC 1.2 — Rates of Change

### 1.2.1 Average Rate of Change

The **average rate of change** of a function on the interval $[a, b]$ is defined as the ratio of the change in output to the change in input:

$$
\text{AROC} = \frac{\Delta y}{\Delta x} = \frac{f(b) - f(a)}{b - a}
$$

Geometric meaning: this is the slope of the **secant line** from the point $(a, f(a))$ to the point $(b, f(b))$.

### 1.2.2 Rate of Change at a Point

How fast does the output change relative to the input near a point? Computing the average rate of change on a small interval containing that point estimates the local rate of change. Near an endpoint, use the side that is available within the domain.

<a id="fix-1-06"></a>

**Comparing rates at two locations** For $f(x)=x^2+2x$, take an interval of length $h>0$ starting at $a$; the secant slope is

$$
\frac{f(a+h)-f(a)}{h}=2a+2+h.
$$

| Interval length $h$ | Starting at $a=1$ | Starting at $a=4$ |
|---:|---:|---:|
| $0.1$ | $4.1$ | $10.1$ |
| $0.01$ | $4.01$ | $10.01$ |

Both comparisons support the same conclusion: the function rises faster near 4. The numbers in the table are average rates on small intervals.

### 1.2.3 What the Sign of a Rate of Change Means

| Sign of the rate of change | When the rate has that sign throughout the interval in question |
|---|---|
| Positive | One quantity increases as the other quantity increases |
| Negative | One quantity decreases as the other quantity increases |

If only the **average** rate of change over the entire interval is known, its sign can only indicate the net change between the endpoints.

### 1.2.4 Example

> **Example.** Given $f(x) = x^2 + 2x$, find the average rate of change on the interval $[1, 4]$.
>
> **Solution**:
>
> $$
> f(1) = 1^2 + 2(1) = 1 + 2 = 3
> $$
>
> $$
> f(4) = 4^2 + 2(4) = 16 + 8 = 24
> $$
>
> $$
> \text{AROC} = \frac{f(4) - f(1)}{4 - 1} = \frac{24 - 3}{3} = \frac{21}{3} = 7
> $$

---

## 🔹 TOPIC 1.3 — Rates of Change in Linear and Quadratic Functions

### 1.3.1 Rates of Change of Linear Functions

For a **linear function** $f(x) = mx + b$, the average rate of change over an interval of **any length** is the **constant** slope $m$:

$$
\frac{f(b) - f(a)}{b - a} = m \quad \text{for all } a \neq b
$$

### 1.3.2 Rates of Change of Quadratic Functions

For a **quadratic function** $f(x) = ax^2 + bx + c$ ($a \neq 0$):

<a id="fix-1-09"></a>

Take a fixed step $h>0$. The average rate of change from $x$ to $x+h$ is a linear expression in the starting point $x$:

$$
M(x)=\frac{f(x+h)-f(x)}h=2ax+ah+b.
$$

Moving the starting point another $h$ to the right gives $M(x+h)-M(x)=2ah$. The first output difference is $hM(x)$, so the **second difference is $2ah^2$**. Only after dividing the difference of consecutive slopes by the step do we obtain $2a$, the rate of change of the average rate of change with respect to the starting point.

For example, $f(x)=x^2$ has outputs $0,4,16$ at $0,2,4$. The first differences are $4,12$, the second difference is 8, the two secant slopes are $2,6$, and the difference of the slopes is 4. With a step of 1, the distinction among these numbers is easily overlooked.

### 1.3.3 Secant Lines and Concavity

The average rate of change on the closed interval $[a, b]$ equals the slope of the secant line from the point $(a, f(a))$ to the point $(b, f(b))$.

**Concavity and rates of change**:
- When the average rates of change on all small intervals are **increasing** → the graph is **concave up**
- When the average rates of change on all small intervals are **decreasing** → the graph is **concave down**

### 1.3.4 Difference Patterns of Linear and Quadratic Functions

| Function type | First differences (equally spaced) | Second differences (equally spaced) |
|:-------:|:----------------:|:----------------:|
| **Linear** | **Constant** | $0$ |
| **Quadratic** | Changing linearly | **Constant** (nonzero) |

> **Check** Starting at $x=0$ and increasing by 1 each time, $f(x)=2x+3$ has first differences equal to 2. For $f(x)=x^2$, the first differences are $1,3,5,7,\ldots$ and the second differences are 2.

### 1.3.5 Example

> **Example.** How do the average rates of change of $f(x) = 3x + 5$ and $g(x) = 2x^2 - 1$ differ on intervals of equal length?
>
> **Solution**:
> - $f(x)=3x+5$ is a linear function, so its average rate of change is always $3$ (a constant).
> - $g(x)=2x^2-1$ is a quadratic function. When $x$ increases in equally spaced steps of $1$:
>   $g(1)=1$, $g(2)=7$, $g(3)=17$, $g(4)=31$
>   First differences: $6, 10, 14$ (increasing linearly)
>   Second differences: $4, 4$ (constant)

---

## 🔹 TOPIC 1.4 — Polynomial Functions and Rates of Change

### 1.4.1 Definition of a Polynomial

<a id="fix-1-10"></a>

This unit considers polynomials with real coefficients. A nonconstant polynomial can be written as

$$
p(x)=\sum_{k=0}^{n}a_kx^k,\qquad a_k\in\mathbb R,\quad n\ge1,\quad a_n\ne0.
$$

Here $n$ is a positive integer, the degree. The leading term is $a_nx^n$, and the leading coefficient is $a_n$. A **nonzero constant** has degree 0. In this course the degree of the zero polynomial is left undefined.

### 1.4.2 Local and Global Extrema

<a id="fix-1-11"></a>

Let $c$ belong to the domain. Before comparing values, first specify the scope over which the comparison is made.

| Scope of comparison | Maximum condition | Minimum condition |
|---|---|---|
| Local: there is an open interval $I$ containing $c$, and values are compared for all $x\in I\cap\text{domain}$ | $p(c)\ge p(x)$ | $p(c)\le p(x)$ |
| Global: every $x$ in the domain is compared | $p(c)\ge p(x)$ | $p(c)\le p(x)$ |

A local maximum occurs where the function changes from increasing to decreasing, and a local minimum occurs where it changes from decreasing to increasing. On a restricted domain, also check the endpoints **included in the domain**.

**Counterexample** The polynomial $p(x)=x^3-3x$ has a local maximum of 2 at $x=-1$, because $p(x)-2=(x+1)^2(x-2)$ is nonpositive on some open interval containing $-1$. However, as $x$ increases without bound to the right, $p(x)$ also increases without bound, so the function has no global maximum.

### 1.4.3 Zeros and Extrema

Between **any two distinct real zeros** of a nonconstant polynomial, there is at least one input at which the polynomial has a local maximum or a local minimum.

$$
\text{If } f(a) = f(b) = 0 \text{ and } a < b, \text{ then } \exists c \in (a, b) \text{ such that } f(c) \text{ is a local extremum.}
$$

### 1.4.4 Extrema of Polynomials of Even Degree

<a id="fix-1-12"></a>

On the **entire real line**, a polynomial of positive even degree has either a global maximum or a global minimum, but not both. A constant function attains both a maximum and a minimum at every point. If the domain is restricted to a closed interval, check the endpoints separately; for example, $x^2$ has minimum 0 and maximum 1 on $[-1,1]$.

- If $a_n > 0$ (positive leading coefficient): there is a **global minimum** (both ends tend to $+\infty$)
- If $a_n < 0$ (negative leading coefficient): there is a **global maximum** (both ends tend to $-\infty$)

### 1.4.5 Points of Inflection

A **point of inflection** occurs at an input where the rate of change changes from increasing to decreasing, or from decreasing to increasing. That is, it is a point where the graph changes from **concave up to concave down** or from **concave down to concave up**.

<a id="fix-1-07"></a>

For example, $y=x^3$ changes from concave down to concave up across the origin, so the origin is a point of inflection. The graph of $y=x^4$ is concave up on both sides of the origin, and the origin is a local minimum. To identify a point of inflection, check the direction of concavity on both sides.

### 1.4.6 Example

> **Example.** Determine the global extrema of $p(x) = x^4 - 4x^2$.
>
> **Solution** Completing the square gives $p(x)=(x^2-2)^2-4\ge-4$. Equality holds when $x=\pm\sqrt2$, so the global minimum is $-4$. Both ends rise without bound, so there is no global maximum.

---

## 🔹 TOPIC 1.5 — Polynomial Functions and Complex Zeros

### 1.5.1 Zeros and Factors

If $a$ is a complex number and $p(a) = 0$, then $a$ is called a **zero** of the polynomial $p$ or a **root** of the equation $p(x) = 0$.

- If $a$ is real, then $(x - a)$ is a **linear factor** of $p(x)$ **if and only if** $a$ is a zero of $p$.

$$
p(a) = 0 \iff (x - a) \text{ is a factor of } p(x)
$$

### 1.5.2 Multiplicity

If the linear factor $(x - a)$ is repeated $n$ times, then the corresponding zero $a$ has **multiplicity** $n$:

$$
p(x) = (x - a)^n \cdot q(x), \quad q(a) \neq 0 \;\Longrightarrow\; \text{zero } a \text{ has multiplicity } n
$$

**Fundamental Theorem of Algebra**: a polynomial of degree $n$ has exactly $n$ complex zeros, counted with multiplicity.

### 1.5.3 Real Zeros and $x$-Intercepts

If $a$ is a real zero of a polynomial $p$, then the graph of $y = p(x)$ has an **$x$-intercept** at the point $(a, 0)$.

Real zeros can serve as endpoints of the solution intervals of polynomial inequalities:

$$
p(x) > 0 \text{ or } p(x) < 0
$$

### 1.5.4 Complex Conjugate Zeros Theorem

If $a + bi$ is a nonreal zero ($b \neq 0$) of a polynomial $p$, then $a - bi$ is also a zero of $p$.

$$
p(a + bi) = 0 \;\Longrightarrow\; p(a - bi) = 0
$$

(provided that all coefficients of the polynomial are real.)

### 1.5.5 Graphs of Zeros of Even Multiplicity

If a real zero $a$ has **even multiplicity**, then near $x = a$ the sign of the output **does not change**. The graph **touches** the $x$-axis at $x = a$ without crossing it.

- Even multiplicity: the graph **bounces** (tangent to the $x$-axis)
- Odd multiplicity: the graph **crosses** the $x$-axis

### 1.5.6 Finding the Degree by Successive Differences

<a id="fix-1-13"></a>

For a nonconstant polynomial, take a fixed nonzero step. Across the entire equally spaced sequence, the first order at which a **nonzero constant difference** appears is the degree. Each round of differencing lowers the degree by one.

| $x$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $x^2$ | 0 | 1 | 4 | 9 | 16 |
| First differences | — | 1 | 3 | 5 | 7 |
| Second differences | — | — | 2 | 2 | 2 |

A finite table supports a quadratic model but cannot uniquely determine the function outside the table. When only one difference value remains, there is also not enough data to decide whether it is constant.

### 1.5.7 Even and Odd Functions

In this section the domain is symmetric about 0.

**Even function**:

$$
f(-x) = f(x) \quad \text{the graph is symmetric about } x = 0 \text{ (the } y\text{-axis)}
$$

For $p(x) = a_n x^n$, if $n$ is even, the function is even.

**Odd function**:

$$
f(-x) = -f(x) \quad \text{the graph is symmetric about the origin } (0, 0)
$$

For $p(x) = a_n x^n$, if $n$ is odd, the function is odd.

### 1.5.8 Examples

> **Example 1.** What are the zeros of the polynomial $p(x) = (x-1)^3 (x+2)^2$, and what is the multiplicity of each zero?
>
> **Solution**:
> - $x = 1$, multiplicity $3$ (odd) → the graph crosses the $x$-axis
> - $x = -2$, multiplicity $2$ (even) → the graph touches the $x$-axis

> **Example 2.** Given $p(x) = x^4 - 1$, find all zeros.
>
> **Solution**:
>
> $$
> x^4 - 1 = (x^2 - 1)(x^2 + 1) = (x-1)(x+1)(x^2+1)
> $$
>
> Real zeros: $x = 1$, $x = -1$; complex zeros: $x = i$, $x = -i$ (a conjugate pair). There are $4$ zeros in all, counted with multiplicity, consistent with a polynomial of degree $4$.

---

## 🔹 TOPIC 1.6 — Polynomial Functions and End Behavior

### 1.6.1 Limit Language for End Behavior

As the input increases without bound ($x \to +\infty$), the output of a nonconstant polynomial either increases without bound or decreases without bound:

$$
\lim_{x \to +\infty} p(x) = +\infty \quad\text{or}\quad \lim_{x \to +\infty} p(x) = -\infty
$$

As the input decreases without bound ($x \to -\infty$), similarly:

$$
\lim_{x \to -\infty} p(x) = +\infty \quad\text{or}\quad \lim_{x \to -\infty} p(x) = -\infty
$$

### 1.6.2 What Determines End Behavior

The **degree** of the polynomial and the **sign of the leading coefficient** together determine the end behavior, because when $|x|$ is large the leading term $a_n x^n$ **dominates** all lower-degree terms.

$$
p(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_0 \;\approx\; a_n x^n \quad \text{as } |x| \to \infty
$$

### 1.6.3 End Behavior at a Glance

| Degree | Leading coefficient | $x \to +\infty$ | $x \to -\infty$ | Graph description |
|:---:|:--------:|:---------------:|:---------------:|:--------:|
| Positive even | $a_n > 0$ | $+\infty$ | $+\infty$ | Both ends up |
| Positive even | $a_n < 0$ | $-\infty$ | $-\infty$ | Both ends down |
| **Odd** | $a_n > 0$ | $+\infty$ | $-\infty$ | Down on the left, up on the right |
| **Odd** | $a_n < 0$ | $-\infty$ | $+\infty$ | Up on the left, down on the right |

### 1.6.4 Example

> **Example.** Determine the end behavior of $p(x) = -2x^5 + 4x^3 - x + 7$.
>
> **Solution**: degree $n = 5$ (odd), leading coefficient $a_n = -2 < 0$.
>
> $$
> \lim_{x \to +\infty} p(x) = -\infty, \quad \lim_{x \to -\infty} p(x) = +\infty
> $$
>
> The graph is "up on the left, down on the right."

---

## 🔹 TOPIC 1.7 — Rational Functions and End Behavior

### 1.7.1 Definition of a Rational Function

A **rational function** is the ratio of two polynomial functions:

$$
r(x) = \frac{p(x)}{q(x)}, \quad q(x) \neq 0
$$

It measures the **relative size** of the numerator polynomial compared with the denominator polynomial for each $x$ in the domain.

### 1.7.2 End Behavior: Comparing Numerator and Denominator Degrees

<a id="fix-1-24"></a>

Let the numerator and denominator be nonzero polynomials with leading terms $a_mx^m$ and $b_nx^n$. Far from the origin, the dominant behavior is determined by their ratio $(a_m/b_n)x^{m-n}$. The difference of the degrees determines the power, and the ratio of the two leading coefficients determines the coefficient.

#### Case A: Degree of numerator &gt; degree of denominator (numerator dominates)

$$
\deg(p) > \deg(q)
$$

<a id="fix-1-14"></a>

The ratio of the leading terms gives the dominant behavior. If the numerator has degree one higher than the denominator, the **linear quotient** from long division gives the slant asymptote.

$$
\frac{x^2+3x}{x+1}=x+2-\frac{2}{x+1}.
$$

As $x\to\pm\infty$ the remainder term tends to 0, so the slant asymptote is $y=x+2$. Computing only $x^2/x=x$ reveals the slope but misses the intercept 2.

#### Case B: Degree of numerator = degree of denominator (a tie)

$$
\deg(p) = \deg(q)
$$

The ratio of the leading terms is a **constant**, and that constant gives the location of the **horizontal asymptote**:

$$
y = \frac{a_m}{b_n}
$$

#### Case C: Degree of denominator &gt; degree of numerator (denominator dominates)

$$
\deg(p) < \deg(q)
$$

The ratio of the leading terms is a rational function with a constant numerator and a polynomial denominator, so the graph has a **horizontal asymptote** $y = 0$.

### 1.7.3 Definition of a Horizontal Asymptote

When the graph of a rational function $r$ has a horizontal asymptote $y = b$, the output values get arbitrarily close to $b$:

$$
\lim_{x \to +\infty} r(x) = b \quad\text{or}\quad \lim_{x \to -\infty} r(x) = b
$$

### 1.7.4 Example

> **Example.** Determine the end behavior of the following rational function:
>
> $$
> r(x) = \frac{3x^2 + 2x - 1}{x^2 - 4}
> $$
>
> **Solution**: the numerator has degree $2$ and the denominator has degree $2$ (equal). The ratio of the leading coefficients is $\frac{3}{1} = 3$, so the horizontal asymptote is $y = 3$.
>
> $$
> \lim_{x \to \pm\infty} r(x) = 3
> $$

---

## 🔹 TOPIC 1.8 — Rational Functions and Zeros

### 1.8.1 Zeros of a Rational Function

A **real zero** of a rational function corresponds to a real zero of its numerator polynomial, and that value must lie in the **domain** of the rational function (that is, the denominator must be nonzero):

$$
r(x) = \frac{p(x)}{q(x)} = 0 \;\Longrightarrow\; p(x) = 0 \text{ and } q(x) \neq 0
$$

### 1.8.2 Zeros and Inequalities

When solving a rational inequality, place on the number line every point where the numerator or the denominator equals zero. Any point where the original denominator is zero is always excluded, including a hole left after cancellation.

$$
r(x) > 0 \quad\text{or}\quad r(x) < 0
$$

Procedure: find all points where $r(x) = 0$ or $r(x)$ is undefined (the denominator is zero), then use these points to divide the number line and test the sign on each interval.

### 1.8.3 Example

> **Example.** Find the zeros of $r(x) = \frac{x^2 - 9}{x + 2}$.
>
> **Solution**: the numerator gives $x^2 - 9 = (x-3)(x+3) = 0 \Rightarrow x = 3$ or $x = -3$.
> The denominator gives $x + 2 = 0 \Rightarrow x = -2$ (not in the domain, so discard it).
> Therefore the zeros are $x = 3$ and $x = -3$.

<a id="fix-1-15"></a>

**Extension** Using the same function, solve $r(x)\ge0$. From left to right, split the number line at $-3,-2,3$ and test $-4,-5/2,0,4$; the signs obtained are negative, positive, negative, positive in order. Both zeros are allowed, while $-2$, where the denominator is zero, must be excluded. Hence the solution set is $[-3,-2)\cup[3,\infty)$.

---

## 🔹 TOPIC 1.9 — Rational Functions and Vertical Asymptotes

### 1.9.1 Identifying Vertical Asymptotes

If $a$ is a real zero of the denominator and **not** a real zero of the numerator (or the multiplicity of that zero in the numerator is **less** than its multiplicity in the denominator), then $x = a$ is a vertical asymptote.

$$
r(x) = \frac{p(x)}{q(x)}, \quad q(a) = 0, \; p(a) \neq 0 \;\Longrightarrow\; x = a \text{ is a vertical asymptote}
$$

### 1.9.2 Limit Behavior Near a Vertical Asymptote

Near a vertical asymptote $x = a$, the denominator approaches $0$, so the values of the rational function increase without bound ($+\infty$) or decrease without bound ($-\infty$):

$$
\lim_{x \to a^+} r(x) = +\infty \quad\text{or}\quad -\infty
$$

$$
\lim_{x \to a^-} r(x) = +\infty \quad\text{or}\quad -\infty
$$

### 1.9.3 Example

> **Example.** Find the vertical asymptote of $r(x) = \frac{2x + 1}{x - 3}$.
>
> **Solution**: the denominator gives $x - 3 = 0 \Rightarrow x = 3$. Check the numerator: $2(3) + 1 = 7 \neq 0$, so $x = 3$ is a vertical asymptote.
>
> $$
> \lim_{x \to 3^+} \frac{2x+1}{x-3} = +\infty, \quad \lim_{x \to 3^-} \frac{2x+1}{x-3} = -\infty
> $$

<a id="fix-1-16"></a>

**Do both sides go the same way?** Compare with $s(x)=1/(x-3)^2$. As $x$ approaches 3 from either side, the denominator approaches 0 through positive values, so both one-sided limits are $+\infty$. To decide, first cancel common factors, then examine the multiplicities of the remaining denominator factors and the signs of the remaining numerator and denominator factors.

---

## 🔹 TOPIC 1.10 — Rational Functions and Holes

### 1.10.1 Identifying Holes

<a id="fix-1-17"></a>

Let $c$ be a real zero of the original denominator, and suppose all factors $(x-c)$ have been factored out of the numerator and the denominator:

$$
r(x)=\frac{(x-c)^m p_1(x)}{(x-c)^n q_1(x)},\qquad n\ge1,\quad m\ge0,\quad p_1(c)q_1(c)\ne0.
$$

- If $m\ge n$, the reduced denominator is nonzero at $c$, and the original graph has a hole there. If $m>n$, the $y$-coordinate of the hole is 0.
- If $m<n$, the reduced denominator is still zero at $c$, so $x=c$ is a vertical asymptote.

In both cases $c$ is not in the original domain.

### 1.10.2 Coordinates of a Hole

The $y$-coordinate of a hole is the limit, as $x$ approaches $c$, of the simplified function obtained after canceling common factors:

$$
\text{Hole at } (c, L) \text{ where } L = \lim_{x \to c} r(x)
$$

Both one-sided limits exist and are equal:

$$
\lim_{x \to c^-} r(x) = \lim_{x \to c^+} r(x) = L
$$

### 1.10.3 Example

> **Example.** Find the hole of $r(x) = \frac{x^2 - 1}{x - 1}$.
>
> **Solution**:
>
> $$
> r(x) = \frac{(x-1)(x+1)}{x-1} = x + 1, \; x \neq 1
> $$
>
> There is a hole at $x = 1$. The simplified function is $f(x) = x + 1$, and $\lim_{x \to 1} r(x) = 1 + 1 = 2$.
> Therefore the hole is at the point $(1, 2)$.

---

## 🔹 TOPIC 1.11 — Equivalent Representations of Polynomial and Rational Expressions

### 1.11.1 Uses of Different Forms

<a id="fix-1-18"></a>

The **factored form** makes it easy to find real zeros, excluded values of the original denominator, holes, and vertical asymptotes. The **expanded form** makes it easy to determine end behavior from the leading term. Finding the **range** still requires proving which outputs can be attained.

For example, the real zeros of $(x-1)(x+1)$ can be read off directly as $1,-1$. Rewriting it as $x^2-1$ shows that it is never less than $-1$. Every $y\ge-1$ is attained at $x=\sqrt{y+1}$, so the range is $[-1,\infty)$.

### 1.11.2 Polynomial Long Division

Polynomial long division is similar to numerical long division and involves a **quotient** and a **remainder**. If a polynomial $f$ is divided by a polynomial $g$:

$$
f(x) = g(x) \cdot q(x) + r(x)
$$

where $q$ is the quotient and the remainder $r$ is zero or satisfies $\deg r<\deg g$.

Polynomial long division is a key tool for finding the **equation of a slant asymptote**.

### 1.11.3 Binomial Theorem

The binomial theorem uses the coefficients in a row of **Pascal's Triangle** to expand $(a + b)^n$:

$$
(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k
$$

where $\displaystyle\binom{n}{k} = \frac{n!}{k!(n-k)!}$.

### 1.11.4 Example

> **Example.** Use long division to compute $\frac{2x^3 - 3x^2 + 4x - 5}{x - 2}$.

**Solution** At each round, first divide the highest-degree terms, write down the next term of the quotient, then multiply back by the divisor and subtract.

| New term of the quotient | Expression subtracted this round | Expression remaining after subtraction |
|---|---|---|
| $2x^2$ | $2x^3-4x^2$ | $x^2+4x-5$ |
| $x$ | $x^2-2x$ | $6x-5$ |
| $6$ | $6x-12$ | $7$ |

The remainder 7 has degree less than that of the divisor, so the division ends. Multiplying back to check gives $2x^3-3x^2+4x-5=(x-2)(2x^2+x+6)+7$.

---

## 🔹 TOPIC 1.12 — Transformations of Functions

### 1.12.1 Additive Transformations — Translations

**Vertical translation**:

$$
g(x) = f(x) + k
$$

The graph moves up or down by $k$ units ($k > 0$ up, $k < 0$ down).

**Horizontal translation**:

$$
g(x) = f(x + h)
$$

The graph moves left or right by $-h$ units ($h > 0$ left, $h < 0$ right).

### 1.12.2 Multiplicative Transformations — Dilations and Reflections

**Vertical dilation**:

$$
g(x) = a \cdot f(x), \quad a \neq 0
$$

- If $|a| > 1$: vertical stretch
- If $0 < |a| < 1$: vertical compression
- If $a < 0$: also a reflection across the $x$-axis

**Horizontal dilation**:

$$
g(x) = f(bx), \quad b \neq 0
$$

- If $|b| > 1$: horizontal compression
- If $0 < |b| < 1$: horizontal stretch
- If $b < 0$: also a reflection across the $y$-axis

### 1.12.3 Combined Transformations

Additive and multiplicative transformations can be combined:

$$
g(x) = a \cdot f(b(x + h)) + k
$$

<a id="fix-1-19"></a>

Take $ab\ne0$. A point $(u,v)$ on the original graph satisfies $v=f(u)$. Setting $b(x+h)=u$ gives the point on the new graph:

$$
(u,v)\longmapsto (u/b-h,\ av+k).
$$

Use this to transform the domain and the range separately. If $f(x)=\sqrt x$, then $g(x)=-2f(3(x-1))+5$ sends $(0,0)$ to $(1,5)$ and $(9,3)$ to $(4,-1)$. The new domain is $[1,\infty)$ and the range is $(-\infty,5]$.

### 1.12.4 Example

> **Example.** Given $f(x) = x^2$, write the function obtained after the following transformations: a vertical stretch by a factor of $3$, a shift right by $2$ units, and a shift up by $1$ unit.
>
> **Solution**:
>
> $$
> g(x) = 3 f(x - 2) + 1 = 3(x - 2)^2 + 1
> $$

---

## 🔹 TOPIC 1.13 — Function Model Selection and Assumption Articulation

### 1.13.1 Choosing Among Function Types

<a id="fix-1-20"></a>

| Feature of the data or situation | Suggested function model |
|:----------------:|:--------------:|
| Roughly **constant** rate of change | **Linear function** |
| Roughly **linear** rates of change, or a unique maximum or minimum occurring symmetrically | **Quadratic function** |
| All lengths of similar figures scale by the same positive factor | Area scales with the square of the factor |
| All lengths of similar solids scale by the same positive factor | Volume scales with the cube of the factor |
| Multiple real zeros or multiple turning points | Try a polynomial model |
| The $n$-th differences of equally spaced inputs are the first differences to be approximately a nonzero constant | Try a polynomial of degree $n$ |

**First determine which lengths are changing.** For a rectangle with fixed width 3, the area $A=3x$ changes linearly with the length. Only a square of side length $x$ has $A=x^2$.
If different intervals follow different rules, a piecewise model can be used.

### 1.13.2 Assumptions and Limitations of a Model

When constructing a function model, consider:
- **Underlying assumptions**: what is held constant in the model?
- Assumptions about **how the quantities vary together**
- **Domain restrictions**: from mathematical restrictions, context clues, or extreme data values
- **Range restrictions**: for example, outputs restricted to integer values

### 1.13.3 Determining the Degree of a Polynomial from the Number of Points

> $n+1$ points with distinct input values can be modeled by a polynomial of degree **at most** $n$.

### 1.13.4 Example

> **Example.** The table below records the distance $d$ (in meters) that an object has fallen at time $t$ (in seconds). Which function model should be chosen?
>
> | $t$ | 0 | 1 | 2 | 3 |
> |:---:|:---:|:---:|:---:|:---:|
> | $d$ | 0 | 4.9 | 19.6 | 44.1 |
>
> **Solution**: the first differences are $4.9, 14.7, 24.5$ (not constant), and the second differences are $9.8, 9.8$ (constant). Therefore a **quadratic function** can model the data. In fact, the physics formula $d = \frac{1}{2}gt^2$ is exactly a quadratic function.

---

## 🔹 TOPIC 1.14 — Function Model Construction and Application

### 1.14.1 Methods for Constructing a Function Model

1. **From constraints**: construct the model from restrictions in the mathematics or in the context
2. **From transformations**: construct the model by transforming a parent function
3. **From regression**: use technology (a calculator) to perform linear, quadratic, cubic, or quartic regression

### 1.14.2 Rational Function Models

When quantities are **inversely proportional**, rational functions are often used to model them.

$$
y = \frac{k}{x} \quad\text{or}\quad y = \frac{k}{x^2}
$$

For example, the magnitudes of gravitational force and electromagnetic force are inversely proportional to the square of the distance:

$$
F = \frac{G m_1 m_2}{r^2}
$$

### 1.14.3 Piecewise Function Models

<a id="fix-1-22"></a>

**Example** Parking costs 5 yuan for the first hour; time beyond the first hour is charged at 2 yuan per hour, prorated to the actual time. Let $t>0$ be the number of hours parked.

$$
C(t)=\begin{cases}
5 & 0<t\le1,\\
5+2(t-1) & t>1.
\end{cases}
$$

$t=1$ belongs only to the first piece. The second piece subtracts the first hour already paid for, so $C(1.5)=6$. After defining the pieces, check that each allowed input corresponds to exactly one cost.

### 1.14.4 Using a Model

A completed model can be used to:
- Answer questions
- Predict values
- Compute rates of change, average rates of change, and changes in rates of change
- Extract or infer appropriate units

### 1.14.5 Example

<a id="fix-1-21"></a>

> **Example.** For an item, sales $S$ (in thousands of units) and price $p$ (in dollars) satisfy: $S = 100$ when $p = 1$, $S = 50$ when $p = 2$, and $S = 25$ when $p = 4$. Conjecture a model for the relationship between sales and price.
>
> **Solution** All three data points satisfy $Sp=100$, which supports the model $S=100/p$. For example, when $p=2.5$, the predicted sales are 40 thousand units.
>
> **Limits of the model** The price must satisfy $p>0$. As $p\to0^+$, the model predicts sales increasing without bound, but actual inventory is finite. If inventory is 200 thousand units, the model's predictions for $p<0.5$ necessarily exceed inventory. Three data points alone cannot guarantee reliability outside the observed range.

---

## 📊 Unit 1 Quick Reference

<a id="fix-1-23"></a>

| Concept | Formula |
|:----:|:----:|
| **Average rate of change** | $\displaystyle \frac{f(b) - f(a)}{b - a}$ |
| **Standard form of a polynomial** | $\displaystyle p(x) = \sum_{k=0}^{n} a_k x^k,\quad a_k\in\mathbb{R},\ a_n\ne 0$ |
| **Factor theorem** | $p(a) = 0 \iff (x-a) \text{ is a factor}$ |
| **Complex conjugate theorem** | For a polynomial with real coefficients, if $a+bi$ is a nonreal zero, then $a-bi$ is also a zero |
| **Even function** | $f(-x) = f(x)$ |
| **Odd function** | $f(-x) = -f(x)$ |
| **End behavior (polynomial)** | $\displaystyle \lim_{x\to\pm\infty} p(x) = \lim_{x\to\pm\infty} a_n x^n$ |
| **Horizontal asymptote (rational function)** | $y=0$ when $m<n$, and $y=a_m/b_n$ when $m=n$, where $m$ and $n$ are the degrees of the numerator and the denominator, respectively |
| **Polynomial long division** | $f(x) = g(x) \cdot q(x) + r(x)$ |
| **Binomial theorem** | $\displaystyle (a+b)^n = \sum_{k=0}^n \binom{n}{k} a^{n-k} b^k$ |
| **Vertical translation** | $g(x) = f(x) + k$ |
| **Horizontal translation** | $g(x) = f(x + h)$ |
| **Vertical dilation** | $g(x) = a \cdot f(x)$ |
| **Horizontal dilation** | $g(x) = f(bx)$ |

---

## ⚠️ Unit 1 Common Mistakes (Self-Study Pitfalls)

---

### 🚫 Pitfall 1: Confusing Holes with Vertical Asymptotes

This is the classic source of confusion with rational functions.

#### ✅ Correct Rule

The key is whether the common factor between the numerator and denominator **cancels completely**.

| Condition | Result | Reason |
|:---------:|:------:|:------:|
| Denominator has a zero at $a$, numerator does **not** have a zero at $a$ | Vertical asymptote $x = a$ | Denominator $\to 0$, numerator $\to$ nonzero, function $\to \pm\infty$ |
| Both numerator and denominator have a zero at $a$, and **multiplicity in numerator $\ge$ multiplicity in denominator** | Hole at $x = a$ | Common factor cancels; denominator no longer zero |
| Both have a zero at $a$, but **multiplicity in numerator $<$ multiplicity in denominator** | Vertical asymptote $x = a$ | After cancellation, denominator still has a zero |

#### 📌 One-sentence reminder

> **"Cancel completely → hole; cannot cancel completely → asymptote"**

#### 💥 Comparative Examples

**Example A (Hole):**

$$
r(x) = \frac{x^2 - 4}{x - 2}
$$

Simplify:

$$
r(x) = \frac{(x-2)(x+2)}{x-2} = x + 2,\; x \neq 2
$$

At $x = 2$ there is a **hole** at $(2, 4)$.

**Example B (Vertical Asymptote):**

$$
r(x) = \frac{x + 2}{x - 2}
$$

At $x=2$ the numerator is $2+2=4\ne0$, so nothing cancels; therefore $x=2$ is a **vertical asymptote**.

**Example C (Tricky – numerator multiplicity < denominator multiplicity):**

$$
r(x) = \frac{x-1}{(x-1)^2} = \frac{1}{x-1},\; x \neq 1
$$

One $(x-1)$ cancels but denominator still has a zero → $x = 1$ is still a **vertical asymptote**, not a hole!

---

### 🚫 Pitfall 2: Mixing Up End Behavior of Polynomials vs Rational Functions

Both use leading terms to determine end behavior. A polynomial is the special case $p(x)/1$. For a general rational function, keep the leading terms of both the numerator and the denominator.

#### ✅ Polynomial End Behavior: Look Only at the Leading Term

$$
p(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_0 \;\approx\; a_n x^n \quad \text{as } |x| \to \infty
$$

Use the table for nonconstant polynomials of degree $n\ge1$ on the real line. A constant function approaches its constant value at both ends.

| $n$ | $a_n > 0$ | $a_n < 0$ |
|:---:|:---------:|:---------:|
| **Even** | both ends $\to +\infty$ | both ends $\to -\infty$ |
| **Odd** | left $\to -\infty$, right $\to +\infty$ | left $\to +\infty$, right $\to -\infty$ |

#### ✅ Rational Function End Behavior: Compare Degrees of Numerator and Denominator

$$
r(x) = \frac{p(x)}{q(x)}, \quad \deg(p)=m,\; \deg(q)=n
$$

| Condition | End Behavior |
|:---------:|:-------------:|
| $m < n$ | Horizontal asymptote $y = 0$ |
| $m = n$ | Horizontal asymptote $y = \dfrac{a_m}{b_n}$ (ratio of leading coefficients) |
| $m>n$ | No horizontal asymptote. For $m=n+1$, the slant asymptote is the linear quotient from long division. |

**Check with the same rule.** Far from the origin, the leading-term ratio is $(a_m/b_n)x^{m-n}$. The degree difference determines the dominant power, and the coefficient ratio together with the parity of that power determines the sign. To recover the full asymptote, keep the lower-degree terms of the quotient (see 1.7).

#### Side-by-side Examples

| Function | Type | Analysis |
|:--------:|:----:|:---------:|
| $f(x) = -3x^4 + 2x^2$ | ✅ Polynomial | $n=4$ even, $a_n=-3<0$ → both ends $\to -\infty$ |
| $f(x) = \dfrac{-3x^4 + 2x^2}{x^2 + 1}$ | ✅ Rational | $m=4, n=2, m>n$ → no horizontal asymptote; end behavior like $-3x^2$ |
| $f(x) = \dfrac{-3x^4 + 2x^2}{2x^4 - 5}$ | ✅ Rational | $m=n=4$ → horizontal asymptote $y = \dfrac{-3}{2}$ |
| $f(x) = \dfrac{2x}{x^2+1}$ | ✅ Rational | $m=1 < n=2$ → horizontal asymptote $y = 0$ |

---

### 🚫 Pitfall 3: Incorrectly Identifying Even / Odd Functions

#### ✅ The Reliable Method

Use the definitions directly (most reliable):

| Type | Definition | Symmetry |
|:----:|:----------:|:--------:|
| **Even** | $f(-x) = f(x)$ | Symmetric about the $y$-axis |
| **Odd** | $f(-x) = -f(x)$ | Symmetric about the origin |

#### 💥 Common Misconceptions

**Misconception 1: Look only at the highest-degree term.**

No! Consider $p(x) = x^3 + x^2$. Here $x^3$ is an odd-degree term, while $x^2$ is an even-degree term.  
Check:

$$
p(-x) = (-x)^3 + (-x)^2 = -x^3 + x^2
$$

This is neither $p(x)$ nor $-p(x)=-x^3-x^2$ → **neither even nor odd**.

> Combine like terms and consider only terms with nonzero coefficients. A nonzero constant term has degree zero. All even degrees give an even polynomial, all odd degrees give an odd polynomial, and a mixture gives neither. The zero polynomial is both.

<a id="fix-1-25"></a>

**Misconception 2. Assuming that $f(0)=0$ guarantees odd symmetry.**

Counterexample: $f(x) = x^2$, $f(0)=0$ but it is **even**!

> ✅ **Correct rule:** An odd function **must** satisfy $f(0)=0$ (if $0$ is in the domain), but $f(0)=0$ does **not** guarantee oddness.

<a id="fix-1-08"></a>

**Misconception 3. Counting terms with zero coefficients.**

In $x^4+0x^3+2x^2+0x+1$, the terms with nonzero coefficients have degrees $4,2,0$, so the polynomial is even. In $x^3+1$, the constant term has a nonzero coefficient. Its degree is zero, so the polynomial is neither odd nor even.

#### 📌 Quick Reference Table

| Function | Substitute $-x$ | $f(-x)=f(x)$? | $f(-x)=-f(x)$? | Conclusion |
|:--------:|:---------------:|:-------------:|:--------------:|:----------:|
| $f(x)=x^2$ | $(-x)^2=x^2$ | ✅ | ❌ | **Even** |
| $f(x)=x^3$ | $(-x)^3=-x^3$ | ❌ | ✅ | **Odd** |
| $f(x)=x^3+x$ | $(-x)^3+(-x) = -x^3-x = -(x^3+x)$ | ❌ | ✅ | **Odd** |
| $f(x)=x^2+x$ | $(-x)^2+(-x)=x^2-x$ | ❌ | ❌ | **Neither** |
| $f(x)=5$ (constant) | $5$ | ✅ | ❌ | **Even** (degree 0 is even) |
| $f(x)=0$ | $0$ | ✅ | ✅ | **Both even and odd** |

---

### 📝 Ultimate One-Line Summary of the Three Pitfalls

| # | Pitfall | One-Sentence Reminder |
|:---:|:-------:|:---------------------:|
| 1 | **Hole vs Vertical Asymptote** | "Cancel completely → hole; cannot cancel completely → asymptote" |
| 2 | **Polynomial vs Rational End Behavior** | Polynomial → **leading term**; Rational → **compare degrees** |
| 3 | **Even / Odd Function** | Substituting $-x$ is the safest method – don't just look at the highest power. |
