# Lesson 001 — Numbers, Number Systems, and the Number Line

**Phase 1:** Arithmetic and Pre-Algebra  
**Focus:** Foundational number sense and Python fundamentals

## Overview

This lesson explores the different mathematical number systems, how Python represents numbers, and the distinction between exact arithmetic and numerical approximations. Our first interactive visualization is a number line built with Matplotlib.

## Learning objectives

- Understand natural, integer, rational, irrational, and real numbers.
- Distinguish mathematical numbers from their computational representations.
- Perform exact integer and rational arithmetic in Python.
- Understand floating-point rounding and approximate equality.
- Practice Python collections, loops, functions, imports, and callbacks.
- Build and modify an interactive mathematical visualization.

## Lesson files

| File | Purpose |
| --- | --- |
| `01_numeric_types.py` | Numeric types, arithmetic operators, and type conversion |
| `02_number_systems.py` | Mathematical constants and exact fractions |
| `03_precision.py` | Floating-point precision, Decimal, and approximate equality |
| `04_number_line.py` | Interactive number line with sliders and visibility controls |

Run each script from the MathLab root with the virtual environment active:

```bash
source .venv/bin/activate
python 01_arithmetic/001_number_systems/01_numeric_types.py
python 01_arithmetic/001_number_systems/02_number_systems.py
python 01_arithmetic/001_number_systems/03_precision.py
python 01_arithmetic/001_number_systems/04_number_line.py
```

## 1. Mathematical number systems

| Set | Symbol | Description | Examples |
| --- | --- | --- | --- |
| Natural | ℕ | Counting numbers | 1, 2, 3 |
| Integer | ℤ | Whole numbers, including negatives and zero | -3, 0, 5 |
| Rational | ℚ | Ratios of integers with nonzero denominators | 1/3, -7/2, 0.25 |
| Irrational | ℝ ∖ ℚ | Real numbers that cannot be expressed as ratios of integers | π, √2, e |
| Real | ℝ | All rational and irrational numbers | All of the above |

The sets are nested: ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ. Irrational numbers are real but not rational. MathLab uses the convention that natural numbers start at 1; some texts include zero.

Rational numbers have terminating or eventually repeating decimal expansions. Irrational numbers have nonterminating, nonrepeating decimal expansions.

## 2. Python numeric types

| Type | Purpose | Example |
| --- | --- | --- |
| `int` | Exact integers, with arbitrary precision | `42` |
| `float` | Binary floating-point approximations | `3.14` |
| `complex` | Complex numbers (covered later) | `2 + 3j` |
| `Fraction` | Exact rational arithmetic | `Fraction(1, 3)` |
| `Decimal` | Decimal arithmetic with configurable precision | `Decimal("0.1")` |

`int`, `float`, and `complex` are built in. `Fraction` and `Decimal` are available through the standard library.

```python
print(type(5))       # int
print(type(5.0))     # float
print(2 ** 100)      # Exact large integer
print(int(-3.99))   # -3: truncates toward zero
```

### Arithmetic operators

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | Addition | `7 + 3` | 10 |
| `-` | Subtraction | `7 - 3` | 4 |
| `*` | Multiplication | `7 * 3` | 21 |
| `/` | Division | `10 / 2` | 5.0 |
| `//` | Floor division | `7 // 3` | 2 |
| `%` | Modulo | `7 % 3` | 1 |
| `**` | Exponentiation | `7 ** 3` | 343 |

Floor division rounds toward negative infinity, unlike `int()`, which truncates toward zero.

## 3. Exact versus approximate arithmetic

```python
import math
from fractions import Fraction
from decimal import Decimal

print(0.1 + 0.2)                            # 0.30000000000000004
print(Fraction(1, 10) + Fraction(2, 10))    # 3/10
print(Decimal("0.1") + Decimal("0.2"))      # 0.3
print(math.isclose(0.1 + 0.2, 0.3))        # True
```

Binary floating-point cannot represent every rational number exactly. A finite float is itself an exact binary rational value, but it may only approximate the intended mathematical number.

