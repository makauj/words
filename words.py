from __future__ import annotations

import argparse
import os
from collections import Counter
from pathlib import Path


def can_spell(word: str, letters_counter: Counter[str]) -> bool:
	"""Return True if every character in word can be formed from letters_counter."""
	word_counter = Counter(word)
	return all(word_counter[ch] <= letters_counter[ch] for ch in word_counter)


def find_candidate_dictionary_path() -> Path | None:
	"""Try common dictionary file locations across operating systems."""
	# Respect an explicit environment override first.
	from_env = os.environ.get("WORDS_DICTIONARY")
	if from_env:
		candidate = Path(from_env)
		if candidate.exists() and candidate.is_file():
			return candidate

	candidates = [
		# Repository-local fallback.
		Path(__file__).with_name("words.txt"),
		# Linux / macOS
		Path("/usr/share/dict/words"),
		Path("/usr/dict/words"),
		# Git for Windows word list (if installed)
		Path(r"C:\Program Files\Git\usr\share\dict\words"),
		Path(r"C:\Program Files (x86)\Git\usr\share\dict\words"),
	]

	for candidate in candidates:
		if candidate.exists() and candidate.is_file():
			return candidate
	return None


def load_dictionary_words(dictionary_path: Path) -> list[str]:
	"""Load valid words from a dictionary file (one word per line)."""
	words: set[str] = set()
	with dictionary_path.open("r", encoding="utf-8", errors="ignore") as file:
		for raw in file:
			clean = raw.strip()
			if clean.isalpha():
				words.add(clean.lower())
	return sorted(words)


def find_spellable_words(letters: str, words: list[str], min_len: int = 2) -> list[str]:
	"""Return words buildable from letters and containing the first input letter."""
	letters = letters.lower().strip()
	letters_counter = Counter(letters)
	letters_set = set(letters)
	required_letter = letters[0]
	max_len = len(letters)

	matches = [
		word
		for word in words
		if min_len <= len(word) <= max_len
		and required_letter in word
		and set(word) <= letters_set
		and can_spell(word, letters_counter)
	]
	matches.sort(key=lambda w: (-len(w), w))
	return matches


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(
		description="Find words case-insensitively where every match includes the first letter.",
	)
	parser.add_argument(
		"letters",
		help="Input letters (any case); the first letter is required in every match (example: reactsd).",
	)
	parser.add_argument(
		"--dict",
		dest="dictionary_path",
		default=None,
		help="Path to a dictionary file (one word per line).",
	)
	parser.add_argument(
		"--min-len",
		type=int,
		default=2,
		help="Minimum word length to include (default: 2).",
	)
	parser.add_argument(
		"--exact-input-len",
		type=int,
		default=None,
		help="Require the input letter string to be this exact length.",
	)
	return parser.parse_args()


def main() -> None:
	args = parse_args()
	# Normalize once so matching is case-insensitive.
	letters = args.letters.lower().strip()

	if not letters.isalpha():
		raise SystemExit("Please provide letters only (A-Z, no spaces or punctuation).")

	if len(letters) < 4:
		raise SystemExit("Please provide at least 4 letters.")

	if args.exact_input_len is not None and len(letters) != args.exact_input_len:
		raise SystemExit(f"Please provide exactly {args.exact_input_len} letters.")

	if args.min_len < 1:
		raise SystemExit("--min-len must be at least 1.")

	dictionary_path = Path(args.dictionary_path) if args.dictionary_path else find_candidate_dictionary_path()
	if dictionary_path is None:
		raise SystemExit(
			"No dictionary file found automatically. Pass one with --dict <path-to-word-list>."
		)

	if not dictionary_path.exists() or not dictionary_path.is_file():
		raise SystemExit(f"Dictionary file not found: {dictionary_path}")

	words = load_dictionary_words(dictionary_path)
	matches = find_spellable_words(letters, words, min_len=args.min_len)

	print(f"Using dictionary: {dictionary_path}")
	print(f"Letters: {letters}")
	print(f"Required letter: {letters[0]}")
	print(f"Found {len(matches)} words:")
	for word in matches:
		print(word)


if __name__ == "__main__":
	main()
