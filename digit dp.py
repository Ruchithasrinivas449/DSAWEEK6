from functools import lru_cache


def count_with_digit_sum_at_most(limit, target):
    digits = str(limit)

    @lru_cache(None)
    def dp(position, current_sum, is_tight):
        if current_sum > target:
            return 0

        if position == len(digits):
            return 1

        largest_digit = int(digits[position]) if is_tight else 9
        total = 0

        for digit in range(largest_digit + 1):
            next_tight = is_tight and (digit == largest_digit)
            total += dp(position + 1, current_sum + digit, next_tight)

        return total

    return dp(0, 0, True)