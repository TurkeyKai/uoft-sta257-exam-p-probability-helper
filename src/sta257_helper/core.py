"""Core STA257 / Exam P probability distributions, Bayes theorem, and insurance policy modifications."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class PolicyModificationResult:
    """Expected insurer payment under ordinary deductible d, policy limit u, and coinsurance."""

    ground_up_mean: float
    expected_payment_per_loss: float
    expected_payment_per_payment: float
    loss_elimination_ratio: float
    prob_exceeds_deductible: float


def binomial_pmf(k: int, n: int, p: float) -> float:
    if k < 0 or k > n:
        return 0.0
    return math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))


def poisson_pmf(k: int, lam: float) -> float:
    if k < 0:
        return 0.0
    return math.exp(-lam) * (lam ** k) / math.factorial(k)


def normal_cdf(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    return 0.5 * (1.0 + math.erf((x - mu) / (sigma * math.sqrt(2.0))))


def bayes_posterior(priors: Sequence[float], likelihoods: Sequence[float]) -> list[float]:
    """Compute posterior probabilities P(H_i | E) given priors P(H_i) and likelihoods P(E | H_i)."""
    joints = [p * l for p, l in zip(priors, likelihoods)]
    denom = sum(joints)
    if denom <= 0:
        raise ValueError("Total evidence probability must be positive.")
    return [j / denom for j in joints]


def exponential_policy_modification(
    theta: float,
    deductible: float = 0.0,
    limit: float | None = None,
    coinsurance: float = 1.0,
) -> PolicyModificationResult:
    """Exact Exam P insurer payment for Exponential(mean=theta) loss with deductible d & limit u."""
    if theta <= 0 or deductible < 0:
        raise ValueError("Require theta > 0 and deductible >= 0.")
    s_d = math.exp(-deductible / theta)
    if limit is None:
        e_loss = coinsurance * theta * s_d
    else:
        if limit <= deductible:
            e_loss = 0.0
        else:
            e_loss = coinsurance * theta * (s_d - math.exp(-limit / theta))
    e_pay = (e_loss / s_d) if s_d > 0 else 0.0
    ler = 1.0 - (e_loss / (coinsurance * theta)) if coinsurance > 0 else 1.0
    return PolicyModificationResult(theta, e_loss, e_pay, ler, s_d)


def pareto_policy_modification(
    alpha: float,
    theta: float,
    deductible: float = 0.0,
    limit: float | None = None,
    coinsurance: float = 1.0,
) -> PolicyModificationResult:
    """Exact Exam P insurer payment for two-parameter Pareto(alpha > 1, theta) loss."""
    if alpha <= 1.0 or theta <= 0:
        raise ValueError("Require alpha > 1 (finite mean) and theta > 0.")
    ground_up = theta / (alpha - 1.0)

    def lev(x: float) -> float:
        return ground_up * (1.0 - (theta / (theta + x)) ** (alpha - 1.0))

    s_d = (theta / (theta + deductible)) ** alpha
    e_x_minus_d = ground_up - lev(deductible)
    if limit is None:
        e_loss = coinsurance * e_x_minus_d
    else:
        e_loss = coinsurance * max(0.0, lev(limit) - lev(deductible))
    e_pay = e_loss / s_d if s_d > 0 else 0.0
    ler = 1.0 - (e_loss / (coinsurance * ground_up)) if coinsurance > 0 else 1.0
    return PolicyModificationResult(ground_up, e_loss, e_pay, ler, s_d)


def generate_exam_p_problem(seed: int | None = None) -> dict[str, str]:
    """Generate a randomized SOA Exam P / STA257 practice question with solution."""
    rng = random.Random(seed)
    kind = rng.choice(["exp_deductible", "pareto_limit", "bayes"])
    if kind == "exp_deductible":
        theta = rng.choice([500.0, 1000.0, 2000.0])
        d = rng.choice([100.0, 250.0, 500.0])
        res = exponential_policy_modification(theta, deductible=d)
        return {
            "topic": "Exponential Loss with Deductible",
            "question": f"Loss X ~ Exponential(mean=${theta:,.0f}) has an ordinary deductible of ${d:,.0f}. Find E[Y^L] (per loss), E[Y^P] (per payment), and LER.",
            "solution": f"E[Y^L]=${res.expected_payment_per_loss:,.2f}, E[Y^P]=${res.expected_payment_per_payment:,.2f}, LER={res.loss_elimination_ratio:.2%}.",
        }
    if kind == "pareto_limit":
        alpha = rng.choice([2.5, 3.0, 4.0])
        theta = rng.choice([1000.0, 2000.0])
        d = 500.0
        u = 3000.0
        res = pareto_policy_modification(alpha, theta, deductible=d, limit=u)
        return {
            "topic": "Pareto Loss with Deductible & Policy Limit",
            "question": f"Loss X ~ Pareto(alpha={alpha}, theta={theta:,.0f}) has deductible ${d:,.0f} and policy limit ${u:,.0f}. Find expected payment per loss E[Y^L].",
            "solution": f"E[Y^L] = E[X^u] - E[X^d] = ${res.expected_payment_per_loss:,.2f} (LER={res.loss_elimination_ratio:.2%}).",
        }
    post = bayes_posterior([0.3, 0.5, 0.2], [0.02, 0.05, 0.12])
    return {
        "topic": "Bayes Theorem (Risk Classification)",
        "question": "Drivers are 30% Preferred (q=2%), 50% Standard (q=5%), 20% High-Risk (q=12%). Given a claim occurred, find P(High-Risk | Claim).",
        "solution": f"P(High-Risk | Claim) = {post[2]:.4f} ({post[2]:.2%}).",
    }
