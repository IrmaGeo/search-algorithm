# cs581_P01_A20597307 - Irma Modzgvrishvili

import pandas as pd
import math
import random
import time
import sys
import os

# command line arguments validation
if len(sys.argv) != 4:
    print("ERROR: Not enough or too many input arguments.")
    sys.exit()

filename = sys.argv[1]

try:
    P1 = float(sys.argv[2])   # initial temperature T value
    P2 = float(sys.argv[3])   # Alpha parameter for the temperature cooling schedule
except ValueError:
    print("ERROR: P1 and P2 must be numerical values.")
    sys.exit()

if P1 <= 0:
    print("ERROR: P1 (initial temperature) must be > 0.")
    sys.exit()

if P2 <= 0:
    print("ERROR: P2 (alpha) must be > 0 for exponential cooling schedule.")
    sys.exit()


# Load CSV File
campus = pd.read_csv(
    filename,
    header=None,
    names=["STATE", "X", "Y"]
)

# Use STATE as index
campus.set_index("STATE", inplace=True)

# Initial label is the first graph node label/line in the input CSV file
INITIAL_LABEL = campus.index[0]

# Straight line distances between states
def get_strline_dist(s1, s2):
    x1, y1 = campus.loc[s1, "X"], campus.loc[s1, "Y"]
    x2, y2 = campus.loc[s2, "X"], campus.loc[s2, "Y"]
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# Path cost function
def calculate_total_cost(path):
    total = 0.0
    for i in range(len(path) - 1):
        total += get_strline_dist(path[i], path[i + 1])
    total += get_strline_dist(path[-1], path[0])  # return to start
    return total

# Move: 2-edge swap
def generate_neighbor(path):
    neighbor = list(path)

    if len(neighbor) <= 3:
        return neighbor

    i, j = random.sample(range(1, len(neighbor)), 2)
    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
    return neighbor

# Simulated Annealing

def simulated_annealing(T_initial, alpha, K, threshold=1e-6):
    start_time = time.time()

    nodes = list(campus.index)
    remaining = nodes[1:] 
    random.shuffle(remaining)
    current_path = [INITIAL_LABEL] + remaining

    current_cost = calculate_total_cost(current_path)
    initial_path = list(current_path)

    best_path = list(current_path)
    best_cost = current_cost

    iterations_completed = 0

    for i in range(K):
        iterations_completed = i + 1

        # temperature for this iteration
        temp = T_initial * math.exp(-i * alpha)

        if temp <= threshold:
            break

        # propose neighbor
        neighbor_path = generate_neighbor(current_path)
        neighbor_cost = calculate_total_cost(neighbor_path)

        delta = neighbor_cost - current_cost

        if delta < 0:
            current_path = neighbor_path
            current_cost = neighbor_cost
        else:
            accept_prob = math.exp(-delta / temp)
            if random.random() < accept_prob:
                current_path = neighbor_path
                current_cost = neighbor_cost

        # track best ever
        if current_cost < best_cost:
            best_cost = current_cost
            best_path = list(current_path)
        
    execution_time = time.time() - start_time
    return initial_path, best_path, iterations_completed, execution_time, best_cost


# Save solution to a file
def save_solution(input_filename, final_cost, tour_cycle):
    base = os.path.splitext(input_filename)[0]
    out_name = f"{base}_SOLUTION.csv"

    with open(out_name, "w", newline="") as f:
        f.write(f"{final_cost:.2f}\n")
        for label in tour_cycle:
            f.write(f"{label}\n")

    return out_name


# Report results on screen 

def report_and_save(P1, P2, K):
    init_p, final_p, iters, exec_t, final_cost = simulated_annealing(P1, P2, K)

    # Convert internal tours to cycle and saving
    init_cycle = init_p + [init_p[0]]
    final_cycle = final_p + [final_p[0]]

    print("Modzgvrishvili, Irma, A20597307 solution:")
    print(f"Initial graph node: {INITIAL_LABEL}")

    print("\nSimulated Annealing:")
    print(f"Command Line Parameters: {filename} {P1} {P2}")

    print(f"\nInitial solution: {', '.join(init_cycle)}")
    print(f"Final solution: {', '.join(final_cycle)}")

    print(f"\nNumber of iterations: {iters}")
    print(f"Execution time: {exec_t:.4f} seconds")
    print(f"Complete path cost: {final_cost:.2f}")

    out_file = save_solution(filename, final_cost, final_cycle)

    return out_file

# Execution

K_val = 10000
out_file = report_and_save(P1, P2, K_val)