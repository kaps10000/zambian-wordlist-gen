# Zambian Wordlist Generator

Generates a synthetic, Zambian-style password wordlist for security testing,
password-strength research, and CTF practice.

All data produced is **fictional**. The name pools are synthetic and are not
intended to identify any real person. Use only against systems you own or are
explicitly authorised to test.

## What it does

`generate_zambian_wordlist.py` builds candidate password strings by combining:

- Zambian-style given names and surnames, grouped by broad ethnic/tribal pools
- Dates of birth and year fragments
- Common numeric suffixes and simple separators

The result is a large plain-text wordlist, one candidate per line, suitable for
use with tools such as Hashcat or John the Ripper.

## Usage

```
python3 generate_zambian_wordlist.py
```

Configuration is at the top of the script:

- `NUM_ROWS`  - number of base persons to generate (multiple candidates each)
- `OUTPUT_FILE` - path of the output file

Edit `OUTPUT_FILE` to a writable location before running (the default points at
`/usr/share/wordlists/`, which needs root).

## Output

The generated `.txt` wordlists are intentionally not committed to this repo
(see `.gitignore`); they are large and fully regenerable by running the script.

## Disclaimer

For authorised security testing and educational use only. The author accepts no
responsibility for misuse.
