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
    def test_memoryless_exponential_per_payment_equals_theta(self) -> None:
        # Memoryless property: without a policy limit, E[Y^P] == theta regardless of deductible!
        for d in (100.0, 350.0, 900.0):
            res = exponential_policy_modification(theta=1000.0, deductible=d, limit=None)
            self.assertAlmostEqual(res.expected_payment_per_payment, 1000.0, places=9)
            self.assertGreater(res.loss_elimination_ratio, 0.0)
            self.assertLess(res.loss_elimination_ratio, 1.0)

    def test_exponential_limit_and_coinsurance_reduce_expected_payment(self) -> None:
        unlim = exponential_policy_modification(theta=1000.0, deductible=250.0, limit=None, coinsurance=1.0)
        lim = exponential_policy_modification(theta=1000.0, deductible=250.0, limit=3000.0, coinsurance=0.8)
        self.assertLess(lim.expected_payment_per_loss, unlim.expected_payment_per_loss)
        self.assertGreater(lim.loss_elimination_ratio, unlim.loss_elimination_ratio)

    def test_heavy_tailed_pareto_per_payment_exceeds_ground_up_mean(self) -> None:
        # For Pareto without a limit, E[Y^P] = (theta + d) / (alpha - 1) > E[X]
        res = pareto_policy_modification(alpha=3.0, theta=2000.0, deductible=500.0, limit=None)
        self.assertAlmostEqual(res.ground_up_mean, 1000.0, places=8)
        self.assertAlmostEqual(res.expected_payment_per_payment, 1250.0, places=8)
        self.assertAlmostEqual(res.expected_payment_per_loss, 640.0, places=8)

    def test_bayes_posterior_normalizes_and_shifts_toward_high_likelihood(self) -> None:
        post = bayes_posterior([0.3, 0.5, 0.2], [0.02, 0.05, 0.12])
        self.assertAlmostEqual(sum(post), 1.0, places=10)
        self.assertAlmostEqual(post[2], 0.024 / 0.055, places=8)

    def test_core_distributions_normalization_and_symmetry(self) -> None:
        self.assertAlmostEqual(sum(binomial_pmf(k, 8, 0.35) for k in range(9)), 1.0, places=10)
        self.assertAlmostEqual(normal_cdf(0.0), 0.5, places=10)
        self.assertAlmostEqual(normal_cdf(1.5) + normal_cdf(-1.5), 1.0, places=10)
        self.assertAlmostEqual(sum(poisson_pmf(k, 2.0) for k in range(25)), 1.0, places=8)

    def test_exam_p_problem_generator_reproducibility(self) -> None:
        p1 = generate_exam_p_problem(seed=5)
        p2 = generate_exam_p_problem(seed=5)
        self.assertEqual(p1, p2)
        self.assertIn("solution", p1)


if __name__ == "__main__":
    unittest.main()
