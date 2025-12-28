#!/usr/bin/env python3
"""
matrixMultiplication.py
-----------------------
Implements matrix multiplication for large matrices using a naive approach.
Generates two large square matrices (e.g., 1000x1000), performs multiplication,
and reports the execution time to evaluate performance.

Algorithm:
    - Generate two random square matrices of specified size.
    - Compute the product using nested loops (naive O(n^3) method).
    - Measure and display the total execution time.

Author: Jose Rodriguez
Date:   07/20/2025
"""

import random
import time
from typing import List

def generate_matrix(size: int) -> List[List[int]]:
    """
    Generate a square matrix of specified size with random integer values (0–9).

    Time Complexity: O(n^2), where n is the matrix size
    Space Complexity: O(n^2) for storing the matrix
    """
    return [[random.randint(0, 9) for _ in range(size)] for _ in range(size)]

def matrix_multiply(matrix1: List[List[int]], matrix2: List[List[int]]) -> List[List[int]]:
    """
    Multiply two square matrices using the naive approach.

    Time Complexity: O(n^3), where n is the matrix size
    Space Complexity: O(n^2) for the result matrix
    """
    n = len(matrix1)
    result = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += matrix1[i][k] * matrix2[k][j]
    return result

def main() -> None:
    """
    Driver function: generate large matrices, perform multiplication, and display time.
    """
    print("Program started...\n")
    matrix_size = 1000
    print(f"Generating {matrix_size}x{matrix_size} matrices...")
    start_time = time.time()
    matrix1 = generate_matrix(matrix_size)
    matrix2 = generate_matrix(matrix_size)
    gen_time = time.time() - start_time
    print(f"Matrices generated in {gen_time:.3f} seconds.\n")

    print("Performing matrix multiplication...")
    start_time = time.time()
    result = matrix_multiply(matrix1, matrix2)
    mult_time = time.time() - start_time
    print(f"Multiplication completed in {mult_time:.3f} seconds.\n")

    print(f"Result matrix size: {len(result)}x{len(result)}")

if __name__ == "__main__":
    main()