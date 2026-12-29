def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    n_features = len(vectors)
    n_observations = len(vectors[0])
    
    means = [sum(feature) / n_observations for feature in vectors]
    
    centered = [
        [x - means[i] for x in vectors[i]]
        for i in range(n_features)
    ]
    
    cov_matrix = [
        [
            sum(centered[i][k] * centered[j][k] for k in range(n_observations)) / (n_observations - 1)
            for j in range(n_features)
        ]
        for i in range(n_features)
    ]
    
    return cov_matrix