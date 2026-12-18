def even_binary_sort(arr):
    evens = sorted(x for x in arr if x % 2 == 0)
    odds = sorted(x for x in arr if x % 2 != 0)
    return evens + odds


if __name__ == "__main__":
    print(even_binary_sort([3, 1, 4, 1, 5, 9, 2, 6]))  # [2, 4, 6, 1, 1, 3, 5, 9]
