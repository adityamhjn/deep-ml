def effect(paths):
    if not paths:
        return 0

    total_effect = 0

    for path in paths:
        path_product = 1
        for rate in path:
            path_product *= rate
        total_effect += path_product

    return total_effect
