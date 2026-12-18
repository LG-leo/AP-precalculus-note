# 📦 UNIT 4: Functions Involving Parameters, Vectors, and Matrices

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories

> **⚠️ Important Note**: Unit 4 consists of **Additional Topics Available to Schools**, and is **NOT assessed on the AP Exam**. Schools may decide whether to teach it based on local requirements.

---

## 🔹 TOPIC 4.1 — Parametric Functions

### 4.1.1 Core Concept

A **parametric function** maps an input (the parameter $t$) to an output ordered pair:

$$
f(t) = (x(t),\; y(t))
$$

<a id="fix-4-01"></a>

- Both coordinate functions $x(t)$ and $y(t)$ depend on the same parameter $t$, often time.
- The components may be related. For example, $x=t,\ y=2t$ always satisfy $y=2x$.
- Trace points in order of increasing $t$ and mark the direction. Between sampled points the parametric rule determines the path.

### 4.1.2 Generating a Numerical Table

Given parameter values $t_i$ within the domain, a numerical table can be generated:

$$
(x_i, y_i) = (x(t_i),\; y(t_i))
$$

### 4.1.3 Domain and Graph

$$
\text{domain}(f) = \{t \in \mathbb{R} \mid t \text{ is meaningful}\}
$$

- The domain is often restricted, resulting in start and end points on the graph
- The graph of a parametric function **may fail the vertical line test**, yet it is still a function (because each $t$ uniquely determines an $(x,y)$ pair)

### 4.1.4 📌 Example

> **Example**: Given $f(t) = (t^2,\; t+1)$, $t \in [0, 3]$
>
> | $t$ | $(x(t), y(t))$ |
> |:---:|:--------------:|
> | $0$ | $(0, 1)$ |
> | $1$ | $(1, 2)$ |
> | $2$ | $(4, 3)$ |
> | $3$ | $(9, 4)$ |
>
> These points trace out a parabolic arc in order of increasing $t$.

---

## 🔹 TOPIC 4.2 — Parametric Functions Modeling Planar Motion

### 4.2.1 Core Concept

Parametric functions can be used to model the **motion of a particle in the plane**:

$$
f(t) = (x(t),\; y(t))
$$

- The graph represents the **position** of the particle at time $t$
- $x(t)$: horizontal position component; $y(t)$: vertical position component

### 4.2.2 Key Features

| Feature | Method |
|---------|--------|
| Horizontal extrema | Max/min values of $x(t)$ |
| Vertical extrema | Max/min values of $y(t)$ |
| $x$-intercept(s) | Solve $y(t)=0$ for $t$, then substitute into $x(t)$ to get the $x$-coordinate |
| $y$-intercept(s) | Solve $x(t)=0$ for $t$, then substitute into $y(t)$ to get the $y$-coordinate |

### 4.2.3 📌 Example

<a id="fix-4-02"></a>

> **Example**: $f(t) = (\cos t,\; \sin t)$, $t \in [0, 2\pi]$
>
> - $x(t)$ reaches its maximum 1 at both $t=0$ and $t=2\pi$, and its minimum $-1$ at $t=\pi$. The same rightmost point $(1,0)$ is visited twice.
> - $y(t)$ max $= 1$ (at $t=\frac{\pi}{2}$), min $= -1$ (at $t=\frac{3\pi}{2}$)
> - $x$-intercept: $y(t)=0 \Rightarrow \sin t = 0 \Rightarrow t=0,\pi,2\pi$, giving points $(1,0)$ and $(-1,0)$
> - $y$-intercept: $x(t)=0 \Rightarrow \cos t = 0 \Rightarrow t=\frac{\pi}{2},\frac{3\pi}{2}$, giving points $(0,1)$ and $(0,-1)$

---

## 🔹 TOPIC 4.3 — Parametric Functions and Rates of Change

### 4.3.1 Direction of Motion Analysis

As the parameter $t$ increases, the direction of the particle's motion is determined by the monotonicity of $x(t)$ and $y(t)$:

$$
\begin{aligned}
x(t) \text{ increases as } t \text{ increases} &\Rightarrow \text{moving right} \\
x(t) \text{ decreases as } t \text{ increases} &\Rightarrow \text{moving left} \\
y(t) \text{ increases as } t \text{ increases} &\Rightarrow \text{moving up} \\
y(t) \text{ decreases as } t \text{ increases} &\Rightarrow \text{moving down}
\end{aligned}
$$

