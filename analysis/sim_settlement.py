#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""《结算》最小示意模拟（C 级；模型值不是读数）。

六个玩具模型，只输出方向性结果：
  S1 不对易（π/x 两序）: 终点差 Δ 随耦合 c 的变化；c=0 -> Δ=0。
  S2 事件边界→主观时间读数: 事件率 r 与锚点密度 a 成正比；t_subj 比值随 a 比单调。
  S3 慢基线弛豫（短视频三时相）: 基线 b 弛豫到近期事件率 a；消费中 a/b>1，戒断后 a/b<1。
  S4 离线弛豫与稀疏读出（睡眠/梦）: 节点密度比（梦/清醒）与稀疏读出后的记忆保留。
  S5 可归类度阈值（白噪音 vs 歌词）: 边界熵成本 c(u)；u<u_c 时进不了深度沉浸。
  S6 δ 尖峰（梦情绪 / 小说首读）: 代价项暂停 -> 尖峰+快衰减；锚点数决定尖峰后记忆。
  S7 弱元层序参量 η: η=g_rec/g_decay；η<1 嵌套衰减（梯度），η>=1 递归自持（相变）。
  S8 对称破缺分岔（桥①）: Landau 型 ℱ(m)=r m^2+u m^4+v m^3；r=0 为阈值；v≠0 出滞回。

