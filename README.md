# Words Puzzle Solver

A simple command-line puzzle solver that finds dictionary words you can build from a set of letters.

The solver is case-insensitive and enforces one puzzle rule:

- Every found word must include the first input letter.

## How It Works

Given an input letter set, the solver:

- Loads words from a dictionary file (local `words.txt` by default).
- Normalizes words and input letters to lowercase.
- Keeps only alphabetic words.
- Filters to words that:
  - Use only the provided letters,
  - Do not use any letter more times than it appears in the input,
  - Include the first input letter,
  - Meet the minimum length.
- Sorts results by length (longest first), then alphabetically.

## Requirements

- Python 3.10+

## Usage

Run from this folder:

```bash
python words.py <letters> [--dict PATH] [--min-len N] [--exact-input-len N]
```

### Arguments

- `letters`: Input letters (case-insensitive). Must contain alphabetic characters only.

### Options

- `--dict PATH`: Path to dictionary file (one word per line).
- `--min-len N`: Minimum word length to include. Default is `2`.
- `--exact-input-len N`: Require input to be exactly `N` letters.

## Examples

Basic run:

```bash
python words.py rajntio --exact-input-len 7
```

Minimum length filter:

```bash
python words.py rajntio --exact-input-len 7 --min-len 5
```

Mixed-case input (same result):

```bash
python words.py RaJnTiO --exact-input-len 7 --min-len 5
```

Custom dictionary path:

```bash
python words.py rajntio --dict ./my_words.txt --exact-input-len 7
```

## Dictionary Discovery Order

If `--dict` is not provided, the script checks:

1. `WORDS_DICTIONARY` environment variable.
2. Local `words.txt` in the same folder as `words.py`.
3. Common system dictionary paths.

## Notes

- Input must be letters only (no spaces, punctuation, or digits).
- Input must be at least 4 letters.
- Dictionary entries that are uppercase or mixed case are supported.
