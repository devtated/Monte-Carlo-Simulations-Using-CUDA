import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.io as pio

pio.renderers.default = "browser"

df = pd.read_csv("input_data.csv")

df['Date'] = pd.to_datetime(df['Date'])
df['Close'] = df['Close'].astype(float)

paths = pd.read_csv("output_simulation.csv", header=None).values

n_paths, n_steps = paths.shape

future_dates = pd.date_range(
    start=df['Date'].iloc[-1],
    periods=n_steps
)

# avg_path = np.mean(paths, axis=0)

fig = go.Figure()

def get_display_count(n):
    k = 5
    p = n//k*10
    while p > 500:
        k += 50
        p = n//k*10
    return p

DISPLAY_PATHS = get_display_count(n_paths)

fig.add_trace(go.Scattergl(
    x=df['Date'],
    y=df['Close'],
    mode='lines',
    name='Real Price',
    line=dict(width=2)
))

for i in range(min(DISPLAY_PATHS, n_paths)):
    fig.add_trace(go.Scattergl(
        x=future_dates,
        y=paths[i],
        mode='lines',
        line=dict(width=1),
        opacity=0.08,      # 🔥 cleaner look
        showlegend=False
    ))

fig.add_vline(
    x=df['Date'].iloc[-1],
    line_dash="dash",
    line_width=2
)

fig.update_layout(
    title=f"Monte Carlo Simulation (Showing {DISPLAY_PATHS}/{n_paths} Paths)",
    xaxis_title="Time",
    yaxis_title="Price",
)

fig.show()

input("Press Enter to exit...")

# fig = go.Figure()

# # Real closing price
# fig.add_trace(go.Scatter(
#     x=df['Date'],
#     y=df['Close'],
#     mode='lines',
#     name='Real Price'
# ))

# # Monte Carlo paths
# for i in range(n_paths):
#     fig.add_trace(go.Scatter(
#         x=future_dates,
#         y=paths[i],
#         mode='lines',
#         line=dict(width=1),
#         opacity=0.2,
#         showlegend=False
#     ))

# # # Average path (bold)
# # fig.add_trace(go.Scatter(
# #     x=future_dates,
# #     y=avg_path,
# #     mode='lines',
# #     name='Average Path',
# #     line=dict(width=4)
# # ))

# fig.update_layout(
#     title="Monte Carlo Simulation (GPU)",
#     xaxis_title="Time",
#     yaxis_title="Price"
# )

# fig.update_layout(
#     title=f"Monte Carlo Simulation | Paths={n_paths}, Steps={n_steps}"
# )

# fig.show()

# input("Press Enter to exit...")
