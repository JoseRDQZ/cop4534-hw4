#!/usr/bin/env python3
"""
wordLookup.py
-------------
Implements a word lookup system for a large offline dictionary using binary search.
Generates a massive sorted dictionary with unique words and their definitions, then
performs efficient lookups using a divide-and-conquer approach (binary search).

Algorithm:
    - Generate a dictionary with 100,000 unique random words and simple definitions.
    - Ensure the dictionary is sorted by word for binary search compatibility.
    - Use binary search to locate a target word and retrieve its definition.

Author: Jose Rodriguez
Date:   07/20/2025
"""

import random
import string
import time
from typing import List, Tuple, Optional

def generate_random_word(length: int) -> str:
    """
    Generate a random word of specified length using lowercase letters.

    Time Complexity: O(length)
    Space Complexity: O(length)
    """
    return ''.join(random.choices(string.ascii_lowercase, k=length))

def generate_dictionary(num_entries: int) -> List[Tuple[str, str]]:
    """
    Generate a sorted dictionary with `num_entries` unique words and definitions.
    Words are random strings of 3–10 characters, and definitions are simple strings.

    Time Complexity: O(num_entries * log(num_entries)) for sorting
    Space Complexity: O(num_entries) for storing the dictionary
    """
    if num_entries < 1:
        raise ValueError("Number of entries must be positive.")

    dictionary = []
    for _ in range(num_entries):
        word_length = random.randint(3, 10)
        word = generate_random_word(word_length)
        definition = f"Definition of {word}"
        dictionary.append((word, definition))

    # Sort by word and remove duplicates
    dictionary.sort(key=lambda x: x[0])
    unique_dictionary = []
    prev_word = None
    for word, definition in dictionary:
        if word != prev_word:
            unique_dictionary.append((word, definition))
            prev_word = word

    return unique_dictionary

def binary_search_dictionary(dictionary: List[Tuple[str, str]], target: str) -> Tuple[int, Optional[str]]:
    """
    Perform binary search to find a target word in the dictionary.
    Returns the index and definition if found, or (-1, None) if not found.

    Time Complexity: O(log n), where n is the number of dictionary entries
    Space Complexity: O(1)
    """
    low = 0
    high = len(dictionary) - 1

    while low <= high:
        mid = (low + high) // 2
        current_word = dictionary[mid][0]
        if current_word == target:
            return mid, dictionary[mid][1]
        elif target < current_word:
            high = mid - 1
        else:
            low = mid + 1

    return -1, None

def main() -> None:
    """
    Driver function: generate a large dictionary, perform sample lookups, and display results.
    """
    print("Program started...\n")
    num_entries = 100_000
    print(f"Generating dictionary with {num_entries} entries...")
    start_time = time.time()
    dictionary = generate_dictionary(num_entries)
    gen_time = time.time() - start_time
    print(f"Generated dictionary with {len(dictionary)} unique entries in {gen_time:.3f} seconds.\n")

    # Test cases: one existing word, one non-existent
    test_words = [
        dictionary[random.randint(0, len(dictionary) - 1)][0],  # Random word from dictionary
        "nonexistentword"
    ]

    for target in test_words:
        print(f"Searching for '{target}'...")
        start_time = time.time()
        index, definition = binary_search_dictionary(dictionary, target)
        search_time = time.time() - start_time
        if index != -1:
            print(f"Found at index {index}: {definition}")
        else:
            print(f"'{target}' not found in the dictionary.")
        print(f"Search time: {search_time:.6f} seconds\n")

if __name__ == "__main__":
    main()