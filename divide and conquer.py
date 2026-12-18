def divide_and_conquer_dp(n, groups, cost):
    """
    cost(left, right) returns the cost of one group covering
    items from left through right, inclusive.

    Indices are 0-based.
    """
    infinity = float("inf")
    previous = [infinity] * n

    # Base case: one group covers items 0 through i.
    for i in range(n):
        previous[i] = cost(0, i)

    for group in range(2, groups + 1):
        current = [infinity] * n

        def compute(left, right, opt_left, opt_right):
            if left > right:
                return

            middle = (left + right) // 2
            best_split = -1
            best_value = infinity

            last_split = min(middle - 1, opt_right)

            for split in range(opt_left, last_split + 1):
                value = previous[split] + cost(split + 1, middle)

                if value < best_value:
                    best_value = value
                    best_split = split

            current[middle] = best_value

            if left <= middle - 1:
                compute(left, middle - 1, opt_left, best_split)

            if middle + 1 <= right:
                compute(middle + 1, right, best_split, opt_right)

        compute(group - 1, n - 1, group - 2, n - 2)
        previous = current

    return previous[n - 1]