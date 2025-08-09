# Scalar Multiply — NumPy Mini Project

A simple yet practical demonstration of multiplying Python lists and NumPy arrays by a scalar value.  
Includes a clean function for scalar multiplication, an optional visualization of before/after values, and a command-line interface (CLI) for flexibility.

---

## Features
- **Scalar multiplication** for both Python lists and NumPy arrays
- **Reusable function** with type hints and docstrings
- **Optional plotting** using Matplotlib to visualize before/after arrays
- **Command-line arguments** via `argparse`
- **Output image saving** for GitHub showcase

---

## Installation
```bash
pip install numpy matplotlib
```
## Usage

## Run with defaults:

```bash
python scalar_multiply.py
```

## Change the multiplier:

```bash
python scalar_multiply.py --multiplier 5
```

## Save output to a specific location:
```bash
python scalar_multiply.py --multiplier 4 --save-path output/scaled.png
```

## Skip plotting:

```bash
python scalar_multiply.py --no-plot
```

## Example Output (Console)
```lua
=== Scalar Multiply ===
Multiplier: 3

Input list:        [1, 2, 3]
Scaled list:       [3, 6, 9]

Input array:
[[0 1 2]
 [3 4 5]]

Scaled array:
[[ 0  3  6]
 [ 9 12 15]]
```


## Output
If plotting is enabled, a PNG file will be saved showing the original and scaled array side-by-side.
![Scalar Multiply Output](output/scalar_multiply.png)


## File Structure

```bash
scalar_multiply.py      # Main script with function, CLI, and optional plotting
output/                 # Saved plot images (created at runtime)
README.md               # Project documentation
```

## License
This project is provided for educational purposes and may be freely used or modified.


