#!/usr/bin/env python3

# Written by Gem Newman. This work is licensed under the MPL2 License.


from argparse import ArgumentParser
from random import randint
from math import log10


def main():
    parser = ArgumentParser(description='Rolls dice!')
    parser.add_argument('number', help='The number of dice to roll. Defaults '
                        'to 1.', type=int, nargs='?', default=1)
    parser.add_argument('-d', help='The number of sides on each die. Defaults '
                        'to 6.', type=int, default=6)
    args = parser.parse_args()

    results = [randint(1, args.d) for n in range(args.number)]

    digits = int(log10(max(results))) + 1
    line = '━' * digits

    total = f'  Total: {sum(results)}' if args.number > 1 else ''

    print(f'┏━{line}━┓ ' * len(results))
    print(' '.join(f'┃ {n:>{digits}} ┃' for n in results) + total)
    print(f'┗━{line}━┛ ' * len(results))


if __name__ == '__main__':
    main()