### 4.3.2 Average Rate of Change

On the interval $[t_1, t_2]$:

$$
\text{AROC}_x = \frac{x(t_2) - x(t_1)}{t_2 - t_1}
$$

$$
\text{AROC}_y = \frac{y(t_2) - y(t_1)}{t_2 - t_1}
$$

<a id="fix-4-03"></a>

When $\text{AROC}_x\ne0$, the **secant slope between the two endpoint positions** is the vertical average rate divided by the horizontal average rate.

$$
\text{slope} = \frac{y(t_2) - y(t_1)}{x(t_2) - x(t_1)} = \frac{\text{AROC}_y}{\text{AROC}_x}
$$

### 4.3.3 Different Parametrizations of the Same Curve

The same planar curve can be traversed in different directions and at different speeds using different parametric functions.

<a id="fix-4-04"></a>

Even a single parametrization can visit the same point twice in opposite directions. For $(x(t),y(t))=(t^2,0)$, times $-1$ and 1 both give $(1,0)$. Near $-1$ the horizontal coordinate decreases as time increases, so the particle moves left. Near 1 it moves right.

### 4.3.4 📌 Example

> **Example**: $f(t) = (t,\; t^2)$, $t \in [0, 2]$
>
> On $[0, 2]$: $x(t)$ increases from $0$ to $2$ (moving right), $y(t)$ increases from $0$ to $4$ (moving up), so the particle moves up and to the right.
>
> Average rates of change: $\text{AROC}_x = \frac{2-0}{2-0}=1$, $\text{AROC}_y = \frac{4-0}{2-0}=2$
>
> The secant slope over $[0,2]$ is $2/1=2$. The secant slopes over $[0,1]$ and $[1,2]$ are 1 and 3. The value 2 describes the endpoint comparison only.

---

## 🔹 TOPIC 4.4 — Parametrically Defined Circles and Lines

### 4.4.1 Unit Circle (Counterclockwise)

Starting at $(1,0)$, one full counterclockwise revolution around the origin:

$$
(x(t),\; y(t)) = (\cos t,\; \sin t), \quad 0 \leq t \leq 2\pi
$$

### 4.4.2 Arbitrary Circle/Ellipse (After Transformations)

Transformations can produce circles or ellipses with any center and radii:

$$
(x(t),\; y(t)) = (h + a\cos t,\; k + b\sin t)
$$

- $(h, k)$: center
- $a > 0$: horizontal semi-axis length; $b > 0$: vertical semi-axis length
- If $a = b$, it is a circle; if $a \neq b$, it is an ellipse

### 4.4.3 Parametrization of a Line Segment

The line segment from $(x_1, y_1)$ to $(x_2, y_2)$:

$$
(x(t),\; y(t)) = (x_1 + \Delta x \cdot t,\; y_1 + \Delta y \cdot t), \quad t \in [0,1]
$$

where $\Delta x = x_2 - x_1$, $\Delta y = y_2 - y_1$.

More generally:

$$
(x(t),\; y(t)) = (x_1 + v_x t,\; y_1 + v_y t)
$$

where $v_x$ and $v_y$ are the rates of change of $x$ and $y$ with respect to $t$.

### 4.4.4 📌 Example

> **Example**: Write the parametric equation of a circle centered at $(2, -1)$ with radius $3$.
>
> $$
> (x(t), y(t)) = (2 + 3\cos t,\; -1 + 3\sin t), \quad 0 \leq t \leq 2\pi
> $$
>
> **Example**: Parametrize the line segment from $(1,2)$ to $(5,6)$.
>
> $$
> (x(t), y(t)) = (1 + 4t,\; 2 + 4t), \quad 0 \leq t \leq 1
> $$

---

## 🔹 TOPIC 4.5 — Implicitly Defined Functions

### 4.5.1 Core Concept

An equation involving two variables can implicitly define one or more functions:

$$
F(x, y) = 0
$$

### 4.5.2 Solving for Explicit Form

Solving the equation for one of the variables yields an explicit function:

$$
y = f(x) \quad \text{or} \quad x = g(y)
$$

The graph of the solved function is part of or all of the graph of the original equation.

### 4.5.3 Covariation Analysis

