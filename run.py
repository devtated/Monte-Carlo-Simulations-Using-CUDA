import subprocess
import pandas as pd
import numpy as np

df = pd.read_csv("input_data.csv")
df['Close'] = df['Close'].astype(float)

S0 = df['Close'].iloc[-1]

returns = np.diff(df['Close']) / df['Close'][:-1]
default_mu = np.mean(returns)
default_sigma = np.std(returns)

print("\n=== Monte Carlo Configuration ===")

N_PATHS = int(input("Number of simulations (e.g. 5000): "))
N_STEPS = int(input("Time steps (e.g. 252): "))
THREADS = int(input("Threads per block (e.g. 256): "))

use_custom = input("Custom mu/sigma? (y/n): ")

if use_custom.lower() == 'y':
    mu = float(input("Enter mu: "))
    sigma = float(input("Enter sigma: "))
else:
    mu = default_mu
    sigma = default_sigma

print("\nUsing:")
print(f"S0 = {S0}")
print(f"mu = {mu}")
print(f"sigma = {sigma}")

subprocess.run([
    "./monte_carlo",
    str(S0),
    str(mu),
    str(sigma),
    str(N_PATHS),
    str(N_STEPS),
    str(THREADS)
], check=True)

print("Simulation finished")