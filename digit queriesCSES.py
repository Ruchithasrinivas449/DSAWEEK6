def digit_at_position(k):
    digits_per_number = 1
    first_number = 1

    # Skip complete groups of numbers with the same digit count.
    while True:
        numbers_in_group = 9 * first_number
        digits_in_group = numbers_in_group * digits_per_number

        if k <= digits_in_group:
            break

        k -= digits_in_group
        digits_per_number += 1
        first_number *= 10

    # Find which number contains the requested digit.
    number_offset = (k - 1) // digits_per_number
    digit_offset = (k - 1) % digits_per_number
    number = first_number + number_offset

    return str(number)[digit_offset]


q = int(input())

for _ in range(q):
    k = int(input())
    print(digit_at_position(k))