<a id="fix-4-05"></a>

Choose two distinct points on the same branch. If $\Delta x\ne0$, the ratio $\Delta y/\Delta x$ is the **slope of the secant through those points**.

- Between the two points, a positive quotient means the two coordinates change in the same direction; a negative quotient means opposite directions.
- If $\Delta y=0$ and $\Delta x\ne0$, the secant is horizontal. A horizontal segment requires $y$ to remain constant throughout the segment.
- If $\Delta x=0$ and $\Delta y\ne0$, the secant is vertical and $\Delta y/\Delta x$ is undefined. A vertical segment requires $x$ to remain constant throughout the segment.

**Counterexample.** On $y=x^2$, the points $(-h,h^2)$ and $(h,h^2)$ have equal heights for any $h>0$, however small. The secant is horizontal, but the intervening point $(0,0)$ lies below it. Exchange the coordinates for a vertical secant example.

### 4.5.4 📌 Example

> **Example**: $x^2 + y^2 = 25$
>
> Solving for $y$: $y = \pm\sqrt{25 - x^2}$, domain $x \in [-5, 5]$
>
> This defines **two** functions (the upper and lower semicircles).
>
> Near the point $(3,4)$: as $x$ increases, $y$ decreases ($\frac{\Delta y}{\Delta x} < 0$).

---

## 🔹 TOPIC 4.6 — Conic Sections

### 4.6.1 Parabola

Vertex at $(h, k)$, $a \neq 0$:

**Opening up/down**:

$$
y - k = a(x - h)^2
$$

- $a > 0$: opens upward
- $a < 0$: opens downward

**Opening left/right**:

$$
x - h = a(y - k)^2
$$

- $a > 0$: opens to the right
- $a < 0$: opens to the left

### 4.6.2 Ellipse

Center at $(h, k)$, horizontal radius $a > 0$, vertical radius $b > 0$:

$$
\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = 1
$$

<a id="fix-4-06"></a>

- When $a=b>0$, the curve is a circle, a special case of an ellipse with equal semiaxes.
- $a$: horizontal semi-axis length; $b$: vertical semi-axis length

### 4.6.3 Hyperbola

Center at $(h, k)$, $a > 0$, $b > 0$:

**Opening left and right**:

$$
\frac{(x - h)^2}{a^2} - \frac{(y - k)^2}{b^2} = 1
$$

- $a$: length of the transverse semi-axis (distance from center to vertex)
- $b$: length of the conjugate semi-axis

*Asymptotes*: $y - k = \pm\frac{b}{a}(x - h)$

**Opening up and down**:

$$
\frac{(y - k)^2}{a^2} - \frac{(x - h)^2}{b^2} = 1
$$

- $a$: length of the transverse semi-axis (distance from center to vertex)
- $b$: length of the conjugate semi-axis

*Asymptotes*: $y - k = \pm\frac{a}{b}(x - h)$

### 4.6.4 📌 Example

> **Example**: Identify the graph of $\frac{(x-1)^2}{4} + \frac{(y+2)^2}{9} = 1$.
>
> This is an ellipse, center $(1,-2)$, $a=2$ (horizontal radius), $b=3$ (vertical radius).
>
> **Example**: What is $y - 3 = 2(x + 1)^2$?
>
> This is a parabola, vertex $(-1, 3)$, opening upward.

---

## 🔹 TOPIC 4.7 — Parametrization of Implicitly Defined Functions

### 4.7.1 Core Idea

A parametrization $(x(t), y(t))$ satisfies an implicit equation: substituting $x(t)$ and $y(t)$ into the equation holds true for every value of $t$ in the domain.

### 4.7.2 Parametrization of Explicit Functions

If $y = f(x)$, it can be parametrized as:

$$
(x(t), y(t)) = (t,\; f(t))
$$

If $f$ is invertible, its inverse can be parametrized as:

$$
(x(t), y(t)) = (f(t),\; t)
$$

### 4.7.3 Parametrization of Conic Sections

**Ellipse** (center $(h,k)$, radii $a>0, b>0$):

$$
(x(t), y(t)) = (h + a\cos t,\; k + b\sin t), \quad 0 \leq t \leq 2\pi
$$

**Hyperbola** (opening left and right, center $(h,k)$, $a>0, b>0$):

