import numpy as np
import os, glob

print("CWD =", os.getcwd())
print("CSV files here =", glob.glob("*.csv"))
print("Exists? =", os.path.exists("purple_color_25_values.csv"))


COLOR_SENSOR_DATA_FILE = "lab2-starter-code/data_analysis/purple_color_25_values.csv"

red, green, blue = [], [], []

with open(COLOR_SENSOR_DATA_FILE, "r", encoding="utf-8-sig") as f:
    header = next(f, None)
    if header is None:
        raise ValueError("CSV is empty (0 bytes). You likely overwrote it with open(..., 'w').")

    for line_num, line in enumerate(f, start=2):
        line = line.strip()
        if not line:
            continue
        r, g, b = map(float, line.split(","))
        denom = r + g + b
        if denom == 0:
            continue
        red.append(r / denom)
        green.append(g / denom)
        blue.append(b / denom)

if len(red) == 0:
    raise ValueError("No RGB rows found after the header.")

print("Count:", len(red))
print("Normalized RGB Stats:")
print(f"Red:   Mean = {np.mean(red):.6f}, Std Dev = {np.std(red, ddof=1):.6f}")
print(f"Green: Mean = {np.mean(green):.6f}, Std Dev = {np.std(green, ddof=1):.6f}")
print(f"Blue:  Mean = {np.mean(blue):.6f}, Std Dev = {np.std(blue, ddof=1):.6f}")
