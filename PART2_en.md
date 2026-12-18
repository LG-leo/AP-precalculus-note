# 📐 UNIT 2: Exponential and Logarithmic Functions

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories

<a id="fix-2-01"></a>

> **Multiple-choice weighting**　25%–40%  
> **Suggested class periods**　30–45  
> **Core topics**　Exponential and logarithmic functions, inverse relationships, modeling, and applications

---

## 🔹 TOPIC 2.1 — Change in Arithmetic and Geometric Sequences

### 2.1.1 📌 Core Concept

A **sequence** is a function from the natural numbers (usually starting at $0$ or $1$) to the real numbers, so its graph consists of **discrete points**, not a continuous curve.

> **Note:** This document uses the $0$-th term as the starting term ($a_0$). If your textbook starts with the $1$-st term, the formulas become $a_n = a_1 + (n-1)d$ (arithmetic) or $g_n = g_1 \cdot r^{\,n-1}$ (geometric). Both forms are equivalent.

---

### 2.1.2 ➕ Arithmetic Sequence

**Definition:** The difference between consecutive terms is constant (the **common difference** $d$). This represents a **constant rate of change**.

**General term:**

$$
a_n = a_0 + d \cdot n
$$

where $a_0$ is the initial term (0-th term) and $d$ is the common difference.

Using a known $k$-th term:

$$
a_n = a_k + d(n - k)
$$

**Example:** $3, 7, 11, 15, 19, \dots$

- Common difference $d = 4$
- $a_0 = 3$
- General term: $a_n = 3 + 4n$
- 10th term: $a_{10} = 3 + 4(10) = 43$

---

### 2.1.3 ✖️ Geometric Sequence

**Definition:** The ratio between consecutive terms is constant (the **common ratio** $r$). This represents a **constant proportional change**.

**General term:**

$$
g_n = g_0 \cdot r^n
$$

where $g_0$ is the initial term and $r$ is the common ratio.

Using a known $k$-th term:

$$
g_n = g_k \cdot r^{\,n-k}
$$

**Example:** $2, 6, 18, 54, 162, \dots$

- Common ratio $r = 3$
- $g_0 = 2$
- General term: $g_n = 2 \cdot 3^n$
- 5th term: $g_5 = 2 \cdot 3^5 = 2 \cdot 243 = 486$

---

### 2.1.4 📊 Key Comparison

| Feature | Arithmetic Sequence | Geometric Sequence |
|:-------:|:-------------------:|:-------------------:|
| Change pattern | Addition (add $d$) | Multiplication (multiply by $r$) |
| Change to the next term | Always $d$ | $(r-1)g_n$, which depends on the current term |
| Formula structure | $a_0 + d \cdot n$ | $g_0 \cdot r^n$ |

<a id="fix-2-02"></a>

> In a **strictly increasing geometric sequence of positive terms**, the gains grow. For $2,6,18$ the gains are 4 and 12. By contrast, $-8,-4,-2,-1$ increases geometrically with shrinking gains of $4,2,1$.

---

## 🔹 TOPIC 2.2 — Change in Linear and Exponential Functions

### 2.2.1 📌 Core Concept

<a id="fix-2-03"></a>

An arithmetic sequence extends to a linear function. To use the same geometric formula for every real input, the ratio must be positive. For example, $(-2)^n$ is real at integer indices, but $(-2)^{1/2}$ has no real value. A ratio of 0 would require division by zero for negative exponents. A ratio of 1 gives a constant function.

---

### 2.2.2 📏 Linear Function ← Arithmetic Sequence

Extend $a_n = a_0 + d \cdot n$ to all real $x$:

$$
f(x) = mx + b
$$

or point-slope form:

$$
f(x) = y_i + m(x - x_i)
$$

Here $m$ (slope) corresponds to the common difference $d$, and $b$ (intercept) corresponds to the initial value $a_0$.

---

### 2.2.3 📈 Exponential Function ← Geometric Sequence

For $r>0,\ r\ne1,\ g_0\ne0$, the sequence $g_n=g_0r^n$ extends to a nonconstant exponential function. Set $a=g_0$ and $b=r$ to get

$$
f(x) = a \cdot b^x
$$

or based on a known point:

$$
f(x) = y_i \cdot r^{(x - x_i)}
$$

Here $b$ (base) corresponds to the common ratio $r$, and $a$ (initial value) corresponds to $g_0$.

---

### 2.2.4 🔄 Linear vs. Exponential: Key Difference

**Linear function:** Over equal-length input intervals, the output changes by a **constant amount** (addition).

**Exponential function:** Over equal-length input intervals, the output changes by a **constant factor** (multiplication).

> Linear functions are based on **addition**, exponential functions on **multiplication**.

**Side-by-side example:**