```python
print(Fraction(0.1))    # 3602879701896397/36028797018963968
print(Fraction("0.1"))  # 1/10
```

Use `Fraction` for exact rational calculations, `float` for efficient numerical work and plotting, and `Decimal` when decimal precision is important. Decimal arithmetic can still require rounding, such as when dividing by 3. Constants such as `math.pi` and `math.sqrt(2)` are floating-point approximations of irrational numbers.

## 4. Python syntax reference

| Concept | Python | JavaScript equivalent |
| --- | --- | --- |
| Output | `print(x)` | `console.log(x)` |
| Type inspection | `type(x)` | `typeof x` (rough equivalent) |
| List | `[1, 2, 3]` | `[1, 2, 3]` |
| Dictionary | `{"x": 1}` | `{x: 1}` |
| Length | `len(items)` | `items.length` |
| Append | `items.append(x)` | `items.push(x)` |
| Last element | `items[-1]` | `items.at(-1)` |
| List comprehension | `[x ** 2 for x in items]` | `items.map(x => x ** 2)` |
| List unpacking | `[0, *items]` | `[0, ...items]` |
| String interpolation | `f"Value: {x}"` | Template literal |

### Loops, tuples, and functions

```python
numbers = list(range(-5, 6))  # Stop value is exclusive
squares = [x ** 2 for x in numbers]

for i, number in enumerate(numbers):
    print(i, number)

point = (3, 5)
x, y = point

def distance(a, b):
    return abs(a - b)
```

Tuples are immutable sequences. Python uses indentation to define code blocks. Functions can be passed as callbacks without calling them immediately.

## 5. Visualization: the number line

Every real number corresponds to a point on the ideal mathematical number line. Values increase toward the right. Absolute value is distance from zero, and the distance between two numbers is `abs(a - b)`.

Our Matplotlib experiment includes integer markers, selected fractions, approximate positions of irrational numbers, a movable point, an absolute-value indicator, and visibility checkboxes.

### Matplotlib concepts

- `plt.subplots()` creates a figure and axes.
- `ax.scatter()` plots individual points; `ax.plot()` draws lines or markers.
- `ax.text()` adds labels.
- `Slider` and `CheckButtons` provide interactive controls.
- `on_changed()` and `on_clicked()` register callbacks.
- `set_data()` and `set_visible()` update existing plot elements.
- `fig.canvas.draw_idle()` requests a redraw.
- `plt.show()` displays the figure using the configured backend.

The visualization displays finite samples and approximate coordinates, not every real number. Between any two distinct real numbers there are infinitely many rational and irrational numbers.

## 6. Exercises

- [ ] Calculate `2 ** 1000` and count its decimal digits using `len(str(...))`.
- [ ] Calculate 1/3 + 1/7 + 1/11 using `Fraction`; print the exact and approximate results.
- [ ] Add 0.1 ten times in a loop; compare the result to 1 with `==` and `math.isclose()`.
- [ ] Generate all even integers from -100 through 100 using a list comprehension.
- [ ] Implement and test a `distance(a, b)` function.
- [ ] Extend the number line and slider to cover -10 through 10.
- [ ] Add √3, √5, and √7 to the number line.
- [ ] Challenge: add a second movable point and display the distance between the two points.

## 7. Knowledge check

1. Which number sets contain -5?
2. What does `int(-3.9)` return, and why?
3. How can Python represent 1/3 exactly?
4. What does `list(range(1, 5))` return?
5. Why does `0.1 + 0.2 == 0.3` evaluate to `False`?

## Completion checklist

- [ ] Run all four lesson scripts.
- [ ] Understand the number-system hierarchy.
- [ ] Explain exact arithmetic versus floating-point approximation.
- [ ] Modify the interactive number line independently.
- [ ] Complete the exercises and knowledge check.

## Key takeaway

A mathematical number and its computational representation are not necessarily the same thing. Choosing an appropriate representation is an essential part of computational mathematics.

## Next lesson

**Lesson 002 — Order of Operations and Mathematical Expressions**

Operator precedence, parentheses, expression trees, and building an arithmetic expression evaluator without relying on `eval()`.
