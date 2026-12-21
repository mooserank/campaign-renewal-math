"""Compare two scenarios in whole currency units.

>>> net(8, 320, 1200, 560, 0)
800
>>> net(5, 320, 1200, 560, 0)
-160
>>> net(6, 300, 1200, 0, 1000)
-400
>>> threshold(1000, 250)
4
"""


def net(jobs, contribution, fee, overtime, displaced):
    return jobs * contribution - fee - overtime - displaced


def threshold(cost, per_job):
    return (cost + per_job - 1) // per_job


def run(args):
    if args.low > args.high or args.contribution == 0:
        parser.error("use low <= high and positive contribution")
    cost = args.fee + args.overtime + args.displaced
    print(f"Break-even jobs: {threshold(cost, args.contribution)}")
    for count in (args.low, args.high):
        result = net(count, args.contribution, args.fee, args.overtime, args.displaced)
        print(f"{count} jobs: {result:+,} after costs")

import argparse


def nonnegative(value):
    result = int(value)
    if result < 0:
        raise argparse.ArgumentTypeError("use a nonnegative whole number")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test an SEO renewal against overtime, displaced work and uncertain attribution.")
    parser.add_argument("low", type=nonnegative)
    parser.add_argument("high", type=nonnegative)
    parser.add_argument("contribution", type=nonnegative)
    parser.add_argument("fee", type=nonnegative)
    parser.add_argument("overtime", type=nonnegative)
    parser.add_argument("displaced", type=nonnegative)
    run(parser.parse_args())