$$
(x(t), y(t)) = (h + a\sec t,\; k + b\tan t), \quad 0 \leq t \leq 2\pi,\; t \neq \frac{\pi}{2}, \frac{3\pi}{2}
$$

> ⚠️ Note: $\sec t$ and $\tan t$ are undefined at $t = \frac{\pi}{2}$ and $t = \frac{3\pi}{2}$; these points must be excluded.

**Hyperbola** (opening up and down, center $(h,k)$, $a>0, b>0$):

<a id="fix-4-07"></a>

Keep the notation from 4.6. The vertical transverse semiaxis has length $a$ and the horizontal conjugate semiaxis has length $b$.

$$
(x(t),y(t))=(h+b\tan t,\ k+a\sec t),\quad 0\le t\le2\pi,\quad t\ne\pi/2,3\pi/2.
$$

Substitution gives $\frac{(y-k)^2}{a^2}-\frac{(x-h)^2}{b^2}=\sec^2t-\tan^2t=1$. For $a=2,b=3$, the times $t=0,\pi$ yield the vertices $(h,k+2)$ and $(h,k-2)$, respectively.

### 4.7.4 📌 Example

> **Example**: Parametrize $y = x^2$, $x \in [-2, 2]$
>
> $$
> (x(t), y(t)) = (t,\; t^2), \quad -2 \leq t \leq 2
> $$
>
> **Example**: Parametrize $\frac{x^2}{9} + \frac{y^2}{4} = 1$
>
> $$
> (x(t), y(t)) = (3\cos t,\; 2\sin t), \quad 0 \leq t \leq 2\pi
> $$

---

## 🔹 TOPIC 4.8 — Vectors

### 4.8.1 Vector Definition

A vector is a **directed line segment**. In the plane:

$$
\overrightarrow{P_1P_2} = \langle a, b \rangle
$$

where $a = x_2 - x_1$, $b = y_2 - y_1$.

<a id="fix-4-08"></a>

**Recover components from magnitude and direction.** Measure $\theta$ counterclockwise from the positive horizontal axis. A vector of length $L>0$ has components $\langle L\cos\theta,L\sin\theta\rangle$. With length 6 and angle $150^\circ$, this gives $\langle-3\sqrt3,3\rangle$. It points up and left, and $\sqrt{27+9}=6$.

- **Tail**: $P_1$; **Head**: $P_2$
- **Zero vector**: $\langle 0, 0 \rangle$

### 4.8.2 Magnitude

$$
|\vec{v}| = \sqrt{a^2 + b^2}
$$

### 4.8.3 Scalar Multiplication

$$
k \cdot \langle a, b \rangle = \langle ka, kb \rangle
$$

For a nonzero vector, $k>0$ preserves direction and $k<0$ reverses it. If $k=0$ or the original vector is zero, the result is the zero vector, whose direction is undefined.

### 4.8.4 Vector Addition

$$
\langle a_1, b_1 \rangle + \langle a_2, b_2 \rangle = \langle a_1 + a_2, \; b_1 + b_2 \rangle
$$

Graphically: the triangle rule (head-to-tail).

### 4.8.5 Dot Product

$$
\langle a_1, b_1 \rangle \cdot \langle a_2, b_2 \rangle = a_1a_2 + b_1b_2
$$

**Geometric Interpretation**:

$$
\vec{u} \cdot \vec{v} = |\vec{u}|\,|\vec{v}|\cos\theta
$$

<a id="fix-4-09"></a>

The angle $\theta\in[0,\pi]$ requires two **nonzero vectors**. If either vector is zero, the dot product is zero but the angle is undefined.

**Perpendicularity Condition**: If the dot product of two nonzero vectors is zero, then $\vec{u} \perp \vec{v}$.

### 4.8.6 Unit Vector

A unit vector has magnitude 1. For $\vec v\ne\vec0$, the unit vector in the same direction is

$$
\hat v=\frac{\vec v}{\lVert\vec v\rVert}.
$$

Dividing $\langle3,4\rangle$ by its magnitude 5 gives $\langle3/5,4/5\rangle$. The zero vector cannot be normalized because its magnitude is zero.

### 4.8.7 Basis Vector Representation

$$
\langle a, b \rangle = a\hat{i} + b\hat{j}
$$

