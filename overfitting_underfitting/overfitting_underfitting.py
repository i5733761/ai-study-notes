import numpy as np

rng = np.random.default_rng(0)
x_train = np.linspace(0, 1, 12)
y_train = np.sin(2 * np.pi * x_train) + rng.normal(0, 0.15, 12)
x_test = np.linspace(0, 1, 50)
y_test = np.sin(2 * np.pi * x_test)

for degree in [1, 3, 9]:
    coef = np.polyfit(x_train, y_train, degree)
    train_mse = np.mean((np.polyval(coef, x_train) - y_train) ** 2)
    test_mse = np.mean((np.polyval(coef, x_test) - y_test) ** 2)
    print(f"degree={degree} train_mse={train_mse:.4f} test_mse={test_mse:.4f}")
