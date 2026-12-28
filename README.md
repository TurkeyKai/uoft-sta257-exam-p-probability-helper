# UofT STA257/261 & SOA Exam P Probability Study Helper (Beginner-Friendly Edition)

[![CI](https://github.com/TurkeyKai/uoft-sta257-exam-p-probability-helper/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/uoft-sta257-exam-p-probability-helper/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

> **Beginner-Friendly Guide (English + 中文详解)**  
> Built for students starting **University of Toronto STA257 / STA261 (Probability & Statistics)** and preparing for **SOA Exam P (Probability)**.  
> 专为刚入门多伦多大学 **STA257/261（概率论与数理统计）** 及备考 **SOA Exam P** 的同学打造的零基础分步讲解与保单条款赔付计算工具。
>
> 📖 **Full Step-by-Step Worked Examples & Exam P Walkthrough | 完整手把手分步解题手册**: [docs/STEP_BY_STEP_GUIDE.md](docs/STEP_BY_STEP_GUIDE.md)

---

## 1. What Does This Tool Cover? | 这个工具帮你掌握什么？

SOA Exam P and UofT STA257 test how probability distributions apply to **real insurance risk**:
1. **Core Probability Distributions (核心概率分布)**: Binomial, Poisson, Normal CDF, Exponential, and heavy-tailed Pareto.
2. **Bayes' Theorem for Risk Classification (贝叶斯风险分类)**: Updating the probability that a driver is "High-Risk" given that a claim occurred.
3. **Insurance Policy Modifications (保单免赔额、限额与共同保险 — Exam P 最高频考点！)**: Computing exact expected insurer payments under:
   - **Ordinary Deductible $d$ (普通免赔额)**: Insurer only pays the portion above $d$.
   - **Policy Limit $u$ (保单赔付上限)**: Insurer caps total loss coverage at $u$.
   - **Coinsurance $\alpha$ (共同保险比例)**: Insurer pays fraction $\alpha$ of covered loss.
   - **Loss Elimination Ratio (LER / 损失消除率)**: What percentage of expected claims is eliminated by adding a deductible/limit.

---

## 2. Step-by-Step Quick Start | 零基础运行步骤

1. **Step 1 — Offline Browser Calculator (浏览器离线计算器)**:  
   Double-click `docs/index.html` to interactively adjust Mean Loss $\theta$, Deductible $d$, and Policy Limit $u$, and watch $E[Y^L]$, $E[Y^P]$, and LER update live.  
   直接双击 `docs/index.html`，无需装环境即可在浏览器里实时调节免赔额与保单限额，观察赔付期望和 LER 的变化。
2. **Step 2 — Run the Python CLI & Exam P Drills (命令行运行与随机刷题)**:
   ```bash
   PYTHONPATH=src python3 -m sta257_helper --practice 3 --seed 42
   ```
3. **Step 3 — Run Unit Tests (运行单元测试)**:
   ```bash
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```

---

## 3. Core Concepts & Step-by-Step Worked Examples | 核心概念与分步推导

### Concept 1: Per-Loss $Y^L$ vs. Per-Payment $Y^P$ (单次损失赔付 vs 单次理赔赔付)
This is the **#1 concept beginners confuse on Exam P**!  
这是 Exam P 新手**最容易混淆的第一大考点**：
- **Per-Loss Random Variable ($Y^L$ / 按每次损失计)**: Includes losses smaller than the deductible $d$ where the insurer pays **$0**.
  $$Y^L = (X - d)_+ = \max(0, X - d)$$
- **Per-Payment Random Variable ($Y^P$ / 按每次实际理赔计)**: Conditioned on the loss **exceeding** the deductible ($X > d$).
  $$E[Y^P] = \frac{E[Y^L]}{P(X > d)} = \frac{E[Y^L]}{S_X(d)}$$

**Worked Example — Exponential Memoryless Magic (指数分布无记忆性分步例题)**:  
Suppose loss $X \sim \text{Exponential}(\text{mean } \theta = \$1,000)$ with an ordinary deductible $d = \$250$ and no limit:
- **Step 1 (Probability a claim occurs / 触发理赔的概率)**: $S_X(250) = e^{-250/1000} = e^{-0.25} = 0.7788$.
- **Step 2 (Expected payment per loss / 单次损失期望赔付)**: $E[Y^L] = \theta e^{-d/\theta} = 1000 \times 0.7788 = \$778.80$.
- **Step 3 (Expected payment per payment / 单次实际理赔期望)**: $E[Y^P] = \frac{778.80}{0.7788} = \$1,000.00$!  
  > **中文惊艳结论**：因为指数分布具有**无记忆性（Memoryless Property）**，只要没有保单上限，一旦损失超过免赔额，超出部分的期望永远还是 $\theta = \$1,000$！
- **Step 4 (Loss Elimination Ratio / 损失消除率)**: $\text{LER} = 1 - \frac{E[Y^L]}{E[X]} = 1 - 0.7788 = 22.12\%$.

---

### Concept 2: Deductible + Policy Limit via Limited Expected Value (同时有免赔额与上限)
Using the **Limited Expected Value** $E[X \wedge x] = \int_0^x S_X(t)\,dt$:
$$E[Y^L] = \alpha \cdot \big(E[X \wedge u] - E[X \wedge d]\big)$$
> **中文记忆口诀**：保险公司只赔“在 $d$ 和 $u$ 之间的那一段损失”，所以直接用**上限截断期望减去免赔额截断期望**，再乘以共同保险比例 $\alpha$！

---

### Concept 3: Bayes' Theorem in Actuarial Risk Classification (贝叶斯定理)
Suppose drivers are 30% Preferred ($q=2\%$), 50% Standard ($q=5\%$), and 20% High-Risk ($q=12\%$). Given a driver had a claim, what is $P(\text{High-Risk} \mid \text{Claim})$?
- **Step 1 (Total Claim Probability / 全概率公式)**: $P(\text{Claim}) = 0.3(0.02) + 0.5(0.05) + 0.2(0.12) = 0.006 + 0.025 + 0.024 = 0.055$.
- **Step 2 (Bayes Posterior / 贝叶斯后验)**: $P(\text{High-Risk} \mid \text{Claim}) = \frac{0.024}{0.055} = 43.64\%$.

---

## 4. Python API Walkthrough | Python 代码调用示例

```python
from sta257_helper import (
    exponential_policy_modification,
    pareto_policy_modification,
    bayes_posterior,
    generate_exam_p_problem,
)

# Step 1: Exponential loss with deductible $250 and policy limit $3,000 (指数损失保单条款)
exp_res = exponential_policy_modification(theta=1000.0, deductible=250.0, limit=3000.0)
print(f"E[Y^L]=${exp_res.expected_payment_per_loss:.2f}, LER={exp_res.loss_elimination_ratio:.2%}")

# Step 2: Heavy-tailed Pareto(alpha=3, theta=2000) loss (重尾帕累托损失)
par_res = pareto_policy_modification(alpha=3.0, theta=2000.0, deductible=500.0, limit=5000.0)
print(f"Pareto E[Y^L]=${par_res.expected_payment_per_loss:.2f}, E[Y^P]=${par_res.expected_payment_per_payment:.2f}")

# Step 3: Bayes risk classification (贝叶斯风险分类)
post = bayes_posterior(priors=[0.3, 0.5, 0.2], likelihoods=[0.02, 0.05, 0.12])
print(f"P(High-Risk | Claim) = {post[2]:.2%}")
```

---

## 5. Common Beginner Pitfalls | 新手常见易错点
1. **Policy Limit $u$ vs. Maximum Covered Loss**: Read carefully whether a problem says *"maximum payment is $M$"* (meaning loss cap is $u = d + M$) vs. *"policy limit on ground-up loss is $u$"* (meaning max payment is $u - d$).
2. **Pareto Parameterization**: On SOA Exam P, the two-parameter Pareto survival function is $S(x) = \left(\frac{\theta}{x + \theta}\right)^\alpha$ for $x > 0$, with mean $\frac{\theta}{\alpha - 1}$ (only finite when $\alpha > 1$!).