where $\hat{i} = \langle 1, 0 \rangle$, $\hat{j} = \langle 0, 1 \rangle$.

### 4.8.8 Law of Sines and Law of Cosines

Triangles formed by vector addition can be solved using the **Law of Sines** and the **Law of Cosines**.

### 4.8.9 📌 Example

<a id="fix-4-10"></a>

> **Example**: $\vec{u} = \langle 3, 4 \rangle$, $\vec{v} = \langle 1, -2 \rangle$
>
> $|\vec{u}| = \sqrt{3^2 + 4^2} = 5$
>
> $|\vec{v}| = \sqrt{1^2 + (-2)^2} = \sqrt{5}$
>
> $\vec{u} + \vec{v} = \langle 4, 2 \rangle$
>
> $\vec{u} \cdot \vec{v} = 3(1) + 4(-2) = 3 - 8 = -5$
>
> $\cos\theta = \frac{-5}{5 \cdot \sqrt{5}} = -\frac{1}{\sqrt{5}}$, so $\theta > 90^\circ$
>
> **Check the resultant using the angle.** Let $\theta$ be the tail-to-tail angle. In the head-to-tail triangle the interior angle is $\pi-\theta$. Since $\cos(\pi-\theta)=-\cos\theta$, the law of cosines gives
>
> $$
> \lVert u+v\rVert^2=\lVert u\rVert^2+\lVert v\rVert^2+2\lVert u\rVert\lVert v\rVert\cos\theta=25+5+2(-5)=20.
> $$
>
> The component calculation agrees, giving $\sqrt{4^2+2^2}=\sqrt{20}$.

---

## 🔹 TOPIC 4.9 — Vector-Valued Functions

> 💡 This section involves the concept of rates of change. The rigorous definition of the **velocity vector** requires derivatives from calculus; here we introduce its meaning intuitively.

### 4.9.1 Position Vector

The position of a particle can be expressed as a vector-valued function:

$$
\vec{p}(t) = x(t)\hat{i} + y(t)\hat{j} \quad \text{or} \quad \vec{p}(t) = \langle x(t), y(t) \rangle
$$

The magnitude of the position vector gives the **distance** of the particle from the origin:

$$
|\vec{p}(t)| = \sqrt{[x(t)]^2 + [y(t)]^2}
$$

### 4.9.2 Velocity Vector

The velocity vector describes how position changes over time (a rigorous definition requires calculus; here we provide an intuitive understanding):

$$
\vec{v}(t) \text{'s components reflect how fast and in which direction position changes}
$$

- If $x(t)$ increases as $t$ increases $\Rightarrow$ moving right
- If $x(t)$ decreases as $t$ increases $\Rightarrow$ moving left
- If $y(t)$ increases as $t$ increases $\Rightarrow$ moving up
- If $y(t)$ decreases as $t$ increases $\Rightarrow$ moving down

The **magnitude** of the velocity vector gives the particle's **speed**:

$$
\text{speed} = |\vec{v}(t)| = \sqrt{(\text{horizontal rate of change})^2 + (\text{vertical rate of change})^2}
$$

### 4.9.3 📌 Example

<a id="fix-4-11"></a>

> **Example**: $\vec{p}(t) = \langle 3\cos t, 2\sin t \rangle$
>
> At $t = \frac{\pi}{2}$: position $\vec{p}(\frac{\pi}{2}) = \langle 0, 2 \rangle$, distance from origin $= 2$
>
> At $t=0$, the position is $(3,0)$. Given $\vec v(0)=\langle0,2\rangle$, the instantaneous horizontal velocity component is zero. The particle moves straight up at speed 2 at that instant.
>
> Over the following interval $0<t<\pi/2$, $3\cos t$ decreases while $2\sin t$ increases, so the particle moves up and left. The motion trend over this interval must be described separately from the velocity direction at the initial instant.

---

## 🔹 TOPIC 4.10 — Matrices

### 4.10.1 Matrix Definition

An $n \times m$ matrix is an array with $n$ rows and $m$ columns.

$$
A_{n \times m} = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1m} \\ a_{21} & a_{22} & \cdots & a_{2m} \\ \vdots & \vdots & \ddots & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nm} \end{bmatrix}
$$

### 4.10.2 Matrix Multiplication

**Condition**: The number of columns in the first matrix must equal the number of rows in the second matrix.