| $x$ | $f(x) = 3x + 2$ (linear) | $g(x) = 2 \cdot 3^x$ (exponential) |
|:---:|:------------------------:|:----------------------------------:|
| $0$ | $2$ | $2$ |
| $1$ | $5$ ($+3$) | $6$ ($\times 3$) |
| $2$ | $8$ ($+3$) | $18$ ($\times 3$) |
| $3$ | $11$ ($+3$) | $54$ ($\times 3$) |

---

## 🔹 TOPIC 2.3 — Exponential Functions

### 2.3.1 📌 General Form

$$
f(x) = a \cdot b^x
$$

where:
- $a$ = initial value ($a \neq 0$)
- $b$ = base ($b > 0$, $b \neq 1$)
- Domain: all real numbers $\mathbb{R}$

> **Note about the sign of $a$:** The discussion below (increasing/decreasing, concavity, limits) assumes $a > 0$, which is the most common case in AP modeling.  
> If $a < 0$, the graph is reflected across the $x$-axis:
> - Increasing becomes decreasing, and vice versa.
> - Concave up becomes concave down, and vice versa.
> - The signs of limits also flip ($\infty$ becomes $-\infty$, etc.).

---

### 2.3.2 🌱 Exponential Growth vs. Decay (when $a > 0$)

| Condition | Type | Graph features |
|:---------:|:----:|:--------------:|
| $a > 0$, $b > 1$ | **Exponential growth** | Increasing, concave up |
| $a > 0$, $0 < b < 1$ | **Exponential decay** | Decreasing, concave up |

---

### 2.3.3 📊 Key Features

1. **Constant factor property:** Over equal-length input intervals, outputs change by a constant factor.
2. **Monotonicity:** An exponential function is either always increasing or always decreasing (when $a>0$).
3. **Concavity:** Always concave up (when $a>0$); no inflection points.
4. There are no extrema on the full real line. Check included endpoints when the domain is restricted.
5. **End behavior (when $a > 0$):**

$$
\lim_{x \to \infty} a b^x = \begin{cases} \infty & (b > 1) \\ 0 & (0 < b < 1) \end{cases}
$$

$$
\lim_{x \to -\infty} a b^x = \begin{cases} 0 & (b > 1) \\ \infty & (0 < b < 1) \end{cases}
$$

**Example:** $f(x) = 5 \cdot 2^x$

- Initial value $a = 5$, base $b = 2$ ($>1$, growth)
- $f(0) = 5$, $f(1) = 10$, $f(2) = 20$, $f(3) = 40$
- Each increase of $1$ in $x$ doubles the output
- $\lim_{x \to -\infty} f(x) = 0$ (horizontal asymptote $y = 0$)

<a id="fix-2-04"></a>

### 2.3.4 Recognizing a vertical shift

At $x=0,1,2,3$, the outputs $4,5,7,11$ have different successive ratios. Their differences $1,2,4$ double. Taking differences cancels the constant $k$ in $y=a\,2^x+k$. The first two observations give $a+k=4$ and $2a+k=5$, so $a=1,k=3$.

Check the adjusted outputs $y-3$. They are $1,2,4,8$, with common ratio 2. The model $y=2^x+3$ fits all four points and has horizontal asymptote $y=3$.

---

## 🔹 TOPIC 2.4 — Exponential Function Manipulation

### 2.4.1 📌 Properties of Exponents

#### 1️⃣ Product Property

$$
b^m \cdot b^n = b^{m+n}
$$

**Graphical meaning:** A **horizontal shift** of an exponential function is equivalent to a **vertical stretch**:

$$
b^{x+k} = b^k \cdot b^x = a \cdot b^x \quad \text{where } a = b^k
$$

So $f(x) = b^{x+k}$ and $f(x) = (b^k) \cdot b^x$ are the same function.

#### 2️⃣ Power Property

$$
(b^m)^n = b^{mn}
$$

**Graphical meaning:** A **horizontal dilation** of an exponential function is equivalent to **changing the base**:

$$
b^{cx} = (b^c)^x
$$

Thus $f(x) = b^{cx}$ is the same as an exponential function with base $b^c$.

#### 3️⃣ Negative Exponent Property

$$
b^{-n} = \frac{1}{b^n}
$$

#### 4️⃣ Fractional Exponent Property

$$
b^{1/k} = \sqrt[k]{b}
$$

---

**Example:** Rewrite $f(x) = 2^{x+3}$ in the form $f(x) = a \cdot 2^x$.

$$
2^{x+3} = 2^3 \cdot 2^x = 8 \cdot 2^x
$$

So $a = 8$; a horizontal shift left by $3$ units is equivalent to a vertical stretch by a factor of $8$.

**Example:** Rewrite $f(x) = 3^{2x}$ in the form $f(x) = (b)^x$.

$$
3^{2x} = (3^2)^x = 9^x
$$

So $b = 9$.

---

## 🔹 TOPIC 2.5 — Exponential Function Context and Data Modeling

