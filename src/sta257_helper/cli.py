"""CLI for UofT STA257/261 & SOA Exam P Helper."""

from __future__ import annotations

import argparse
from typing import Sequence

from .core import exponential_policy_modification, generate_exam_p_problem, pareto_policy_modification


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sta257-helper", description="UofT STA257 & Exam P Probability Helper CLI.")
    parser.add_argument("--practice", type=int, default=3)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)

    exp_res = exponential_policy_modification(theta=1000.0, deductible=250.0, limit=3000.0)
    par_res = pareto_policy_modification(alpha=3.0, theta=2000.0, deductible=500.0, limit=5000.0)
    print(f"Exp(1000) d=250, u=3000 -> E[Y^L]=${exp_res.expected_payment_per_loss:,.2f} | LER={exp_res.loss_elimination_ratio:.2%}")
    print(f"Pareto(3,2000) d=500, u=5000 -> E[Y^L]=${par_res.expected_payment_per_loss:,.2f} | LER={par_res.loss_elimination_ratio:.2%}")
    print("\n=== Exam P Practice Problems ===")
    for i in range(args.practice):
        p = generate_exam_p_problem(seed=args.seed + i)
        print(f"[{i+1}] ({p['topic']}) {p['question']}\n    -> {p['solution']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
