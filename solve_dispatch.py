import sys
from typing import List


def compute_min_skips_to_make_a_win(inventory_units: int, dispatch_you: int, dispatch_coworker: int) -> int:
    """Return the minimum number of coworker skips needed so that 'you' (A) land the final dispatch.

    - Each full (A then B) cycle removes (dispatch_you + dispatch_coworker) units.
    - Without skips, the winner depends on remainder r = inventory % (a + b):
      * r in [1..a]  -> A finishes without any skips
      * r in [a+1..a+b] or r == 0 -> B finishes without skips
    - Each coworker skip effectively gives you one extra A turn before the next B turn,
      reducing the needed remainder by 'dispatch_you'. Therefore, the minimal number of
      skips needed is ceil(max(0, r - a) / a), with r == 0 treated as r = a + b.
    """
    a = dispatch_you
    b = dispatch_coworker
    cycle = a + b
    remainder = inventory_units % cycle
    if remainder == 0:
        remainder = cycle
    extra_needed = remainder - a
    if extra_needed <= 0:
        return 0
    # Ceil division of extra_needed by a
    return (extra_needed + a - 1) // a


def max_credits(inventories: List[int], dispatch_you: int, dispatch_coworker: int, max_skips: int) -> int:
    """Compute the maximum number of warehouses finished by 'you' (A), given limited coworker skips.

    Strategy:
    - For each warehouse, compute how many coworker skips are needed to make A finish it.
    - Items already finished by A require 0 skips.
    - For the rest, greedily pick warehouses requiring the fewest skips until we run out of skips.
    """
    required_skips: List[int] = []
    a = dispatch_you
    b = dispatch_coworker

    already_a_finishes = 0
    for h in inventories:
        needed = compute_min_skips_to_make_a_win(h, a, b)
        if needed == 0:
            already_a_finishes += 1
        else:
            required_skips.append(needed)

    required_skips.sort()

    credits = already_a_finishes
    remaining_skips = max_skips
    for needed in required_skips:
        if needed <= remaining_skips:
            remaining_skips -= needed
            credits += 1
        else:
            break

    return credits


def _read_all_ints_from_stdin() -> List[int]:
    data = sys.stdin.read().strip().split()
    if not data:
        return []
    try:
        return [int(x) for x in data]
    except ValueError:
        raise SystemExit("Input contains non-integer tokens.")


def main() -> None:
    """CLI: expects
    n a b skips
    h1 h2 ... hn

    Prints the maximum credits as an integer to stdout.
    """
    tokens = _read_all_ints_from_stdin()
    if not tokens:
        # No stdin provided; show brief usage and exit with code 0
        print("Usage: Provide input as: n a b skips\\nfollowed by n inventory values on the next line.")
        return

    if len(tokens) < 4:
        raise SystemExit("Expected at least four integers: n a b skips.")

    n, a, b, k = tokens[0], tokens[1], tokens[2], tokens[3]
    if n < 0:
        raise SystemExit("n must be non-negative.")
    if a <= 0 or b <= 0:
        raise SystemExit("dispatch values a and b must be positive.")
    if k < 0:
        raise SystemExit("skips must be non-negative.")

    if len(tokens) < 4 + n:
        raise SystemExit(f"Expected {n} inventory values, but got {len(tokens) - 4}.")

    inventories = tokens[4:4 + n]

    result = max_credits(inventories, a, b, k)
    print(result)


if __name__ == "__main__":
    main()