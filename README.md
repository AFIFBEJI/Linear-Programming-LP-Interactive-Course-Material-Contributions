# Linear Programming (LP) - Interactive Course Material & Contributions

This repository serves as an open-source, collaborative hub designed to enrich and transform traditional course material into an interactive, visual, and highly practical learning experience. 

The primary objective of this project is to invite **students, developers, and optimization enthusiasts** to contribute high-quality implementations, animations, interactive web tools, programmatic models, and educational media to help peers master the fundamentals of Linear Programming.

---

## 📚 Course Curriculum & Scope

The core curriculum of this project is based on the official operational research modules, divided into four foundational building blocks. Your contributions should ideally align with, illustrate, or solve topics within these chapters:

### Chapter 1: Modeling a Linear Program
* **Concepts covered:** Historical context (George B. Dantzig, 1947), definition and optimization processes, and real-world fields of application (logistics, production planning, finance, AI, network engineering).
* **Key Skills:** Formulating linear programs by accurately defining:
    * **Decision Variables** (What can we control?)
    * **Objective Function** (What are we trying to maximize or minimize?)
    * **Constraints** (What boundaries limit our system?)
* **Target Core Examples:** The Florist Problem, The Dairy Cooperative Problem, and general resource allocation.

### Chapter 2: Graphical Resolution Method
* **Concepts covered:** Convexity of solution spaces, half-planes, extreme points (vertices), and basic feasible solutions.
* **Key Skills:** Plotting constraints visually, mapping the **Feasible Region ($D_R$)**, representing the objective function gradient, and finding optimal vertices.
* **Special Cases:** Identifying empty feasible regions (no solution), unbounded regions (infinite solutions in maximization), and multiple optimal solutions (segment-based optima).

### Chapter 3: The Simplex Algorithm
* **Concepts covered:** Translating canonical forms into standard form by introducing slack/surplus variables ($s_i$) to turn inequalities into equations.
* **Key Skills:** Constructing Simplex tableaus, selecting the entering variable (most positive/negative coefficient in the objective row), calculating Technical Ratios (RT) to identify the leaving variable, and performing pivot operations.
* **Special Cases:** Degeneracy, cycling, tied technical ratios, and unbounded solutions using tabular methods.

### Chapter 4: Duality & Sensitivity Analysis
* **Concepts covered:** The mathematical and economic relationship between the **Primal** and **Dual** problems.
* **Key Skills:**
    * Constructing the Dual program from a Primal model.
    * Economic interpretation of dual variables (**Shadow Prices / Marginal Costs**) and saturated constraints.
    * Solving the Dual or Primal via the **Complementary Slackness Theorem**.
    * **Sensitivity Analysis:** Calculating stability thresholds ($\Delta$) for objective coefficients ($c_j$) and right-hand side limits ($b_i$) without recalculating the entire simplexe from scratch.

---

## 💡 Contribution Ideas & Pathways

We encourage any creative form of contribution that makes these abstract mathematical concepts concrete. Here are inspiration ideas for your pull requests (PRs):

### 🛠️ 1. Applications & Solvers (Python, JavaScript, C++, etc.)
* Build an end-to-end Python script that parses a user's word problem text or matrix representation, uses libraries like `scipy.optimize.linprog` or `PuLP`, and prints the optimal decisions out.
* Create a step-by-step Simplex tabular generator terminal tool that outputs text-based markdown matrix tables for every step iteration.

### 🎨 2. Interactive Tools & Web Animations (React, Vue, HTML5/JS)
* Develop a 2D canvas/SVG tool where users can input linear constraints (e.g., $x_1 + 2x_2 \le 6$) and watch the feasible region dynamically paint, clip, and update its vertices in real time!
* Create a visual animation mimicking Dantzig's methodology—showing a walker jumping algorithmically from one vertex node to a neighboring optimal vertex on a polygon edge.

### 🎥 3. Media & Video Explanations
* Record clear, concise micro-lectures (3-5 minutes) explaining tough abstract topics (e.g., "How to read shadow prices instantly from a final Simplex table" or "The intuition behind Convex Sets").
* Submit animations created using engine frameworks like `Manim` demonstrating matrix conversions.

### 📊 4. Operational Models (Jupyter Notebooks)
* Write educational Jupyter notebooks resolving complex multi-variable production lines, financial investment portfolios, or agricultural land optimization challenges.
* Include cell evaluations that show plots of Sensitivity limits where altering a parameter breaks the optimal basis.

---

## 🛠️ How to Contribute

We follow a professional Git workflow. Ensure you follow these steps to see your work merged:

1.  **Fork the Repository:** Click the `Fork` button at the top right of this page.
2.  **Clone Your Fork:**
    ```bash
    git clone https://github.com/YOUR_STUDENT_GITHUB_USERNAME/Linear-Programming-LP-Interactive-Course-Material-Contributions.git
    cd Linear-Programming-LP-Interactive-Course-Material-Contributions
    ```
3.  **Create a Feature Branch:** Name it cleanly based on what you are building:
    ```bash
    git checkout -b feature/graphical-solver-tool
    # or
    git checkout -b feature/chapter2-summary-video
    ```
4.  **Structure Your Code:** Place your contribution under the appropriate folder workspace structure:
    ```text
    ├── contributions/
    │   ├── applications_solvers/
    │   ├── interactive_animations/
    │   ├── jupyter_models/
    │   └── videos_media/
    ```
5.  **Commit Your Code:** Write explicit, professional commit messages:
    ```bash
    git commit -m "feat(interactive): add dynamic feasible region renderer using HTML5 Canvas"
    ```
6.  **Push and Open a Pull Request:** Push changes to your fork and submit a PR pointing to our `main` branch. Provide a concise description of your tool/asset in the PR template.

---

## 👥 Contributors Showcase

*Your name could be here! Submit your first pull request to kickstart the list.*

* **[Your Name/GitHub Handle]** - Developed a interactive 2D graphical solver in React (Chapter 2).

---
