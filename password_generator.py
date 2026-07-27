#!/usr/bin/env python3
"""
Secure Password Generator
A simple command-line tool for generating strong, random passwords
"""

import random
import string
import argparse
import sys


def generate_password(length=16, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    """
    Generate a random password with specified criteria
    
    Args:
        length: Password length (default: 16)
        use_upper: Include uppercase letters (default: True)
        use_lower: Include lowercase letters (default: True)
        use_digits: Include digits (default: True)
        use_symbols: Include special symbols (default: True)
    
    Returns:
        Generated password string
    """
    chars = ""
    
    if use_upper:
        chars += string.ascii_uppercase
    if use_lower:
        chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation
    
    if not chars:
        raise ValueError("At least one character type must be selected")
    
    password = ''.join(random.choice(chars) for _ in range(length))
    return password


def generate_passphrase(word_count=4, separator="-"):
    """
    Generate a memorable passphrase using random words
    
    Args:
        word_count: Number of words in passphrase (default: 4)
        separator: Separator between words (default: "-")
    
    Returns:
        Generated passphrase string
    """
    word_list = [
        "correct", "horse", "battery", "staple", "secure", "random", "cloud", "mountain",
        "river", "forest", "ocean", "desert", "planet", "galaxy", "star", "moon",
        "tiger", "eagle", "dolphin", "panda", "koala", "wolf", "bear", "lion",
        "thunder", "lightning", "rainbow", "sunset", "sunrise", "breeze", "storm",
        "crystal", "diamond", "emerald", "silver", "golden", "bronze", "platinum",
        "adventure", "journey", "quest", "mission", "explore", "discover", "create",
        "harmony", "balance", "peace", "freedom", "justice", "wisdom", "courage"
    ]
    
    words = random.sample(word_list, min(word_count, len(word_list)))
    passphrase = separator.join(words)
    return passphrase


def check_password_strength(password):
    """
    Check password strength and return a score
    
    Args:
        password: Password to check
    
    Returns:
        Tuple of (strength_score, strength_label)
    """
    score = 0
    
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    
    if score <= 2:
        return score, "Weak"
    elif score <= 4:
        return score, "Medium"
    else:
        return score, "Strong"


def main():
    parser = argparse.ArgumentParser(
        description="Secure Password Generator - Generate strong, random passwords",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                    # Generate a 16-character password
  %(prog)s -l 32             # Generate a 32-character password
  %(prog)s --no-symbols       # Generate password without symbols
  %(prog)s --passphrase       # Generate a memorable passphrase
  %(prog)s -p -w 6           # Generate 6-word passphrase
        """
    )
    
    parser.add_argument(
        "-l", "--length",
        type=int,
        default=16,
        help="Password length (default: 16)"
    )
    
    parser.add_argument(
        "--no-upper",
        action="store_true",
        help="Exclude uppercase letters"
    )
    
    parser.add_argument(
        "--no-lower",
        action="store_true",
        help="Exclude lowercase letters"
    )
    
    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Exclude digits"
    )
    
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Exclude special symbols"
    )
    
    parser.add_argument(
        "-p", "--passphrase",
        action="store_true",
        help="Generate a memorable passphrase instead of password"
    )
    
    parser.add_argument(
        "-w", "--words",
        type=int,
        default=4,
        help="Number of words in passphrase (default: 4)"
    )
    
    parser.add_argument(
        "-s", "--separator",
        type=str,
        default="-",
        help="Separator for passphrase words (default: '-')"
    )
    
    parser.add_argument(
        "-c", "--count",
        type=int,
        default=1,
        help="Number of passwords to generate (default: 1)"
    )
    
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check password strength"
    )
    
    args = parser.parse_args()
    
    try:
        if args.passphrase:
            for _ in range(args.count):
                passphrase = generate_passphrase(args.words, args.separator)
                print(passphrase)
                if args.check:
                    score, strength = check_password_strength(passphrase)
                    print(f"Strength: {strength} (score: {score}/7)")
        else:
            for _ in range(args.count):
                password = generate_password(
                    length=args.length,
                    use_upper=not args.no_upper,
                    use_lower=not args.no_lower,
                    use_digits=not args.no_digits,
                    use_symbols=not args.no_symbols
                )
                print(password)
                if args.check:
                    score, strength = check_password_strength(password)
                    print(f"Strength: {strength} (score: {score}/7)")
                    
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