用法:  python analysis/sim_settlement.py
"""
from __future__ import annotations
import math
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def s1():
    print("== S1 不对易：MD vs DM ==")
    print("c\t|MDv-DMv|")
    v = (1.0, 0.0)
    for c in (0.0, 0.25, 0.5, 1.0, 2.0):
        def M(x, p):  return (x + c * p, p)
        def D(x, p):  return (x, p + c * x)
        x1, p1 = M(*v); x1, p1 = D(x1, p1)
        x2, p2 = D(*v); x2, p2 = M(x2, p2)
        delta = math.hypot(x1 - x2, p1 - p2)
        print(f"{c:.2f}\t{delta:.3f}")
    print("判读：c=0（可分离/无共享预算）-> Δ=0；c>0 -> Δ>0。方向性成立，数值仅示意。\n")


def s2():
    print("== S2 事件边界密度与主观时间读数 ==")
    print("r(事件/秒)\tt_subj/t_obj(相对)")
    base = 0.1
    for r in (0.05, 0.1, 0.2, 0.5, 1.0):
        print(f"{r:.2f}\t{r / base:.2f}")
    print("判读：r 与主观时长读数同向单调；反向或无相关则读数作废。数值仅示意。\n")


def s3():
    """三时相：清醒基线 -> 消费中（高事件率）-> 戒断后（低事件率）。
    读数定义：tempo = a / b（>1 感觉快，<1 感觉慢）；b 以 tau 弛豫到 a。"""
    print("== S3 慢基线弛豫：短视频三时相（示意） ==")
    tau, dt = 10.0, 1.0
    a_base, a_high, a_low = 0.10, 1.00, 0.05
    b = a_base

    def run(a, steps):
        nonlocal b
        out = []
        for i in range(steps):
            b += (a - b) * dt / tau
            if i + 1 in (1, 5, 10, 30, 60):
                out.append((i + 1, b, a / b))
        return out

    print(f"tau={tau}  a_base={a_base}  a_high={a_high}  a_low(戒断后)={a_low}")
    print("时相\t步\tb\ttempo=a/b(>1 快,<1 慢)")
    for ph, a, steps in (("基线", a_base, 60), ("消费中", a_high, 60), ("戒断后", a_low, 60)):
        for st, bb, tp in run(a, steps):
            print(f"{ph}\t{st}\t{bb:.3f}\t{tp:.2f}")
    # 恢复时间：戒断后 b 回到基线 ±10% 所需步数（τ 单位）
    steps_to_recover = 0
    b_tmp = 1.0  # 消费 60 步后的近似值，下面重算
    b2 = a_base
    for _ in range(60):
        b2 += (a_high - b2) * dt / tau
    while abs(b2 - a_base) > 0.1 * a_base and steps_to_recover < 5000:
        b2 += (a_low - b2) * dt / tau
        steps_to_recover += 1
    print(f"戒断后回到基线 ±10% 所需步数 = {steps_to_recover}（≈{steps_to_recover/tau:.1f} τ）")
    print("判读：消费中 a/b>1（变快）；戒断后 a/b<1（变慢/难熬）；基线被抬高，恢复慢于 τ。数值仅示意。\n")


def s4():
    """离线弛豫 + 稀疏读出：节点密度比与记忆保留。
    梦/清醒节点密度比 = 读出节点数 k / 同时长清醒事件数 N（稀疏）。
    离线弛豫：未加固节点权重 w <- w*exp(-T/tau_relax)；被代价/锚点加固的节点保留 1。"""
    print("== S4 离线弛豫与稀疏读出（睡眠/梦）（示意） ==")
    N = 1000
    T, tau_relax = 1.0, 0.25
    decay = math.exp(-T / tau_relax)
    print("稀疏度 k/N\t梦/清醒节点密度比\t保留(0 锚点)\t保留(10% 锚点)\t保留(50% 锚点)")
    for frac in (0.02, 0.05, 0.10, 0.25):
        k = max(1, int(N * frac))
        density_ratio = k / N
        cols = []
        for anchor_frac in (0.0, 0.10, 0.50):
            n_a = k * anchor_frac
            keep = (n_a * 1.0 + (k - n_a) * decay) / k
            cols.append(keep)
        print(f"{frac:.2f}\t\t{density_ratio:.3f}\t\t\t{cols[0]:.3f}\t\t{cols[1]:.3f}\t\t{cols[2]:.3f}")
    print(f"（离线弛豫一步 T={T}，tau_relax={tau_relax} -> 未加固节点衰减到 {decay:.3f}）")
    print("判读：稀疏度 k/N 只改「密度比」（梦/清醒）；记忆保留率只由锚点比例决定（0% 锚点 -> 衰减到 0.018；50% -> 0.509）。")
    print("对照：Erlacher 2014 只给「逐帧≈等速、运动任务更长」；本模拟不预测时间流速，只预测节点密度比与保留率。数值仅示意。\n")


def s5():
    """可归类度阈值：边界熵成本 c(u) = (1-u)*c_max；
    进入深度沉浸（π 选择「忽略外部」）的概率 P = 1/(1+exp((θ-c(u))/s))。"""
    print("== S5 可归类度阈值（白噪音 vs 歌词/对话）（示意） ==")
    c_max, theta, s = 1.0, 0.6, 0.05
    print("u(可归类度)\tc=(1-u)*c_max\tP(进入深度沉浸)")
    for u in (0.0, 0.1, 0.3, 0.35, 0.4, 0.45, 0.5, 0.7, 0.9, 1.0):
        c = (1 - u) * c_max
        p = 1.0 / (1.0 + math.exp((c - theta) / s))
        print(f"{u:.2f}\t\t{c:.2f}\t\t{p:.3f}")
    # 阈值附近的临界 u
    u_c = 1 - theta / c_max
    print(f"阈值的临界可归类度 u_c = {u_c:.2f}（c(u_c)=θ）")
    print("判读：白噪音 u≈0（不可识别）-> c 超过 θ -> 进不了「忽略外部」；歌词/对话 u 高（可语义降权）-> 可进。")
    print("可检验预测：白噪与带语义背景的深度沉浸进入率有差。数值仅示意。\n")


def s6():
    """δ 尖峰：代价项 β 暂停 -> 情绪 A(t)=A0*exp(-t/tau_d)；记忆 M(t)=A0*exp(-t/tau_m)。
    A0 ∝ 预测误差 PE × (1-先验固化程度)；tau_m ∝ 锚点数 n_a。"""
    print("== S6 δ 尖峰（梦情绪 / 小说首读）（示意） ==")
    tau_d = 1.0   # 分钟级（示意）
    print("情形\t\tPE\t先验固化f\tA0\tA(t=1min)\tA(t=5min)\t锚点n_a\tM(1h)")
    cases = [
        ("梦（普通场景）", 1.00, 0.00, 0),
        ("小说首读", 1.00, 0.10, 1),
        ("小说再读", 0.15, 0.90, 1),
        ("现实极端情景(长尾)", 0.90, 0.15, 5),
    ]
    for name, pe, fam, na in cases:
        A0 = pe * (1.0 - fam)
        tau_m = 0.5 + 0.6 * na  # 小时（示意）：锚点越多，记忆衰减越慢
        a1 = A0 * math.exp(-1.0 / tau_d)
        a5 = A0 * math.exp(-5.0 / tau_d)
        m1h = A0 * math.exp(-1.0 / tau_m)
        print(f"{name}\t{pe:.2f}\t{fam:.2f}\t\t{A0:.2f}\t{a1:.3f}\t\t{a5:.4f}\t\t{na}\t\t{m1h:.3f}")
    print("判读：首读/梦（PE 高、先验未固化）-> A0 高；再读（先验已固化）-> A0 低；")
    print("      尖峰 5 分钟内快速衰减（tau_d 分钟级）；尖峰后记忆由锚点数 n_a 决定（梦 0 -> 衰减最快）。")
    print("可检验预测：首读 vs 重读的情绪峰值（皮电/瞳孔）；梦报告情绪峰值与场景日常性、记忆消退的关系。数值仅示意。\n")


def s7():
    """弱元层序参量 η = g_rec/g_decay（桥②示意）。
    可达第 k 阶递归（「我知道他知道…」）的概率 = η^(k-1)；期望嵌套层数 = 1/(1-η)（η<1）。
    阈值 η=1：跨过则期望层数发散（有限预算下截断 -> 断层差距）。"""
    print("== S7 弱元层序参量 η（梯度的形状；η 本身是示意参数，不是读数） ==")
    print("η\t期望嵌套层数 1/(1-η)\t可达2阶 η\t可达3阶 η^2\t可达4阶 η^3")
    for eta in (0.10, 0.30, 0.50, 0.65, 0.80, 0.95, 0.99, 1.00):
        if eta < 1.0:
            exp_layers = 1.0 / (1.0 - eta)
            print(f"{eta:.2f}\t{exp_layers:6.2f}\t\t{eta:.3f}\t\t{eta**2:.3f}\t\t{eta**3:.4f}")
        else:
            print(f"{eta:.2f}\t   inf（阈值：递归自持）\t1.000\t\t1.000\t\t1.0000")
    print("判读：η<1 时可达高阶概率按 η^(k-1) 衰减（蚂蚁->狮子->虎鲸->猪狗海豚->黑猩猩乌鸦是连续带）；")
    print("      η→1 期望层数发散，跨过 η=1 即「一下最多」的断层（人类相变）。")
    print("      真实 η 需用三个候选读数估（元认知敏感度／嵌套可达深度／交流递归度量）；0、1、3 级目前无实验(N/A)。数值仅示意。\n")


def s8():
    """对称破缺分岔（桥①示意）：ℱ(m) = r m^2 + u m^4 + v m^3 - h m,
    r = kT*T - kS*beta*sigma0*(M-1) - kC*lam*c0*(M-1). 阈值 r=0。"""
    print("== S8 对称破缺分岔（Landau 型；桥①示意） ==")
    kT = kS = kC = 1.0
    T, sigma0, c0 = 1.0, 1.0, 1.0
    M, u, lam, h = 5.0, 1.0, 0.05, 0.0
    grid = [i / 200.0 for i in range(0, 201)]

    def minimise(r, v):
        best, bm = None, 0.0
        for m in grid:
            F = r * m * m + u * m ** 4 + v * m ** 3 - h * m
            if best is None or F < best:
                best, bm = F, m
        return bm, best

    print("β(耗散权重)\tr\t|m*|（v=0 叉式）\t|m*|（v=0.3 一阶）")
    for beta in (0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.40):
        r = kT * T - kS * beta * sigma0 * (M - 1) - kC * lam * c0 * (M - 1)
        m0, _ = minimise(r, 0.0)
        m1, _ = minimise(r, 0.3)
        print(f"{beta:.2f}\t\t{r:+.2f}\t{m0:.3f}\t\t\t{m1:.3f}")
    r_crit_beta = (kT * T - kC * lam * c0 * (M - 1)) / (kS * sigma0 * (M - 1))
    print(f"阈值：β+λ 的临界和 = {kT*T/(kS*sigma0*(M-1)):.3f}（M={int(M)}, λ={lam} -> β_c≈{r_crit_beta:.3f}）")
    print("极限检验：K→∞（λ→0）且 β→0 -> r>0 -> 只有对称解（对应否证线 F3）。")
    print("v≠0 -> 一阶分岔与滞回（选支跳跃、不可逆）；v=0 -> 叉式，|m*|=sqrt(-r/2u)。数值仅示意。\n")


if __name__ == "__main__":
    s1(); s2(); s3(); s4(); s5(); s6(); s7(); s8()
