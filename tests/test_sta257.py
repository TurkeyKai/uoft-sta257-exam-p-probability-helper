"""Unit tests for uoft-sta257-exam-p-probability-helper."""

from __future__ import annotations

import unittest

from sta257_helper import (
    bayes_posterior,
    binomial_pmf,
    exponential_policy_modification,
    generate_exam_p_problem,
    normal_cdf,
    pareto_policy_modification,
    poisson_pmf,
)


class TestSTA257Helper(unittest.TestCase):
    def test_memoryless_exponential_per_payment(self) -> None:
        # Memoryless property: without a policy limit, E[Y^P] == theta regardless of deductible!
        res = exponential_policy_modification(theta=1000.0, deductible=350.0, limit=None)
        self.assertAlmostEqual(res.expected_payment_per_payment, 1000.0, places=9)
        self.assertGreater(res.loss_elimination_ratio, 0.0)

    def test_pareto_bayes_and_distributions(self) -> None:
        res = pareto_policy_modification(alpha=3.0, theta=1000.0, deductible=200.0, limit=2000.0)
        self.assertLess(res.expected_payment_per_loss, res.ground_up_mean)
        post = bayes_posterior([0.5, 0.5], [0.2, 0.8])
        self.assertAlmostEqual(post[1], 0.8, places=10)
        self.assertAlmostEqual(sum(binomial_pmf(k, 5, 0.3) for k in range(6)), 1.0, places=10)
        self.assertAlmostEqual(normal_cdf(0.0), 0.5, places=10)
        self.assertGreater(poisson_pmf(2, 2.0), 0.25)
        self.assertIn("solution", generate_exam_p_problem(seed=5))


if __name__ == "__main__":
    unittest.main()