If $A$ is $n \times p$ and $B$ is $p \times m$, then the product $C = AB$ is an $n \times m$ matrix.

$$
c_{ij} = \sum_{k=1}^{p} a_{ik} \cdot b_{kj}
$$

That is, $c_{ij}$ is the dot product of the $i$-th row of $A$ and the $j$-th column of $B$.

### 4.10.3 📌 Example

> **Example**: $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$
>
> $$
> AB = \begin{bmatrix} 1(5)+2(7) & 1(6)+2(8) \\ 3(5)+4(7) & 3(6)+4(8) \end{bmatrix} = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}
> $$

<a id="fix-4-12"></a>

**Reverse the order.** The top-left entry of the original product is $(AB)_{11}=19$. Reversing the factors gives $(BA)_{11}=5(1)+6(3)=23$. A single unequal entry proves $AB\ne BA$.

---

## 🔹 TOPIC 4.11 — The Inverse and Determinant of a Matrix

### 4.11.1 Identity Matrix

$I$ is a square matrix with $1$s on the diagonal (from top-left to bottom-right) and $0$s everywhere else:

$$
I_{2\times 2} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

Properties: $A \cdot I = A$, $I \cdot A = A$

### 4.11.2 Inverse Matrix

If $A^{-1}$ is the inverse of $A$, then:

$$
A \cdot A^{-1} = A^{-1} \cdot A = I
$$

### 4.11.3 Inverse of a $2 \times 2$ Matrix

If $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ and $\det(A) \neq 0$:

$$
A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

### 4.11.4 Determinant

For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:

$$
\det(A) = ad - bc
$$

### 4.11.5 Geometric Interpretation of the Determinant

If the two columns (or two rows) of a $2 \times 2$ matrix are vectors in $\mathbb{R}^2$ originating from the origin, then:

$$
|\det(A)| = \text{area of the parallelogram spanned by the two vectors}
$$

<a id="fix-4-13"></a>

$\det A=0$ exactly when the column vectors are **linearly dependent**, so their parallelogram has zero area. Two nonzero dependent columns are parallel or antiparallel. A zero column also makes the determinant zero, even though the zero vector has no direction. For example, columns $(1,2)$ and $(0,0)$ give a non-invertible matrix.

### 4.11.6 Condition for Invertibility

$$
A \text{ is invertible} \iff \det(A) \neq 0
$$

### 4.11.7 📌 Example

> **Example**: $A = \begin{bmatrix} 2 & 3 \\ 1 & 4 \end{bmatrix}$
>
> $\det(A) = 2(4) - 3(1) = 8 - 3 = 5 \neq 0$, so it is invertible.
>
> $$
> A^{-1} = \frac{1}{5} \begin{bmatrix} 4 & -3 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} \frac{4}{5} & -\frac{3}{5} \\ -\frac{1}{5} & \frac{2}{5} \end{bmatrix}
> $$

---

## 🔹 TOPIC 4.12 — Linear Transformations and Matrices

### 4.12.1 Definition of a Linear Transformation

A linear transformation $L: \mathbb{R}^2 \to \mathbb{R}^2$ maps an input vector to an output vector such that each component of the output is a sum of constant multiples of the input components:

$$
L\left(\begin{bmatrix} x \\ y \end{bmatrix}\right) = \begin{bmatrix} a_{11}x + a_{12}y \\ a_{21}x + a_{22}y \end{bmatrix}
$$

### 4.12.2 Zero Vector Property

$$
L(\vec{0}) = \vec{0}
$$

### 4.12.3 Correspondence Between Linear Transformations and Matrices

Every linear transformation $L: \mathbb{R}^2 \to \mathbb{R}^2$ corresponds to a unique $2 \times 2$ matrix $A$:

$$
L(\vec{v}) = A\vec{v}
$$

Conversely, every $2 \times 2$ matrix $A$ defines a linear transformation.

### 4.12.4 Batch Transformation

If $A$ is a $2 \times 2$ transformation matrix and $V$ is a $2 \times n$ matrix of input vectors (i.e., $n$ input vectors arranged in $2$ rows), then $AV$ is a $2 \times n$ matrix of output vectors.

### 4.12.5 📌 Example

> **Example**: $A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, $\vec{v} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$
>
> $$
> L(\vec{v}) = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix} \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ 6 \end{bmatrix}
> $$
>
> This represents a horizontal stretch by a factor of $2$ and a vertical stretch by a factor of $3$.

