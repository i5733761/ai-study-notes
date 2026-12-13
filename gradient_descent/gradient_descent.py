"""Gradient descent basics: loss, learning rate, one step at a time."""

def loss(w: float) -> float:
    return w * w

def gradient(w: float) -> float:
    return 2 * w

def step(w: float, lr: float) -> float:
    return w - lr * gradient(w)

def run(w0: float = 2.4, lr: float = 0.3, steps: int = 6) -> list[float]:
    w = w0
    history = [w]
    for _ in range(steps):
        w = step(w, lr)
        history.append(w)
    return history

if __name__ == "__main__":
    for i, w in enumerate(run()):
        print(i, round(w, 4), round(loss(w), 4))
