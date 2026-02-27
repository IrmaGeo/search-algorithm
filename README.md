# CS581 – Programming Assignment 01 (Simulated Annealing TSP)
**File:** `cs581_P01_A20597307.py`  
**Student:** Irma Modzgvrishvili  
**Student ID:** A20597307  

## Overview
This program solves a Traveling Salesman Problem (TSP)-style tour over a set of labeled nodes (e.g., states/campuses) using **Simulated Annealing** with an **exponential cooling schedule**.  

- Input: a CSV file containing node labels and 2D coordinates  
- Output:
  1. Console report (initial node, parameters, initial/final tours, iterations, time, cost)
  2. A solution CSV file named `<input_basename>_SOLUTION.csv`

The tour cost is computed using straight-line (Euclidean) distance between consecutive nodes, including returning to the start node to form a cycle.

---

## Requirements
- Python 3.x
- `pandas` installed

Install pandas if needed:
```bash
pip install pandas
```
## Input File Format

The program expects a CSV with **no header** and **3 columns per row**:

- `STATE` (string label / node name)
- `X` (numeric)
- `Y` (numeric)

Example (`instance00.csv`):

```
A,0,0
B,1,0
C,1,1
D,0,1
...
```
**Important:**
The first row label in the input file is used as the `initial node` (starting point) for the tour.

## How It Works (Algorithm Summary)

### 1) Representation

- A solution is an ordered list of node labels (a tour).
- The first node is fixed as the initial label from the file’s first row.
- The remaining nodes are randomly shuffled to create the initial tour.

---

### 2) Cost Function

The program computes the total cyclic path cost:

- Sum of Euclidean distances between consecutive nodes.
- Plus the distance from the last node back to the first (to complete the cycle).

---

### 3) Neighbor Generation (Move)

A neighbor is created using a **2-edge swap** (swap two positions):

- Two indices are randomly chosen from the tour positions excluding index `0`.
- Their nodes are swapped.
- If there are 3 or fewer nodes, the path is returned unchanged.

---

## Simulated Annealing Parameters
For up to **K iterations** (default `K = 10000`):

Temperature at iteration `i`:

This implementation utilizes an exponential cooling schedule to navigate the search space.

### 1. Temperature Schedule
At each iteration $i$, the temperature $T_i$ is updated using exponential decay:

$$T_i = T_{initial} \cdot e^{-i \cdot \alpha}$$

### 2. Termination Criteria
To optimize performance and prevent unnecessary computation as the system stabilizes:
* **Threshold:** If $T_i < 10^{-6}$, the algorithm will trigger an **early stop**.

### 3. Acceptance Probability
If a candidate move results in a worse solution ($\Delta > 0$), it may still be accepted based on the following probability to escape local optima:

$$p = \exp\left(\frac{-\Delta}{T_i}\right)$$


The best solution found is tracked across all iterations.


## Command Line Usage

Run the program with:

```bash
python cs581_P01_A20597307.py <input_csv> <P1> <P2>
```

- `<input_csv>` = path to the input CSV file  
- `<P1>` = initial temperature (must be > 0)  
- `<P2>` = alpha (cooling parameter, must be > 0)  

### Example

```bash
python cs581_P01_A20597307.py instance00.csv 1000 0.001
```

## Output

### Console Output

The program prints:

- Student identification line  
- Initial graph node  
- Parameters used  
- Initial cycle and final cycle  
- Number of iterations actually completed  
- Execution time  
- Final best path cost  

---

### Solution File

A solution file is written as:
<input_basename>_SOLUTION.csv


#### Contents:

- Line 1: final tour cost (2 decimals)  
- Next lines: node labels in cycle order (including the repeated start at the end)  

#### Example:
```
136.19
A
C
B
D
A
```

## Parameter Notes / Tuning Tips

**P1 (initial temperature):**  
Larger values increase exploration early on (more uphill moves accepted).

**P2 (alpha):**  
Larger values cool faster (fewer iterations at high temperature).  
Smaller values cool more slowly (more exploration).

`K` is currently fixed in the code as `10000` (`K_val = 10000`).

---

## Error Handling / Validation

The program validates:

- Exactly 3 command line arguments are provided after the script name.  
- `P1` and `P2` are numeric.  
- `P1 > 0`  
- `P2 > 0`  

If validation fails, the program prints an error message and exits.


## Files

- `cs581_P01_A20597307.py` — main program  
- `<input_basename>_SOLUTION.csv` — generated solution output  


## Author

Irma Modzgvrishvili