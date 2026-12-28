# STA257/261 & SOA Exam P — Step-by-Step Worked Examples & Study Walkthrough
# 多伦多大学 STA257/261 / SOA Exam P 概率与保单条款手把手分步解题手册

> **How to Use This Guide | 使用方法**  
> Every Exam P & STA257 question follows a repeatable 4-step pattern: **Identify Distribution → Write Event/Payoff Piecewise → Apply Survival Integral / Bayes → Sanity-Check Bounds**. Use this guide alongside `docs/index.html` and the Python CLI!

---

## Walkthrough 1: Bayes' Theorem for Risk Classification (贝叶斯风险分类经典题)

**Problem**: An auto insurer classifies drivers into 30% Preferred ($2\%$ claim probability), 50% Standard ($5\%$), and 20% High-Risk ($12\%$). A randomly chosen driver files a claim. What is the posterior probability they are High-Risk?
- **Step 1 — List Priors & Likelihoods (列出先验与似然)**:
  - $P(P)=0.30, P(S)=0.50, P(H)=0.20$
  - $P(C\mid P)=0.02, P(C\mid S)=0.05, P(C\mid H)=0.12$
- **Step 2 — Law of Total Probability (全概率公式算分母)**:
  $$P(C) = 0.30(0.02) + 0.50(0.05) + 0.20(0.12) = 0.006 + 0.025 + 0.024 = 0.055$$
- **Step 3 — Bayes' Posterior (分子除以分母)**:
  $$P(H \mid C) = \frac{0.024}{0.055} = 43.64\%$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from sta257_helper import bayes_posterior; print([round(x,4) for x in bayes_posterior([0.3,0.5,0.2],[0.02,0.05,0.12])])"
  ```

---

## Walkthrough 2: Ordinary Deductible — $E[Y^L]$ vs $E[Y^P]$ (免赔额与指数无记忆性)

**Problem**: Loss $X \sim \text{Exponential}(\theta = 1000)$ has an ordinary deductible $d = 250$ and no policy limit. Find $E[Y^L]$, $E[Y^P]$, and the Loss Elimination Ratio (LER).
- **Step 1 — Survival function of Exponential (写出指数生存函数)**:
  $$S_X(x) = e^{-x / \theta} \implies S_X(250) = e^{-0.25} = 0.778801$$
- **Step 2 — Expected payment per loss $E[Y^L]$ (用生存函数积分法秒杀！)**:
  $$E[Y^L] = \int_d^\infty S_X(x)\,dx = \int_{250}^\infty e^{-x/1000}\,dx = 1000 \cdot e^{-0.25} = \$778.80$$
- **Step 3 — Expected payment per payment $E[Y^P]$ (条件期望)**:
  $$E[Y^P] = \frac{E[Y^L]}{S_X(d)} = \frac{1000 e^{-0.25}}{e^{-0.25}} = \$1,000.00 \quad (\text{Memoryless Property!})$$
- **Step 4 — Loss Elimination Ratio (损失消除率)**:
  $$\text{LER} = 1 - \frac{E[Y^L]}{E[X]} = 1 - 0.778801 = 22.12\%$$

---

## Walkthrough 3: Deductible + Policy Limit + Coinsurance (免赔额 + 保单上限 + 共保组合题)

**Problem**: Loss $X \sim \text{Exponential}(\theta = 1000)$ has deductible $d = 250$, policy limit on ground-up loss $u = 3000$, and coinsurance $\alpha = 0.80$. Find $E[Y^L]$.
- **Step 1 — Write the piecewise insurer payment (写出分段赔付函数)**:
  $$Y^L = \begin{cases} 0 & X \le 250 \\ 0.80(X - 250) & 250 < X \le 3000 \\ 0.80(3000 - 250) = 2200 & X > 3000 \end{cases}$$
- **Step 2 — Apply the Darth Vader / Limited Expected Value Rule (截断期望万能公式)**:
  $$E[Y^L] = \alpha \int_d^u S_X(x)\,dx = \alpha \cdot \theta \left(e^{-d/\theta} - e^{-u/\theta}\right)$$
- **Step 3 — Substitute numbers**:
  $$E[Y^L] = 0.80 \times 1000 \times (e^{-0.25} - e^{-3.0}) = 800 \times (0.778801 - 0.049787) = \$583.21$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from sta257_helper import exponential_policy_modification; print(exponential_policy_modification(1000, 250, 3000, 0.80))"
  ```

---

## Walkthrough 4: Heavy-Tailed Pareto Loss Modification (重尾帕累托分布保单条款)

**Problem**: $X \sim \text{Pareto}(\alpha = 3, \theta = 2000)$ with deductible $d = 500$ and no limit. Find $E[X]$, $E[Y^L]$, and $E[Y^P]$.
- **Step 1 — Ground-up mean (原始损失均值，必须检查 $\alpha > 1$!)**:
  $$E[X] = \frac{\theta}{\alpha - 1} = \frac{2000}{3 - 1} = \$1,000$$
- **Step 2 — Key Pareto Shift Property (帕累托超额平移神技)**:
  Given $X > d$, the excess loss $(X - d \mid X > d) \sim \text{Pareto}(\alpha, \theta + d)$!
  $$E[Y^P] = \frac{\theta + d}{\alpha - 1} = \frac{2000 + 500}{2} = \$1,250 \quad (> E[X] \text{ because Pareto is heavy-tailed!})$$
- **Step 3 — Multiply by $S_X(d)$ to get $E[Y^L]$**:
  $$S_X(500) = \left(\frac{2000}{2500}\right)^3 = 0.512 \implies E[Y^L] = 0.512 \times 1250 = \$640.00$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from sta257_helper import pareto_policy_modification; print(pareto_policy_modification(3.0, 2000.0, 500.0, None))"
  ```

---

## Walkthrough 5: Exam P Sanity-Check Rules (考场防错速查)
1. **Heavy tail vs Light tail**: For Exponential, $E[Y^P] = E[X]$ (no limit); for Pareto (heavy tail), $E[Y^P] > E[X]$; for Uniform (light tail), $E[Y^P] < E[X]$.
2. **Always check $0 \le \text{LER} \le 1$** and **$E[Y^L] \le E[Y^P]$** (because dividing by $S_X(d) \le 1$ can only increase the expectation!).
