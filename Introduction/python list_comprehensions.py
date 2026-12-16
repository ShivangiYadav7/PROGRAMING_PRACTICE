
# Problem: HackerRank - List Comprehensions
# Description: Generate all 3D grid coordinates [i, j, k] where 0 <= i <= x,
#              0 <= j <= y, 0 <= k <= z, and (i + j + k) != n.

if __name__ == '__main__':
    # Read the three cuboid dimensions (x, y, z) and the target sum (n)
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())

    # Use list comprehension to build all valid [i, j, k] coordinates
    # range(val + 1) ensures the upper bound 'val' is included (0 to val)
    # The 'if' clause filters out any coordinate whose sum equals n
    result = [
        [i, j, k]
        for i in range(x + 1)
        for j in range(y + 1)
        for k in range(z + 1)
        if (i + j + k) != n
    ]

    # Print the resulting list in lexicographic increasing order
    print(result)
