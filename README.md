# MathLab

A hands-on exploration of mathematics through Python, computation, and visualization.

## Objectives

MathLab serves two primary purposes:

1. Learn Python through practical programming exercises.
2. Learn and revisit mathematics, from basic arithmetic and algebra through calculus.

Rather than relying exclusively on traditional pen-and-paper exercises, we will explore mathematical concepts by implementing algorithms, plotting functions, building interactive demonstrations, and experimenting with parameters.

## Learning Philosophy

The goal is to develop mathematical intuition, not simply memorize formulas or produce correct answers.

- Understand why a mathematical concept exists and what problems it solves.
- Implement mathematical operations and algorithms from scratch whenever practical.
- Visualize mathematical relationships through graphs, diagrams, and animations.
- Build interactive experiments with adjustable parameters.
- Make predictions, test assumptions, and explore edge cases.
- Use established mathematical libraries to verify our implementations.
- Learn Python organically as new mathematical problems introduce new programming challenges.

## Curriculum

The project progresses through the following subjects:

1. Arithmetic and Pre-Algebra
2. Algebra I
3. Algebra II
4. Geometry
5. Trigonometry
6. Precalculus
7. Calculus I
8. Calculus II

Potential future subjects include linear algebra, differential equations, and multivariable calculus.

See [ROADMAP.md](ROADMAP.md) for the detailed curriculum and progress tracker.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3 | Core programming language |
| NumPy | Numerical computation and arrays |
| Matplotlib | Graphs, plots, animations, and interactive controls |
| SymPy | Symbolic mathematics and verification |
| VS Code | Development environment |

Additional tools, such as SciPy and Jupyter, may be introduced as needed.

## Project Structure

The intended structure is organized by mathematical subject. Directories will be created as the project progresses.

```text
MathLab/
├── .venv/
├── 01_arithmetic/
├── 02_algebra/
├── 03_geometry/
├── 04_trigonometry/
├── 05_precalculus/
├── 06_calculus/
├── utils/
├── .gitignore
├── requirements.txt
├── README.md
├── ROADMAP.md
├── hello.py
└── hello_plot.py
```

## Getting Started

### 1. Create a virtual environment

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

If initializing the project without a requirements file:

```bash
python -m pip install numpy matplotlib sympy
python -m pip freeze > requirements.txt
```

### 3. Configure VS Code

Install the Microsoft Python extension and use **Python: Select Interpreter** in the command palette to select the interpreter inside `.venv`.

### 4. Run the introductory examples

```bash
python hello.py
python hello_plot.py
```

The first script demonstrates basic Python arithmetic. The second plots the function `y = x²` using NumPy and Matplotlib.

### 5. Resume work in a new terminal

```bash
source .venv/bin/activate
```

Use `deactivate` to leave the virtual environment.

## Lesson Format

Each lesson should follow this general structure:

1. **Understand:** Introduce the concept and its purpose in plain language.
2. **Formalize:** Learn the terminology, notation, and equations.
3. **Implement:** Translate the mathematics into Python code.
4. **Visualize:** Build a graph, diagram, animation, or interactive demonstration where useful.
5. **Experiment:** Adjust parameters, make predictions, and explore edge cases.
6. **Verify:** Compare results with known solutions or established libraries.

## Progress

See [ROADMAP.md](ROADMAP.md). The curriculum is a living document and may evolve as new interests, prerequisites, and experiments emerge.
