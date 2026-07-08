###########################
# 6.0002 Problem Set 1b: Space Change
# Name:
# Collaborators:
# Time:
# Author: charz, cdenise

# ================================
# Part B: Golden Eggs
# ================================

# Problem 1
def dp_make_weight(egg_weights, target_weight, memo={}):
    """
    Find number of eggs to bring back, using the smallest number of eggs. Assumes there is
    an infinite supply of eggs of each weight, and there is always a egg of value 1.

    Parameters:
    egg_weights - tuple of integers, available egg weights sorted from smallest to largest value (1 = d1 < d2 < ... < dk)
    target_weight - int, amount of weight we want to find eggs to fit
    memo - dictionary, OPTIONAL parameter for memoization (you may not need to use this parameter depending on your implementation)

    Returns: int, smallest number of eggs needed to make target weight
    """
    # TODO: Your code here

    # Use None instead of {} to avoid the mutable default argument bug.
    # Initialize memo dictionary if not provided.
    if memo is None:
        memo = {}

    # Base case: if target_weight is 0, no eggs are needed.
    # Return a tuple: (num_eggs, eggs_combo, weight_achieved).
    if target_weight == 0:
        return (0, [], 0)

    # If we've already solved this subproblem, return the stored result.
    if target_weight in memo:
        return memo[target_weight]

    # Initialize "best" as worst case:
    # num_eggs = infinity, eggs_combo = empty list, weight_achieved = 0.
    best = (float('inf'), [], 0)

    # Try each egg weight to see if it can fit in the remaining capacity.
    for egg in egg_weights:
        if egg <= target_weight:
            # Recursively solve the smaller subproblem (remaining weight).
            num_eggs, eggs_combo, weight_achieved = dp_make_weight(
                egg_weights, target_weight - egg, memo
            )

            # Build a candidate solution by adding this egg.
            candidate = (num_eggs + 1, eggs_combo +
                         [egg], weight_achieved + egg)

            # Update best if candidate uses fewer eggs,
            # or if it ties in egg count but achieves more weight.
            if candidate[0] < best[0] or (candidate[0] == best[0] and candidate[2] > best[2]):
                best = candidate

    # If no egg fit, reset best to an empty solution.
    if best[0] == float("inf"):
        best = (0, [], 0)

    # Store the result in memo to avoid recomputation later.
    memo[target_weight] = best

    # Return the best solution found for this target_weight.
    return best


# EXAMPLE TESTING CODE, feel free to add more if you'd like
if __name__ == '__main__':
    egg_weights = (1, 5, 10, 25)
    n = 99
    print("Egg weights = (1, 5, 10, 25)")
    print("n = 99")
    print("Expected ouput: 9 (3 * 25 + 2 * 10 + 4 * 1 = 99)")
    print("Actual output:", dp_make_weight(egg_weights, n))
    print()
