def odd_or_even(arr):
    return "even" if sum(arr) % 2 == 0 else "odd"


if __name__ == "__main__":
    print(odd_or_even([0]))            # even
    print(odd_or_even([0, 1, 2]))      # odd
    print(odd_or_even([0, 1, 2, 3]))   # even
    print(odd_or_even([1, 3, 5]))      # odd
    print(odd_or_even([]))             # even