---

## 🔹 TOPIC 4.13 — Matrices as Functions

### 4.13.1 Association Between Transformations and Matrices

The linear transformation $(x, y) \mapsto (a_{11}x + a_{12}y, \; a_{21}x + a_{22}y)$ is associated with the matrix:

$$
\begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}
$$

### 4.13.2 Rotation Matrix

The transformation that rotates a vector counterclockwise by an angle $\theta$:

$$
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

### 4.13.3 Mapping of Unit Vectors

<a id="fix-4-14"></a>

Take the standard unit vectors $e_1=(1,0)$ and $e_2=(0,1)$. Since $L(x,y)=xL(e_1)+yL(e_2)$, place $L(e_1)$ in the first column and $L(e_2)$ in the second.

Under a $90^\circ$ counterclockwise rotation, $e_1$ goes to $(0,1)$ and $e_2$ goes to $(-1,0)$. Putting their images side by side yields $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$, which sends $(x,y)$ to $(-y,x)$.

### 4.13.4 Determinant and Area Scaling

$$
|\det(A)| = \text{the factor by which the transformation scales areas}
$$

### 4.13.5 Composition of Transformations

The composition of two linear transformations is itself a linear transformation. The matrix associated with the composition is the **product** of the matrices associated with each individual transformation:

$$
L_2 \circ L_1 \quad \text{corresponds to matrix} \quad A_2 A_1
$$

### 4.13.6 Inverse Transformation

<a id="fix-4-15"></a>

For $L(\vec v)=A\vec v$, check that $\det A\ne0$ before attempting to recover an input. For example, the projection $(x,y)\mapsto(x,0)$ sends both $(1,2)$ and $(1,3)$ to $(1,0)$, so it has no inverse. For an invertible matrix,

$$
L^{-1}(\vec{v}) = A^{-1}\vec{v}
$$

satisfying $L^{-1}(L(\vec{v})) = \vec{v}$.

### 4.13.7 📌 Example

> **Example**: The rotation matrix for $90^\circ$:
>
> $$
> R_{90^\circ} = \begin{bmatrix} \cos 90^\circ & -\sin 90^\circ \\ \sin 90^\circ & \cos 90^\circ \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
> $$
>
> Applied to $\vec{v} = \langle 2, 3 \rangle$:
>
> $$
> \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 2 \\ 3 \end{bmatrix} = \begin{bmatrix} -3 \\ 2 \end{bmatrix}
> $$
>
> That is, the point $(2,3)$ rotated $90^\circ$ counterclockwise reaches $(-3,2)$.

---

## 🔹 TOPIC 4.14 — Matrices Modeling Contexts

### 4.14.1 State Transition Model

A contextual scenario provides transition rates (percent changes) between states. A transition matrix can be constructed based on these rates to model how states change over discrete intervals.

### 4.14.2 Predicting Future States

Let $M$ be the transition matrix and $\vec{s}_0$ the initial state vector. Then:

$$
\vec{s}_1 = M\vec{s}_0
$$

$$
\vec{s}_n = M^n \vec{s}_0
$$

### 4.14.3 Steady State

After many transitions, the state distribution no longer changes:

$$
M\vec{s} = \vec{s}
$$

That is, $\vec{s}$ remains unchanged after one transition.

<a id="fix-4-16"></a>

**Must the system settle down?** The swap matrix $M=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ fixes $(1/2,1/2)^T$. Starting from $(1,0)^T$, however, the state alternates between $(0,1)^T$ and $(1,0)^T$. A steady state can exist even when some starting states never converge to it.

### 4.14.4 Predicting Past States

<a id="fix-4-17"></a>

Check $\det M\ne0$ before using the inverse. Verify that a recovered state makes sense, including nonnegative counts and a conserved total in a closed system. If $\det M=0$, the present state generally cannot identify a unique previous state.

$$
\vec{s}_{-1} = M^{-1}\vec{s}_0
$$

$$
\vec{s}_{-n} = M^{-n}\vec{s}_0
$$

### 4.14.5 📌 Example

<a id="fix-4-18"></a>

