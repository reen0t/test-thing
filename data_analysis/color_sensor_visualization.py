#!/usr/bin/env python3
"""
Plot normalized RGB distributions (Gaussian fit) from color sensor data.
Run on your computer (not on the robot).
"""

from ast import literal_eval
from pathlib import Path
import numpy as np
from matplotlib import pyplot as plt


# Change only this if needed
COLOR_SENSOR_DATA_FILE = Path("lab2-starter-code/data_analysis/green_color_22_values.csv")


def parse_rgb_line(line: str):
    """
    Accepts either:
      - "(r, g, b)" or "[r, g, b]" (Python literal format)
      - "r,g,b" (CSV format)
    Returns (r, g, b) as floats, or None if the line is invalid.
    """
    s = line.strip()
    if not s:
        return None

    try:
        # Python literal: "(1, 2, 3)" or "[1, 2, 3]"
        if s[0] in "([{" :
            r, g, b = literal_eval(s)
            return float(r), float(g), float(b)

        # CSV: "1,2,3" (or "1;2;3") (which wasn't accepted in the previous one given)
        parts = s.replace(";", ",").split(",")
        if len(parts) < 3:
            return None
        
        r, g, b = map(float, parts[:3])
        return r, g, b

    except Exception:
        return None


def normalize_rgb(r: float, g: float, b: float, method: str = "ratio"):
    """
    Returns normalized (r, g, b).
    method:
      - "ratio": r/(r+g+b), g/(r+g+b), b/(r+g+b)
      - "unit":  r/sqrt(r^2+g^2+b^2), ...
    """
    #normalize red, green, blue
    if method == "unit":
        denom = (r * r + g * g + b * b) ** 0.5
    else:
        denom = r + g + b

    if denom == 0:
        return None

    return r / denom, g / denom, b / denom


def gaussian_pdf(x: np.ndarray, values: list[float]) -> np.ndarray:
    """
    Gaussian PDF fitted to `values`. Works for vector x.
    """
    v = np.array(values, dtype=float)
    sigma = np.std(v, ddof=1)  # sample stdev (like statistics.stdev)
    mu = np.mean(v)

    # Avoid divide-by-zero if data is constant
    if sigma == 0:
        return np.zeros_like(x)

    return (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-((x - mu) ** 2) / (2 * sigma**2))


def main():
    reds, greens, blues = [], [], []

    with open(COLOR_SENSOR_DATA_FILE, "r") as f:
        for line in f:
            rgb = parse_rgb_line(line)
            if rgb is None:
                continue

            r, g, b = rgb
            norm = normalize_rgb(r, g, b, method="ratio")  # change to "unit" if you want
            if norm is None:
                continue

            rn, gn, bn = norm
            reds.append(rn)
            greens.append(gn)
            blues.append(bn)

    if not reds:
        raise RuntimeError("No valid RGB data loaded. Check file path + formatting.")

    x = np.linspace(0, 1, 255)

    #plotting all the figures
    plt.figure(figsize=(8, 5))
    plt.plot(x, gaussian_pdf(x, reds), color="r", linewidth=2, label="Red PDF")
    plt.plot(x, gaussian_pdf(x, greens), color="g", linewidth=2, label="Green PDF")
    plt.plot(x, gaussian_pdf(x, blues), color="b", linewidth=2, label="Blue PDF")

    plt.title("Color Sensor: Normalized RGB Gaussian Fits For a Green Block", fontsize=12)
    plt.xlabel("Normalized intensity value")
    plt.ylabel("Probability density")

    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
