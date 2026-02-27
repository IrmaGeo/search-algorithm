# =========================================
# cs581_P01_A20597307 - Irma Modzgvrishvili
# =========================================

import pandas as pd
import math
import random
import time
import sys
import os
import matplotlib.pyplot as plt
import numpy as np

# 1. Command Line Arguments Validation
if len(sys.argv) != 4:
    print("ERROR: Not enough or too many input arguments.")
    sys.exit()

filename = sys.argv[1] 
try:
    P1_val = float(sys.argv[2]) # Initial Temperature T
    P2_val = float(sys.argv[3]) # Cooling parameter alpha
except ValueError:
    print("ERROR: P1 and P2 must be numerical values.")
    sys.exit()

# 2. Data Loading
try:
    campus = pd.read_csv(filename, header=None, names=["STATE", "X", "Y"])
    campus.set_index("STATE", inplace=True)
except Exception:
    print(f"ERROR: Could not read file {filename}")
    sys.exit()

INITIAL_LABEL = campus.index[0] # First state in CSV

# 3. Helper Functions
def get_dist(s1, s2):
    x1, y1 = campus.loc[s1, "X"], campus.loc[s1, "Y"]
    x2, y2 = campus.loc[s2, "X"], campus.loc[s2, "Y"]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def calculate_total_cost(path):
    total = sum(get_dist(path[i], path[i+1]) for i in range(len(path)-1))
    total += get_dist(path[-1], path[0]) # Return to start to form cycle
    return total

def generate_neighbor(path):
    neighbor = list(path)
    # 2-edge swap: pick two random indices (not the start node) and swap
    idx = random.sample(range(1, len(path)), 2)
    neighbor[idx[0]], neighbor[idx[1]] = neighbor[idx[1]], neighbor[idx[0]]
    return neighbor

# 4. Simulated Annealing
def simulated_annealing(T_initial, alpha, K):
    start_time = time.time()
    nodes = list(campus.index)
    remaining = nodes[1:]
    random.shuffle(remaining)
    current_path = [INITIAL_LABEL] + remaining # Start at INITIAL_LABEL
    
    current_cost = calculate_total_cost(current_path)
    best_path, best_cost = list(current_path), current_cost
    history = [current_cost]

    for i in range(K):
        # Ti = T_initial * e^(-i * alpha)
        temp = T_initial * math.exp(-i * alpha)
        if temp <= 1e-8: break
            
        neighbor = generate_neighbor(current_path)
        n_cost = calculate_total_cost(neighbor)
        delta = n_cost - current_cost
        
        if delta < 0 or random.random() < math.exp(-delta / temp):
            current_path, current_cost = neighbor, n_cost
            if current_cost < best_cost:
                best_path, best_cost = list(current_path), current_cost
        history.append(best_cost)
    
    return best_path, best_cost, time.time() - start_time, history

# 5. Output Management
def save_sol(cost, path):
    base = os.path.splitext(filename)[0]
    with open(f"{base}_SOLUTION.csv", "w") as f:
        f.write(f"{cost:.2f}\n")
        for label in path:
            f.write(f"{label}\n")

# 6. Automated Report Execution
def run_report():
    print(f"Modzgvrishvili, Irma, A20597307 solution\n{'-'*60}")
    print(f"{'P1':<5} | {'P2':<5} | {'K':<7} | {'Avg Cost':<12} | {'Avg Time':<10}")
    
    p2_list = [0.1, 0.2, 0.7]
    k_list = [100, 1000, 10000]

    for p2 in p2_list:
        plt.figure(figsize=(10, 6))
        for k in k_list:
            costs, times = [], []
            for _ in range(5): # Repeat 5 times for averages
                path, cost, duration, hist = simulated_annealing(P1_val, p2, k)
                costs.append(cost)
                times.append(duration)
            
            avg_c, avg_t = np.mean(costs), np.mean(times)
            print(f"{P1_val:<5} | {p2:<5} | {k:<7} | {avg_c:<12.4f} | {avg_t:<10.4f}")
            plt.plot(hist, label=f"K={k}")
            
            if p2 == P2_val and k == 10000: # Save the solution for provided args
                save_sol(avg_c, path)

        plt.title(f"Objective Function (P1={P1_val}, P2={p2})")
        plt.legend(); plt.grid(True)
        plt.savefig(f"Plot_P2_{str(p2).replace('.','_')}.png")
        plt.close()

if __name__ == "__main__":
    run_report()