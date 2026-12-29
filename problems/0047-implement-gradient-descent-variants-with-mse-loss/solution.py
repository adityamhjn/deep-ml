import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    w = weights.copy().astype(float)
    m = len(X)

    for epoch in range(n_epochs):
        
        if method == 'batch':
            predictions = np.dot(X, w)
            errors = predictions - y
            gradient = (2 / m) * np.dot(X.T, errors)
            w = w - learning_rate * gradient

        elif method == 'stochastic':
            for i in range(m):
                X_i = X[i : i + 1]   
                y_i = y[i : i + 1]   
                
                predictions = np.dot(X_i, w)
                errors = predictions - y_i
                gradient = 2 * np.dot(X_i.T, errors)
                w = w - learning_rate * gradient

        elif method == 'mini_batch':
            for i in range(0, m, batch_size):
                X_b = X[i : i + batch_size]
                y_b = y[i : i + batch_size]
                k = len(X_b)  
                
                predictions = np.dot(X_b, w)
                errors = predictions - y_b
                gradient = (2 / k) * np.dot(X_b.T, errors)
                w = w - learning_rate * gradient

    return w
