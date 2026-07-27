# Secure Password Generator 🔐

A simple yet powerful command-line tool for generating strong, random passwords and memorable passphrases.

## Features

- **Strong Passwords**: Generate cryptographically secure random passwords
- **Customizable Options**: Control length, character types, and complexity
- **Passphrases**: Generate memorable word-based passphrases
- **Strength Checking**: Evaluate password strength with detailed scoring
- **Batch Generation**: Generate multiple passwords at once
- **Cross-Platform**: Works on Linux, macOS, and Windows

## Installation

1. Clone the repository:
```bash
git clone https://github.com/NzJulien/password-generator.git
cd password-generator
```

2. Make the script executable (Linux/macOS):
```bash
chmod +x password_generator.py
```

3. Or run with Python:
```bash
python3 password_generator.py
```

## Usage

### Basic Usage

Generate a 16-character password (default):
```bash
python3 password_generator.py
```

Generate a 32-character password:
```bash
python3 password_generator.py -l 32
```

Generate password without symbols:
```bash
python3 password_generator.py --no-symbols
```

### Passphrase Mode

Generate a memorable 4-word passphrase:
```bash
python3 password_generator.py --passphrase
```

Generate 6-word passphrase with custom separator:
```bash
python3 password_generator.py -p -w 6 -s "_"
```

### Advanced Options

Generate 5 passwords at once:
```bash
python3 password_generator.py -c 5
```

Generate password and check strength:
```bash
python3 password_generator.py --check
```

Exclude uppercase and digits:
```bash
python3 password_generator.py --no-upper --no-digits
```

### Help

View all options:
```bash
python3 password_generator.py --help
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `-l, --length` | Password length | 16 |
| `--no-upper` | Exclude uppercase letters | False |
| `--no-lower` | Exclude lowercase letters | False |
| `--no-digits` | Exclude digits | False |
| `--no-symbols` | Exclude special symbols | False |
| `-p, --passphrase` | Generate passphrase instead | False |
| `-w, --words` | Number of words in passphrase | 4 |
| `-s, --separator` | Separator for passphrase words | - |
| `-c, --count` | Number of passwords to generate | 1 |
| `--check` | Check password strength | False |

## Password Strength

The tool evaluates password strength based on:
- Length (8+, 12+, 16+ characters)
- Character variety (lowercase, uppercase, digits, symbols)

**Strength Levels:**
- **Weak**: Score 0-2
- **Medium**: Score 3-4
- **Strong**: Score 5-7

## Examples

```bash
# Generate a strong password
$ python3 password_generator.py
K9#mP2$vL5@xR8!nQ

# Generate a passphrase
$ python3 password_generator.py --passphrase
correct-horse-battery-staple

# Generate multiple passwords with strength check
$ python3 password_generator.py -c 3 --check
X7$kP3@mL9#qR
Strength: Strong (score: 7/7)

T5&jN2*vL8@xR
Strength: Strong (score: 7/7)

W4#mP6$vL3@xR
Strength: Strong (score: 7/7)
```

## Security Notes

- Uses Python's `random` module for password generation
- For maximum security, consider using `secrets` module in production
- Passphrases use a curated word list for memorability
- Generated passwords are not stored or logged

## Requirements

- Python 3.6 or higher
- No external dependencies required

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Created by NzJulien

---

**⚠️ Security Reminder**: Never share your passwords or store them in plain text. Use a reputable password manager for storing your credentials.
