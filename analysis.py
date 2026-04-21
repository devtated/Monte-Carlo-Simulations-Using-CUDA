import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.io as pio

pio.renderers.default = "browser"

df = pd.read_csv("input_data.csv")
df['Close'] = df['Close'].astype(float)

paths = pd.read_csv("output_simulation.csv", header=None).values

final_prices = paths[:, -1]

S0 = df['Close'].iloc[-1]

returns = (final_prices - S0) / S0

mean_price = np.mean(final_prices)
std_price = np.std(final_prices)

mean_return = np.mean(returns)
std_return = np.std(returns)

VaR_95 = np.percentile(returns, 100-5)
VaR_99 = np.percentile(returns, 100-99)

ci_low = np.percentile(final_prices, 2.5)
ci_high = np.percentile(final_prices, 97.5)

print("\n========== MONTE CARLO ANALYSIS ==========")

print(f"Initial Price (S0): {S0:.2f}")
print(f"Expected Final Price: {mean_price:.2f}")
print(f"Price Std Dev (Risk): {std_price:.2f}")

print("\n--- RETURNS ---")
print(f"Expected Return: {mean_return*100:.2f}%")
print(f"Return Std Dev: {std_return*100:.2f}%")

print("\n--- RISK (VaR) ---")
print(f"VaR (95%): {VaR_95*100:.2f}%")
print(f"VaR (99%): {VaR_99*100:.2f}%")

print("\n--- CONFIDENCE INTERVAL ---")
print(f"95% Price Range: [{ci_low:.2f}, {ci_high:.2f}]")

fig = go.Figure()

fig.add_trace(go.Histogram(
    x=final_prices,
    nbinsx=50,
    name="Final Price Distribution"
))

fig.add_vline(x=mean_price, line_width=3, line_dash="dash")

fig.add_vline(x=S0 * (1 + VaR_95), line_dash="dot")
fig.add_vline(x=S0 * (1 + VaR_99), line_dash="dot")

fig.update_layout(
    title="Monte Carlo Final Price Distribution",
    xaxis_title="Final Price",
    yaxis_title="Frequency"
)

fig.show()

input("Press Enter to exit...")