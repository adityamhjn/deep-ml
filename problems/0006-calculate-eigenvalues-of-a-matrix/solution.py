def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    (a,b), (c,d)= matrix
    t=a+d
    disc = (t**2- 4*(a*d - b*c))**0.5
    eigenvalues= sorted([(t + disc) / 2, (t - disc) / 2], reverse=True)
    return eigenvalues