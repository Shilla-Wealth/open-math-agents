#!/usr/bin/env python3
"""Exact checks of the bounded-run expansion; not a finiteness proof."""
import argparse
import itertools
import json
from pathlib import Path


def expansion(word):
    digits = [int(c) for c in word[::-1]]
    terms = [(0, -digits[0])]
    terms.extend((i, digits[i-1]-digits[i])
                 for i in range(1, len(digits)) if digits[i-1] != digits[i])
    terms.append((len(digits), digits[-1]))
    return terms


def check(word):
    terms = expansion(word)
    runs = 1 + sum(a != b for a, b in zip(word, word[1:]))
    assert len(terms) == runs + 1
    assert sum(c*10**e for e, c in terms) == 9*int(word)
    assert terms[0][0] == 0 and terms[-1][0] == len(word)
    assert all(0 < abs(c) <= 9 for e, c in terms)
    # Prove the dominance inequality for the full lower-term set at
    # each possible highest term. Any subset has an even smaller bound.
    lower_absolute_sum = 0
    for e, c in terms:
        assert abs(c)*10**e > lower_absolute_sum
        lower_absolute_sum += abs(c)*10**e
    return runs, len(terms)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-length', type=int, default=7)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if not 1 <= args.max_length <= 9:
        parser.error('finite implementation check supports lengths 1 through 9')
    counts = []
    for length in range(1, args.max_length+1):
        count = 0
        for digits in itertools.product('3579', repeat=length):
            check(''.join(digits))
            count += 1
        counts.append({'length': length, 'words_checked': count})
    examples = []
    for word in ['3', '735', '739935', '357937935933375',
                 '3'*100+'7'*101+'9'*102,
                 '9'*250+'3'*100+'5'*8+'7'*200]:
        runs, terms = check(word)
        examples.append({'length': len(word), 'runs': runs, 'terms': terms})
    result = {
        'status': 'all exact signed-expansion and dominance checks passed',
        'scope': 'finite implementation evidence; unrestricted proof is in bounded_runs.md',
        'alphabet': [3, 5, 7, 9],
        'counts': counts,
        'additional_examples': examples,
        'original_target_proved': False,
        'counterexample_found': False,
    }
    text = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