> **Example**: In a certain city, each year $10\%$ of residents move from the city center to the suburbs, and $5\%$ of residents move from the suburbs to the city center.
>
> Use column state vectors with city first and suburbs second. Each **column gives the origin** and each **row gives the destination**. Of city residents, 90% stay and 10% move to the suburbs, giving column one. Of suburban residents, 5% move to the city and 95% stay, giving column two. Each column sums to 1.
>
> $$
> M = \begin{bmatrix} 0.90 & 0.05 \\ 0.10 & 0.95 \end{bmatrix}
> $$
>
> Initial state: $\vec{s}_0 = \begin{bmatrix} 1000 \\ 500 \end{bmatrix}$ (1000 in city center, 500 in suburbs)
>
> After one year:
>
> $$
> \vec{s}_1 = \begin{bmatrix} 0.90 & 0.05 \\ 0.10 & 0.95 \end{bmatrix} \begin{bmatrix} 1000 \\ 500 \end{bmatrix} = \begin{bmatrix} 900 + 25 \\ 100 + 475 \end{bmatrix} = \begin{bmatrix} 925 \\ 575 \end{bmatrix}
> $$
>
> **Check and work backward.** $925+575=1500$, so the total is conserved. Also, $\det M=0.90(0.95)-0.05(0.10)=0.85\ne0$. Hence
>
> $$
> M^{-1}\begin{bmatrix}925\\575\end{bmatrix}
> =\frac{1}{0.85}\begin{bmatrix}0.95&-0.05\\-0.10&0.90\end{bmatrix}
> \begin{bmatrix}925\\575\end{bmatrix}
> =\begin{bmatrix}1000\\500\end{bmatrix}.
> $$
>
> Both entries are nonnegative integers, the total remains 1500, and the result agrees with the initial state.
>
> Solving for the steady state: $M\vec{s} = \vec{s}$
>
> $$
> \begin{cases}
> 0.9s_1 + 0.05s_2 = s_1 \\
> 0.1s_1 + 0.95s_2 = s_2
> \end{cases}
> \Rightarrow
> \begin{cases}
> -0.1s_1 + 0.05s_2 = 0 \\
> 0.1s_1 - 0.05s_2 = 0
> \end{cases}
> $$
>
> Both equations are equivalent, giving $s_2 = 2s_1$. So the steady-state ratio is $s_1 : s_2 = 1 : 2$.
>
> Total population is $1500$, so at steady state: city center $= 500$, suburbs $= 1000$ ($\frac{1}{3}$ city center : $\frac{2}{3}$ suburbs).

---

## 📊 Unit 4 Quick Reference

| Topic | Name | Core Concept | Periods |
|:-----:|------|:------------:|:-------:|
| **4.1** | Parametric Functions | $f(t) = (x(t), y(t))$ | 2 |
| **4.2** | Parametric Functions Modeling Planar Motion | Position, extrema, intercepts | 2 |
| **4.3** | Parametric Functions and Rates of Change | Direction analysis, AROC, slope | 2 |
| **4.4** | Parametrically Defined Circles and Lines | Unit circle, arbitrary circle, line segment param. | 2 |
| **4.5** | Implicitly Defined Functions | $F(x,y)=0$, covariation analysis | 2 |
| **4.6** | Conic Sections | Parabola, ellipse, hyperbola equations | 3 |
| **4.7** | Parametrization of Implicitly Defined Functions | Parametrizing conic sections | 2 |
| **4.8** | Vectors | Magnitude, addition, dot product, unit vectors | 3 |
| **4.9** | Vector-Valued Functions | Position vector, velocity vector, speed | 1 |
| **4.10** | Matrices | Definition, matrix multiplication | 2 |
| **4.11** | The Inverse and Determinant of a Matrix | $\det(A)$, $A^{-1}$, geometric meaning | 2 |
| **4.12** | Linear Transformations and Matrices | $L(\vec{v}) = A\vec{v}$ | 1 |
| **4.13** | Matrices as Functions | Rotation, composition, inverse transformation | 3 |
| **4.14** | Matrices Modeling Contexts | Transition matrices, steady state | 3 |
| | **Total** | | **30 periods** |

---

> 🎯 Although **Unit 4** is not assessed on the AP Exam, it serves as a crucial bridge to **college-level linear algebra** and **multivariable calculus**! Mastering the foundations of parametrization, vectors, and matrices will lay a solid groundwork for future studies.
