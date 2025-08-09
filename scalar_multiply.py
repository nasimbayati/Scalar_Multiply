#!/usr/bin/env python3
"""
Scalar Multiply — NumPy Mini Project
------------------------------------

A tiny, practical demo of multiplying Python lists and NumPy arrays by a scalar.

What it shows:
- Clean function for scalar multiplication on a list and a 2D NumPy array
- CLI with argparse (so you can change the multiplier without editing code)
- Optional plot saved to disk comparing the 2D array before/after

Usage:
  python scalar_multiply.py --multiplier 4 --save-path output/scalar_multiply.png
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Tuple

import numpy as np
import matplotlib.pyplot as plt


def multiply_by_scalar(
    n: int,
    list_in: List[int],
    array_in: np.ndarray,
) -> Tuple[List[int], np.ndarray]:
    """
    Return copies of the inputs multiplied by scalar n.

    Parameters
    ----------
    n : int
        Scalar multiplier.
    list_in : list[int]
        1D list of integers.
    array_in : np.ndarray
        2D NumPy array of integers.

    Returns
    -------
    (list[int], np.ndarray)
        A new list and a new array, both multiplied by n.
    """
    new_list = [n * x for x in list_in]
    new_array = array_in * n
    return new_list, new_array


def plot_arrays(before: np.ndarray, after: np.ndarray, save_path: Path) -> None:
    """
    Save a side-by-side heatmap of the 2D array before and after scaling.

    Parameters
    ----------
    before : np.ndarray
        Original 2D array.
    after : np.ndarray
        Scaled 2D array.
    save_path : Path
        File path (PNG recommended).
    """
    save_path.parent.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), constrained_layout=True)

    im0 = axes[0].imshow(before, aspect="auto")
    axes[0].set_title("Original Array")
    axes[0].set_xlabel("Columns")
    axes[0].set_ylabel("Rows")
    fig.colorbar(im0, ax=axes[0], fraction=0.046, pad=0.04)

    im1 = axes[1].imshow(after, aspect="auto")
    axes[1].set_title("Scaled Array")
    axes[1].set_xlabel("Columns")
    axes[1].set_ylabel("Rows")
    fig.colorbar(im1, ax=axes[1], fraction=0.046, pad=0.04)

    fig.suptitle("Scalar Multiplication (2D Array)")
    fig.savefig(save_path, dpi=150)
    plt.close(fig)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Multiply a list and a 2D NumPy array by a scalar."
    )
    parser.add_argument(
        "--multiplier",
        "-m",
        type=int,
        default=3,
        help="Scalar to multiply by (default: 3).",
    )
    parser.add_argument(
        "--save-path",
        "-o",
        type=Path,
        default=Path("output/scalar_multiply.png"),
        help="Optional path to save the comparison plot (PNG).",
    )
    parser.add_argument(
        "--no-plot",
        action="store_true",
        help="Skip saving the comparison plot.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Example inputs (feel free to tweak or pipe in your own later)
    base_list = [1, 2, 3]
    base_array = np.array([[0, 1, 2],
                           [3, 4, 5]])

    scaled_list, scaled_array = multiply_by_scalar(args.multiplier, base_list, base_array)

    # Console output (nice and readable)
    print("=== Scalar Multiply ===")
    print(f"Multiplier: {args.multiplier}\n")

    print(f"Input list:        {base_list}")
    print(f"Scaled list:       {scaled_list}\n")

    print("Input array:")
    print(base_array)
    print("\nScaled array:")
    print(scaled_array)

    if not args.no_plot:
        plot_arrays(base_array, scaled_array, args.save_path)
        print(f"\nPlot saved to: {args.save_path.resolve()}")


if __name__ == "__main__":
    main()
