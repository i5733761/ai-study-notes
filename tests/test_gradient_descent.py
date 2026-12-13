import unittest
from gradient_descent.gradient_descent import gradient, loss, run, step

class TestGradientDescent(unittest.TestCase):
    def test_loss(self):
        self.assertEqual(loss(3), 9)
    def test_gradient(self):
        self.assertEqual(gradient(3), 6)
    def test_step_moves_toward_zero(self):
        self.assertLess(abs(step(2.4, 0.3)), 2.4)
    def test_run_decreases_loss(self):
        history = run()
        self.assertLess(loss(history[-1]), loss(history[0]))

if __name__ == "__main__":
    unittest.main()
