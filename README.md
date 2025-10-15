# Convex Hull using Divide & Conquer - README

## Overview
This project implements the **Divide & Conquer Convex Hull algorithm** in Python and analyzes its performance. The code computes the convex hull for a set of 2D points, measures execution times for various input sizes, and compares experimental results with theoretical O(n log n) complexity. Results are visualized using normalized plots on a log-log scale.

## 📂 Files
- `convex_hull_dac.py` – Main Python script containing:
  - Implementation of the Divide & Conquer algorithm
  - Experimental runtime measurement
  - Theoretical O(n log n) comparison
  - Normalized plotting of results
- `README.md` – This file with instructions on setting up and running the code

## ⚙️ Requirements
- Python 3.x
- Required libraries:
  - `matplotlib` for plotting

Install the required library using:
```bash
pip install matplotlib
```

## ▶️ How to Run
1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-folder>
```
2. Run the Python script:
```bash
python convex_hull_dac.py
```
3. The script will:
   - Print execution times for each input size, e.g.,
```
n=100, time=0.25 ms
n=500, time=1.80 ms
...```
   - Generate a normalized plot comparing experimental and theoretical O(n log n) times.

## 📊 Output Example
- Console output shows execution time for each number of points.
- Plot displays normalized experimental vs theoretical times on a log-log scale, showing how closely the experimental results align with expected O(n log n) growth.

## 🧮 Algorithm Description
The Divide & Conquer convex hull algorithm works as follows:
1. Sort points by x-coordinate.
2. Recursively divide the points into left and right halves.
3. Compute convex hulls for each half.
4. Merge the left and right hulls by finding upper and lower tangents.
5. Return the combined convex hull.

This reduces the overall time complexity to O(n log n) compared to naive O(n^2) approaches.

## 📈 Complexity
- **Theoretical complexity:** O(n log n)
- **Experimental results:** Match closely with theoretical predictions, as seen in the normalized log-log plot.

## ✅ Notes
- Very large input sizes may require significant memory and computation time.
- Normalization ensures clear visual comparison between experimental and theoretical data.


