#!/usr/bin/env python3
# palindrome.py
# Program to check if a given string is a palindrome (4 or more letters)

import sys
import re

def normalize(s: str) -> str:
    """Lowercase and remove non-alphanumeric characters (keeps letters & digits)."""
    s = s.lower()
    # remove everything except letters and digits
    return re.sub(r'[^a-z0-9]', '', s)

def is_palindrome(s: str) -> bool:
    """Check if a normalized string is a palindrome."""
    return s == s[::-1]

if __name__ == "__main__":
    print("=== Palindrome Checker (4 or more letters/digits) ===")
    try:
        # Allow multi-word input from CLI: join all args after the script name
        if len(sys.argv) >= 2:
            text = " ".join(sys.argv[1:])
        else:
            # default palindrome with 4+ letters
            text = "madam"

        print("\n=== Program Parameter ===")
        print("Input String:", text)

        # Normalize (remove spaces/punctuation and lowercase)
        norm = normalize(text)

        # Validate length >= 4 (count after normalization)
        if len(norm) < 4:
            print("\nError: Please enter a string with 4 or more letters/digits after removing spaces/punctuation!")
            sys.exit(1)

        # Check palindrome
        if is_palindrome(norm):
            print(f"\nResult: '{text}' is a palindrome.")
        else:
            print(f"\nResult: '{text}' is NOT a palindrome.")

    except Exception as e:
        print("An error occurred:", e)
        sys.exit(2)