### 2.5.1 📌 Modeling with Exponentials

Use an exponential model when a phenomenon changes by a **constant factor** over equal time intervals.

$$
f(x) = a \cdot b^x
$$

---

### 2.5.2 🔑 How to Build an Exponential Model

1. **From initial value and growth factor:** given $a$ and $b$
2. **From two points:** solve a system of equations
3. **Using regression:** exponential regression on a calculator
4. **Via transformations:** apply transformations to $f(x) = a \cdot b^x$

<a id="fix-2-05"></a>

### 2.5.3 Fitting two observations

Use the data in [2026 FRQ 2](https://apcentral.collegeboard.org/media/pdf/ap26-frq-precalculus.pdf). A car is worth 27.2 thousand dollars after 1 year and 14.8 thousand dollars after 6 years. Let $V(t)=ab^t$, in thousands of dollars.

1. **Write both equations.** $ab=27.2,\quad ab^6=14.8$. The first observation is one year after purchase. The initial value $a$ is unknown.
2. **Divide to eliminate $a$.** The five-year factor is $b^5=14.8/27.2$, so $b=(14.8/27.2)^{1/5}\approx0.885$. Use the unrounded factor to obtain $a=27.2/b\approx30.721$.
3. **Interpret the rate.** $(14.8-27.2)/(6-1)=-2.48$. Over these five years the car lost an average of 2.48 thousand dollars per year. The secant estimate for year 3 is $27.2-2.48(3-1)=22.24$ thousand dollars. The model is concave up, so the secant overestimates values inside the interval.
4. **Limit the model.** If the car is donated when its value reaches 2 thousand dollars, solve $ab^t=2$. This gives $t=1+\ln(2/27.2)/\ln b\approx22.444$ years. The model no longer applies after donation.

---

### 2.5.4 🌐 The Natural Base $e$

$$
e \approx 2.71828\ldots
$$

The natural base $e$ is extremely important in calculus and is often used to model continuous growth/decay:

$$
f(x) = a \cdot e^{kx}
$$

For a positive initial value, the continuous rate $k>0$ gives growth and $k<0$ gives decay. The per-unit factor is $e^k$.

---

### 2.5.5 📖 Percentage Change and Growth Factor

For $f(x) = a \cdot b^x$, the base $b$ is called the **growth factor**:

$$
b = 1 + r
$$

<a id="fix-2-06"></a>

For a positive initial value, $r$ is the fractional change per unit input, expressed as a decimal. We need $1+r>0$.

- Growth requires $r>0$. Decay requires $-1<r<0$.
- At $r=0$ the value stays constant. At $r=-1$ the base is zero, so the usual real exponential model does not apply.

**Example:** A population grows by $5\%$ per year → $r = 0.05$, $b = 1.05$, model: $P(t) = P_0 \cdot (1.05)^t$.  
If it decays by $5\%$ per year → $r = -0.05$, $b = 0.95$, model: $P(t) = P_0 \cdot (0.95)^t$.

---

### 2.5.6 🔄 Equivalent Forms in Context

If $d$ represents days, $f(d) = 2^d$ means **doubling every day**. An equivalent form:

$$
f(d) = (2^7)^{d/7} = 128^{d/7}
$$

shows that the output is multiplied by 128 each week.

---

## 🔹 TOPIC 2.6 — Competing Function Model Validation

### 2.6.1 📌 Comparing and Validating Models

Fit competing models to the same observations. Compare the residual plots and check whether each model makes sense in context.

**How to choose:**
- Context clues
- Residual plot analysis

---

### 2.6.2 📉 Residual Analysis

<a id="fix-2-08"></a>

The residual $e=y-\hat y$ is the observed value minus the prediction. Plot input on the horizontal axis and residual on the vertical axis. A positive residual means underestimation, a negative residual means overestimation, and $\lvert e\rvert$ measures the size of the error.

If sales were 12 units and the forecast was 15, the residual is $-3$, an overestimate of 3 units. Overestimating demand for perishable goods can increase waste. Underestimating demand can be more costly when shortages matter. Random scatter around zero supports a model. A systematic arc or trend suggests revisiting it.

---

### 2.6.3 📋 Quick Decision Guide

- **Linear:** Output changes by a constant amount over equal input intervals.
- **Exponential:** Output changes by a constant factor over equal input intervals.
- **Quadratic:** The rate of change itself changes linearly.

<a id="fix-2-07"></a>

### 2.6.4 Compare regressions on the same data

Enter the $x,y$ columns. Run a linear regression and a quadratic regression. Subtract each fitted value from the observed $y$.

| $x$ | $y$ | Linear $3x$ | Residual | Quadratic $x^2+1$ | Residual |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 1 | 0 |
| 1 | 2 | 3 | −1 | 2 | 0 |
| 2 | 5 | 6 | −1 | 5 | 0 |
| 3 | 10 | 9 | 1 | 10 | 0 |

![Linear residuals form an arc while quadratic residuals are zero](figures/residuals.svg)

The positive residuals at the ends and negative residuals in the middle reveal curvature missing from the linear fit. The quadratic fits all four points. The successive output ratios vary, so a simple exponential cannot fit all four exactly. Four observations provide limited evidence for extrapolation.

---

## 🔹 TOPIC 2.7 — Composition of Functions

### 2.7.1 📌 Definition of Composition

If $f$ and $g$ are functions, the composition $f \circ g$ is defined by:

$$
(f \circ g)(x) = f(g(x))
$$

First apply $g$ to $x$, then apply $f$ to the result.

**Domain of $f\circ g$.** Check that $x$ is in the domain of $g$ and that $g(x)$ is in the domain of $f$.

---

### 2.7.2 ⚠️ Important Properties

**Composition is not commutative:**

$$
f(g(x)) \neq g(f(x)) \quad \text{(in general)}
$$

**Identity function:** $f(x) = x$ composes trivially:

$$
g(f(x)) = f(g(x)) = g(x)
$$

---

### 2.7.3 🔄 Algebraic Composition

If $f$ and $g$ have formulas, substitute $g(x)$ into every $x$ in $f$:

**Example:** $f(x) = x^2 + 1$, $g(x) = 3x$

$$
f(g(x)) = f(3x) = (3x)^2 + 1 = 9x^2 + 1
$$

$$
g(f(x)) = g(x^2 + 1) = 3(x^2 + 1) = 3x^2 + 3
$$

Here $f(g(x)) \neq g(f(x))$.

<a id="fix-2-09"></a>

### 2.7.4 Read a table before applying the outer function

In a new example, let $g(u)=\ln u$. For $(g\circ f)(x)$, read the intermediate value and check whether it is a valid logarithm argument.

| $x$ | Tabulated $f(x)$ | $g(f(x))$ |
|---:|---:|---|
| $-2$ | $0$ | Undefined because the argument must be positive |
| $0$ | $2$ | $\ln 2$ |
| $2$ | $5$ | $\ln 5$ |

With a graph, locate the input on the horizontal axis, read its vertical coordinate, and pass that value to the outer function.

---

### 2.7.5 ✂️ Decomposing a Function

A complex function can be written as a composition of simpler functions.

**Example:** $h(x) = \sqrt{2^x + 1}$

Let $f(x) = \sqrt{x}$, $g(x) = x + 1$, $k(x) = 2^x$

Then $h(x) = f(g(k(x)))$.

---

### 2.7.6 📐 Transformations as Compositions

- Horizontal/vertical shifts: compose with $g(x) = x + k$
- Horizontal/vertical dilations: compose with $g(x) = kx$

---

## 🔹 TOPIC 2.8 — Inverse Functions

### 2.8.1 📌 Definition of Inverse

A function $f$ is **invertible** on a given domain if each output corresponds to exactly one input (i.e., it is one-to-one; passes the horizontal line test).

<a id="fix-2-10"></a>

**How to justify a decision from the graph**

- In [2024 Q1](https://apcentral.collegeboard.org/media/pdf/ap24-frq-precalculus.pdf), the graph contains $(-3,1)$ and $(0,1)$. Reversing those pairs would assign two outputs to input 1. The original function has no inverse on the given domain.
- In [2026 Q1](https://apcentral.collegeboard.org/media/pdf/ap26-frq-precalculus.pdf), the graph increases strictly throughout its domain from $(-3,-2)$ to $(3,9)$. No two points share a vertical coordinate, so the function is invertible. The key evidence is strict increase across the whole domain.

$$
f^{-1}(b) = a \quad \text{if and only if} \quad f(a) = b
$$

The inverse function $f^{-1}$ maps outputs back to inputs. If $f$ contains the ordered pair $(a, b)$, then $f^{-1}$ contains $(b, a)$.

---

### 2.8.2 🔑 Key Properties

**Composition property:** A function and its inverse compose to the identity:

<a id="fix-2-11"></a>

- $f^{-1}(f(x))=x$ for $x$ in the domain of $f$.
- $f(f^{-1}(y))=y$ for $y$ in the range of $f$.

For example, $f(x)=2^x$ accepts $x=-1$, while its inverse $f^{-1}(y)=\log_2y$ cannot accept $y=-1$.

**Domain and range swap:**
- Domain of $f$ = Range of $f^{-1}$
- Range of $f$ = Domain of $f^{-1}$

---

### 2.8.3 📊 Three Ways to Find an Inverse

| Method | Operation |
|:------:|:---------:|
| **Numerical** | Reverse input-output pairs: $(a, b) \to (b, a)$ |
| **Graphical** | Reflect across $y = x$ (the identity line) |
| **Algebraic** | Swap $x$ and $y$, then solve for $y$ |

**Example (algebraic):** Find the inverse of $f(x) = 2x + 3$.

1. Write $y = 2x + 3$
2. Swap $x$ and $y$: $x = 2y + 3$
3. Solve for $y$: $x - 3 = 2y \implies y = \frac{x - 3}{2}$
4. So $f^{-1}(x) = \frac{x - 3}{2}$

Check: $f(f^{-1}(x)) = 2\left(\frac{x-3}{2}\right) + 3 = x - 3 + 3 = x$ ✓

---

### 2.8.4 ⚠️ Notes

<a id="fix-2-12"></a>

- Restricting $f(x)=x^2$ to $x\ge0$ gives inverse $\sqrt{x}$. Restricting to $x\le0$ gives inverse $-\sqrt{x}$. Both inverses have domain $[0,\infty)$. At input 9 they recover 3 and $-3$, respectively.
- Contextual restrictions may also affect the applicability of the inverse.

---

## 🔹 TOPIC 2.9 — Logarithmic Expressions

### 2.9.1 📌 Definition of Logarithm

$$
\log_b c = a \quad \iff \quad b^a = c
$$

<a id="fix-2-13"></a>

$\log_b c$ answers the question “To what power must we raise $b$ to get $c$?” Since $4^{1/2}=2$, the value of $\log_4 2$ is $1/2$. Exponents can be fractions.

Here:
- $b$ = base ($b > 0$, $b \neq 1$)
- $c$ = argument (must satisfy $\mathbf{c > 0}$, otherwise the logarithm is undefined)
- $a$ = logarithm value

---

### 2.9.2 📋 Common Logarithms

- The common logarithm $\log x=\log_{10}x$ uses base 10.
- The natural logarithm $\ln x=\log_e x$ uses base $e$.

---

### 2.9.3 📊 Logarithmic Scale

On a logarithmic scale, each unit represents a **multiplicative change** in the base.

For a base-10 logarithmic scale:

$$
\ldots, 0, 1, 2, 3, \ldots \quad \text{corresponds to} \quad 10^0, 10^1, 10^2, 10^3, \ldots
$$

i.e., $1, 10, 100, 1000, \dots$

**Example:** $\log_{10} 1000 = 3$ because $10^3 = 1000$

**Example:** $\log_2 32 = 5$ because $2^5 = 32$

**Example:** $\log_3 \frac{1}{9} = -2$ because $3^{-2} = \frac{1}{9}$

---

## 🔹 TOPIC 2.10 — Inverses of Exponential Functions

### 2.10.1 📌 Logarithmic Function = Inverse of Exponential

The exponential function $f(x) = b^x$ and the logarithmic function $g(x) = \log_b x$ are inverses of each other:

$$
f(g(x))=b^{\log_b x}=x,\qquad x>0
$$

$$
g(f(x))=\log_b(b^x)=x,\qquad x\in\mathbb R
$$

---

### 2.10.2 📐 General Form of a Logarithmic Function

$$
f(x) = a \cdot \log_b x
$$

where $b > 0$, $b \neq 1$, $a \neq 0$.

---

### 2.10.3 🔄 Inverse Relationship in Changes

<a id="fix-2-14"></a>

| Exponential $y=b^x$ | Logarithmic $y=\log_b x$ |
|---|---|
| Increasing the input by $h$ multiplies the output by $b^h$ | Multiplying a positive input by $b^h$ adds $h$ to the output |
| Adding 3 to the input of $2^x$ multiplies its output by 8 | Multiplying the input of $\log_2 x$ by 8 adds 3 to its output |

---

### 2.10.4 📊 Graphical Relationship

The graphs of $g(x) = b^x$ and $f(x) = \log_b x$ are symmetric about the line $y = x$:

- If $(s, t)$ lies on the exponential graph, then $(t, s)$ lies on the logarithmic graph.

---

## 🔹 TOPIC 2.11 — Logarithmic Functions

### 2.11.1 📌 Key Features

$$
f(x) = a \cdot \log_b x
$$

> **Note about the sign of $a$:** The discussion below assumes $a > 0$ (common in modeling).  
> If $a < 0$, the graph is reflected across the $x$-axis: monotonicity and concavity reverse (increasing becomes decreasing, and concavity flips).

| Feature | $a>0$, $b>0$ and $b\ne1$ |
|:-------:|:-----------------------------------:|
| **Domain** | $x > 0$ (positive reals) |
| **Range** | all real numbers $\mathbb{R}$ |
| **Monotonicity** | Always increasing ($b>1$) or always decreasing ($0<b<1$) |
| **Concavity** | Always concave down ($b>1$) or concave up ($0<b<1$) |
| **Extrema** | None on the natural domain. Check included endpoints after restriction. |
| **Inflection points** | None |

---

### 2.11.2 📐 End Behavior and Asymptotes (when $a > 0$)

Logarithmic functions have a **vertical asymptote** at $x = 0$:

$$
\lim_{x \to 0^+} \log_b x = \begin{cases} -\infty & (b > 1) \\ \infty & (0 < b < 1) \end{cases}
$$

$$
\lim_{x \to \infty} \log_b x = \begin{cases} \infty & (b > 1) \\ -\infty & (0 < b < 1) \end{cases}
$$

---

### 2.11.3 🔄 How to Recognize a Logarithmic Function

If the additive transformation $g(x) = f(x + k)$ causes the input to change proportionally over equal output intervals, then $f$ is logarithmic.

---

## 🔹 TOPIC 2.12 — Logarithmic Function Manipulation

<a id="fix-2-15"></a>

### 2.12.1 📌 Three Core Properties of Logarithms

Use $b>0,b\ne1$. Splitting a product or quotient into separate logarithms requires both arguments to be positive. Check the domain before bringing down an exponent.

**Keeping both roots.** For $x\ne0$, $\log_b(x^2)=2\log_b\lvert x\rvert$. For example, $\log_2(x^2)=4$ gives $x^2=16$, so $x=\pm4$. Replacing the left side by $2\log_2 x$ would lose the negative root.

#### 1️⃣ Product Property (Product becomes Sum)

$$
\log_b(xy) = \log_b x + \log_b y
$$

**Graphical meaning:** A **horizontal dilation** of a logarithmic function is equivalent to a **vertical shift**:

$$
\log_b(kx) = \log_b k + \log_b x = a + \log_b x \quad \text{where } a = \log_b k
$$

#### 2️⃣ Power Property (Exponent becomes Factor)

$$
\log_b(x^n) = n \cdot \log_b x
$$

**Graphical meaning:** Raising the input to a power is equivalent to a **vertical stretch**:

$$
\log_b(x^k) = k \cdot \log_b x
$$

#### 3️⃣ Change of Base Formula

$$
\log_b x = \frac{\log_a x}{\log_a b}
$$

where $a > 0$, $a \neq 1$.

**Meaning:** All logarithmic functions are **vertical stretches** of each other.

---

### 2.12.2 🌐 Natural Logarithm

$$
\ln x = \log_e x
$$

$\ln x$ is the logarithm with base $e$.

---

**Example (Product Property):** $\log_2(8 \cdot 4) = \log_2 8 + \log_2 4 = 3 + 2 = 5$

Check: $8 \cdot 4 = 32$, $\log_2 32 = 5$ ✓

**Example (Power Property):** $\log_3(9^4) = 4 \cdot \log_3 9 = 4 \cdot 2 = 8$

Check: $9^4 = 6561$, $\log_3 6561 = 8$ (because $3^8 = 6561$) ✓

**Example (Change of Base):** $\log_2 5 = \frac{\log_{10} 5}{\log_{10} 2} \approx \frac{0.6990}{0.3010} \approx 2.322$

---

## 🔹 TOPIC 2.13 — Exponential and Logarithmic Equations and Inequalities

### 2.13.1 📌 Strategy for Solving Equations

Use properties of exponents, logarithms, and the **inverse relationship** between exponentials and logs:

$$
b^{\log_b x} = x \quad \text{and} \quad \log_b(b^x) = x
$$

---

### 2.13.2 🔑 Common Methods

**Method 1: Take a logarithm** — for exponential equations

$$
a^x = b \implies \ln(a^x) = \ln b \implies x \ln a = \ln b \implies x = \frac{\ln b}{\ln a}
$$

**Method 2: Exponentiate** — for logarithmic equations

$$
\log_b x = c \implies x = b^c
$$

---

### 2.13.3 ⚠️ Check for Extraneous Solutions

After solving, always check that the solution satisfies the domain restrictions of the original equation (argument $>0$, base $>0$ and $\neq 1$).

---

**Example 1 (exponential equation):** Solve $3^{x+1} = 27$

$$
3^{x+1} = 27 = 3^3 \implies x + 1 = 3 \implies x = 2
$$

**Example 2 (exponential – take log):** Solve $2^x = 10$

$$
2^x = 10 \implies \ln(2^x) = \ln 10 \implies x \ln 2 = \ln 10 \implies x = \frac{\ln 10}{\ln 2} \approx 3.322
$$

**Example 3 (logarithmic equation):** Solve $\log_2(x + 1) = 3$

$$
\log_2(x + 1) = 3 \implies x + 1 = 2^3 = 8 \implies x = 7
$$

Check: $\log_2(7 + 1) = \log_2 8 = 3$ ✓

**Example 4 (substitution, discard extraneous root):** Solve $e^{2x} - e^x - 12 = 0$

Let $u = e^x > 0$; the equation becomes

$$
u^2 - u - 12 = (u-4)(u+3) = 0 \implies u = 4 \quad \text{or} \quad u = -3
$$

Since $u = e^x > 0$, discard $u = -3$; then $e^x = 4$, so the only real solution is $x = \ln 4$. Check: $e^{2\ln 4} - e^{\ln 4} - 12 = 16 - 4 - 12 = 0$ ✓. After substituting, check each root against the new variable's range rather than accepting both.

---

### 2.13.4 📐 Solving Inequalities

The key is to use the **monotonicity** of exponential and logarithmic functions, while respecting domain restrictions.

#### 🔹 Exponential Inequalities

**Steps:**
1. Express both sides with the same base, or take a logarithm.
2. Determine whether the base $b$ is $>1$ or $0<b<1$.
   - If $b > 1$ (increasing), the inequality sign stays the same.
   - If $0 < b < 1$ (decreasing), the inequality sign reverses.

**Example 4 (exponential inequality, $b>1$):** Solve $2^x > 5$

Since $2 > 1$, the function is increasing. Take $\log_2$ of both sides (or $\ln$):

$$
2^x > 5 \implies \log_2(2^x) > \log_2 5 \implies x > \log_2 5
$$

or $x > \frac{\ln 5}{\ln 2} \approx 2.322$.

**Example 5 (exponential inequality, $0<b<1$):** Solve $\left(\frac{1}{2}\right)^x \geq 8$

Base $b = 0.5 < 1$, so the function is decreasing. Taking $\log_{0.5}$ reverses the inequality:

$$
\left(\frac{1}{2}\right)^x \geq 8 \implies \log_{0.5}\left(\left(\frac{1}{2}\right)^x\right) \leq \log_{0.5} 8 \implies x \leq \log_{0.5} 8
$$

Compute $\log_{0.5} 8 = \frac{\ln 8}{\ln 0.5} = \frac{\ln 8}{-\ln 2} = -3$, so $x \leq -3$.

#### 🔹 Logarithmic Inequalities

<a id="fix-2-16"></a>

**Steps:**
1. Determine the domain (argument $>0$).
2. Write both sides as logarithms with the same base, using the monotonicity of the log function.
3. For logarithms with the same base, keep the inequality direction if $b>1$. Reverse it if $0<b<1$ because the logarithm is decreasing.
4. Intersect the result with the original domain. Use Example 7 to check the reversal and endpoints.

**Example 6 (log inequality, $b>1$):** Solve $\log_2(x - 1) < 3$

Domain: $x - 1 > 0 \implies x > 1$.  
Base $2 > 1$, so $\log_2$ is increasing; the inequality direction stays:

$$
\log_2(x - 1) < 3 \implies x - 1 < 2^3 = 8 \implies x < 9
$$

Intersect with domain $x > 1$: $1 < x < 9$.

**Example 7 (log inequality, $0<b<1$):** Solve $\log_{0.5}(x + 2) \geq -1$

Domain: $x + 2 > 0 \implies x > -2$.  
Base $0.5 < 1$, so $\log_{0.5}$ is decreasing; the inequality reverses when we exponentiate:

$$
\log_{0.5}(x + 2) \geq -1 \implies x + 2 \leq (0.5)^{-1} = 2 \implies x \leq 0
$$

Intersect with domain $x > -2$: $-2 < x \leq 0$.

---

### 2.13.5 📐 Inverse of Transformed Forms

Inverse of a transformed exponential:

<a id="fix-2-17"></a>

Let $a\ne0,\ b>0,\ b\ne1$. Starting with $y=ab^{x-h}+k$, subtract $k$, divide by $a$, take the logarithm, then add $h$. Relabel the input to get

$$
f^{-1}(x)=h+\log_b\left(\frac{x-k}{a}\right),\qquad \frac{x-k}{a}>0.
$$

For $a>0$ the inverse requires $x>k$. For $a<0$ it requires $x<k$. For example, $f(x)=3-2\cdot5^x$ has inverse $\log_5((3-x)/2)$ with domain $x<3$.

For $g(x)=a\log_b(x-h)+k$ the original domain is $x>h$. Its inverse $g^{-1}(x)=h+b^{(x-k)/a}$ accepts all real inputs.

---

## 🔹 TOPIC 2.14 — Logarithmic Function Context and Data Modeling

### 2.14.1 📌 Applications of Logarithmic Models

As inverses of exponential functions, logarithms model situations where the **input changes proportionally** and the **output changes by equal amounts**.

**Real-world applications:**
- Sound intensity (decibels)
- Earthquake magnitude (Richter scale)
- pH (acidity)
- Human working memory

---

### 2.14.2 📊 How to Build a Logarithmic Model

1. **From proportionality and zero point**
2. **From two points:** solve a system of equations
3. **Via transformations:** apply transformations to $f(x) = a \cdot \log_b x$
4. **Using regression:** logarithmic regression on a calculator

---

### 2.14.3 🔑 Importance of Natural Logarithms in Modeling

$$
\ln x = \log_e x
$$

Natural logarithms are widely used in scientific modeling and often simplify calculations.

<a id="fix-2-18"></a>

### 2.14.4 Fit two points and solve in both directions

Using $(1,3)$ and $(4,7)$ in $y=a+b\log_2x$ with $x>0$ gives $3=a+b\log_21$ and $7=a+b\log_24$. Thus $a=3,\ b=2$.

- Predict the output. At $x=8$, $y=3+2\cdot3=9$.
- Recover the input. Setting $y=11$ gives $\log_2x=4$, so $x=16$, a valid positive input.
- Check the change. Doubling the input from 8 to 16 increases the output by 2.

---

## 🔹 TOPIC 2.15 — Semi-log Plots

### 2.15.1 📌 What is a Semi-log Plot?

<a id="fix-2-19"></a>

In this course the horizontal axis stays linear and the **vertical axis** has a logarithmic scale of base $n>1$. Only positive outputs can be plotted directly. Equal vertical steps represent equal multiplicative factors in the original outputs.

**Core idea:** If the data follow an exponential relationship, they appear **linear** on a semi-log plot.

---

### 2.15.2 🎯 Using Semi-log Plots to Identify Exponential Models

<a id="fix-2-20"></a>

If $(x,\log_n y)$ lies near a line with nonzero slope across the data, an exponential model $y=ab^x$ is plausible. A straight trend only at large inputs can suggest a vertical shift.

For $y=2^x+3$, $\log_n y=x\log_n2+\log_n(1+3/2^x)$. The final term approaches zero as $x$ grows, so the graph approaches a line. If the shift of 3 is known, plotting $\log_n(y-3)$ against $x$ gives an exact line.

---

### 2.15.3 🔄 Linearization

For $y=ab^x$, use $a>0,b>0,b\ne1$ and a vertical scale of base $n>1$.

$$
\log_n y = \log_n(a \cdot b^x) = \log_n a + x \cdot \log_n b
$$

Let $Y = \log_n y$. Then:

$$
Y = (\log_n b) \cdot x + \log_n a
$$

This is a **linear function** of $x$:
- Slope $m = \log_n b$
- Intercept $b_{\text{lin}} = \log_n a$

> From $Y=mx+c$, recover $a=n^c,\ b=n^m$. The algebraic change-of-base identity also permits $0<n<1$. For these plots use $n>1$.

> **Note:** Any convenient base $n>0,\ n\ne1$ may be used; $n=10$ and $n=e$ are common. Changing $n$ changes the slope and intercept but does not affect the fact that the relationship is linear.

---

**Example:** Data points $(1, 5), (2, 10), (3, 20), (4, 40)$

Take $\log_{10}$:

| $x$ | $y$ | $\log_{10} y$ |
|:---:|:---:|:-------------:|
| $1$ | $5$ | $0.6990$ |
| $2$ | $10$ | $1.0000$ |
| $3$ | $20$ | $1.3010$ |
| $4$ | $40$ | $1.6021$ |

<a id="fix-2-21"></a>

The original outputs double each step and $y=5$ at $x=1$, giving the exact model $y=2.5\cdot2^x$. Its linearization is

$$
\log_{10}y=(\log_{10}2)x+\log_{10}2.5\approx0.3010x+0.3979.
$$

The final coefficients are rounded. Use the exact expression when recovering the model or calculating predictions.

---

## 📊 Unit 2 Quick Reference

| Category | Formula |
|:--------:|:-------:|
| **Arithmetic sequence** | $a_n = a_0 + d \cdot n$ (starting at term $0$) |
| **Geometric sequence** | $g_n = g_0 \cdot r^n$ |
| **Linear function** | $f(x) = mx + b$ |
| **Exponential function** | $f(x) = a \cdot b^x$ |
| **Logarithm definition** | $\log_b c = a \iff b^a = c$ (argument $c>0$) |
| **Logarithmic function** | $f(x) = a \cdot \log_b x$ |
| **Product property (exponents)** | $b^m \cdot b^n = b^{m+n}$ |
| **Power property (exponents)** | $(b^m)^n = b^{mn}$ |
| **Log of a product** | $\log_b(xy)=\log_bx+\log_by$ for $x,y>0$ |
| **Log of a power** | $\log_b(x^n)=n\log_bx$ for $x>0$. For $x\ne0$, $\log_b(x^2)=2\log_b\lvert x\rvert$ |
| **Change of base** | $\log_b x=\dfrac{\log_a x}{\log_a b}$ for $a,b>0$, $a\ne1$, $b\ne1$, $x>0$; commonly $\ln x/\ln b$ |
| **Inverse identities** | $b^{\log_b x}=x$ requires $x>0$, while $\log_b(b^x)=x$ holds for all real $x$ |
| **Semi-log linearization** | $\log_n y=(\log_n b)x+\log_n a$ for $a,b,y>0,\ n>1$ |
| **Natural base** | $e \approx 2.718$, $\ln x = \log_e x$ |
