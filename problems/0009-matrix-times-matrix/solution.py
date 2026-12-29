def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if not a or not b or not a[0] or not b[0] or len(a[0]) != len(b):
        return -1

    rows_a, cols_a = len(a), len(a[0])
    cols_b = len(b[0])

    c = [[0 for _ in range(cols_b)] for _ in range(rows_a)]

    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                c[i][j] += a[i][k] * b[k][j]

    return c