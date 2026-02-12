# ===============================
# PROBLEM 1
# Sum of distinct elements
# ===============================

def sum_distinct(set1, set2):
    sum_value = 0

    # Add elements from set1 that are NOT in set2
    for i in range(len(set1)):
        found = False
        for j in range(len(set2)):
            if set1[i] == set2[j]:
                found = True
                break
        if not found:
            sum_value += set1[i]

    # Add elements from set2 that are NOT in set1
    for i in range(len(set2)):
        found = False
        for j in range(len(set1)):
            if set2[i] == set1[j]:
                found = True
                break
        if not found:
            sum_value += set2[i]

    return sum_value


# Example test
set1 = [3, 1, 7, 9]
set2 = [2, 4, 1, 9, 3]

result = sum_distinct(set1, set2)
print("Sum of distinct elements:", result)


# ===============================
# PROBLEM 2
# Dot Product using Procedure
# ===============================

def dot_product(v1, v2, n, ps):
    ps[0] = 0
    for i in range(n):
        ps[0] += v1[i] * v2[i]


# Algorithm to check orthogonality
def check_orthogonal_pairs():
    n = int(input("Enter number of pairs: "))

    for pair in range(n):
        size = int(input("Enter vector size: "))

        v1 = []
        v2 = []

        print("Enter elements of first vector:")
        for i in range(size):
            v1.append(int(input()))

        print("Enter elements of second vector:")
        for i in range(size):
            v2.append(int(input()))

        ps = [0]  # Using list to simulate pass by reference
        dot_product(v1, v2, size, ps)

        if ps[0] == 0:
            print("Vectors are orthogonal")
        else:
            print("Vectors are NOT orthogonal")


# ===============================
# Dot Product using Function
# ===============================

def dot_product_function(v1, v2):
    result = 0
    for i in range(len(v1)):
        result += v1[i] * v2[i]
    return result


def check_orthogonal_pairs_function():
    n = int(input("Enter number of pairs: "))

    for pair in range(n):
        size = int(input("Enter vector size: "))

        v1 = []
        v2 = []

        print("Enter elements of first vector:")
        for i in range(size):
            v1.append(int(input()))

        print("Enter elements of second vector:")
        for i in range(size):
            v2.append(int(input()))

        result = dot_product_function(v1, v2)

        if result == 0:
            print("Vectors are orthogonal")
        else:
            print("Vectors are NOT orthogonal")