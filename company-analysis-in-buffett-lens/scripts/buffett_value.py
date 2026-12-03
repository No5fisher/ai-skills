#!/usr/bin/env python3
"""Buffett Lens 估值与回看工具（价值信条）。

子命令：
  value     两阶段内在价值、目标回报反推最高买入价、现价隐含回报与隐含预期
  lookback  十年回报拆解（生意增长 × 估值变化 × 分红），输入 JSON

示例：
  python3 buffett_value.py value --oe 18.73 --price 1106.21 --roe 0.25 --b 0.45
  python3 buffett_value.py lookback lookback.json

value 参数：
  --oe     标准化每股所有者收益（三年平均，扣除股权激励）
  --price  当前股价（与 oe 同币种）
  --roe    增量 Cash ROE（新投入资本的回报，现实上限 0.25）
  --b      再投资比例（所有者收益中留存再投资的比例）
  --k      市场要求回报，默认 0.09
  --gT     竞争优势期结束后的长期增长，默认 0.03
  --T      竞争优势期年数，默认 10
lookback JSON 字段：
  P0, P1, D（持有期累计每股分红，除息日在 (T0,T1]），days（T1−T0 天数），
  F0, F1（买卖两端各三年的每股所有者 FCF 列表），
  E0, E1（可选，两端各三年的每股所有者收益列表，用于第二口径）
"""
import argparse, json, math, sys

ROE_CAP = 0.25


def fair_multiple(roe, b, k, gT, T, t=0):
    """t 年末的公允价值 / 当年所有者收益（以 t=0 所有者收益为 1 归一）。"""
    g = b * roe
    oe = (1 + g) ** t
    v = 0.0
    for s in range(t + 1, T + 1):
        oe *= 1 + g
        v += oe * (1 - b) / (1 + k) ** (s - t)
    oeT = (1 + g) ** T
    tv = oeT * (1 + gT) * (1 - gT / roe) / (k - gT)
    return v + tv / (1 + k) ** (T - t)


def max_entry(r, N, roe, b, k, gT, T, exit_mult=None):
    """达到目标回报 r 的最高买入倍数（价格 / 当前所有者收益）。exit_mult=None 表示退出时按公允价。"""
    g = b * roe
    pv = sum((1 + g) ** t * (1 - b) / (1 + r) ** t for t in range(1, N + 1))
    if exit_mult is None:
        ex = fair_multiple(roe, b, k, gT, T, t=min(N, T)) if N <= T else fair_multiple(roe, b, k, gT, T, T) * (1 + gT) ** (N - T)
    else:
        ex = exit_mult * (1 + g) ** N
    return pv + ex / (1 + r) ** N


def solve(f, target, lo, hi, increasing=True, it=200):
    for _ in range(it):
        m = (lo + hi) / 2
        v = f(m)
        if (v < target) == increasing:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def implied_irr(M0, N, roe, b, k, gT, T, exit_mult=None):
    return solve(lambda r: max_entry(r, N, roe, b, k, gT, T, exit_mult), M0, -0.5, 1.0, increasing=False)


def cmd_value(a):
    if a.roe > ROE_CAP:
        print(f"⚠ 增量 Cash ROE {a.roe:.0%} 超过 25% 现实上限，结果按 {a.roe:.0%} 计算，解读时需说明理由。")
    if a.roe <= a.gT:
        sys.exit("增量 ROE 必须大于长期增长率 gT。")
    M0 = a.price / a.oe
    fair = fair_multiple(a.roe, a.b, a.k, a.gT, a.T)
    g = a.b * a.roe
    print("# 价值信条：内在价值与安全边际\n")
    print(f"- 当前价 {a.price:,.2f}；每股所有者收益 {a.oe:,.2f}；当前倍数 {M0:.1f}×（所有者收益收益率 {1/M0:.2%}）")
    print(f"- 可分配 FCF 收益率（所有者收益 × (1−再投资比例) ÷ 价格）：{(1-a.b)/M0:.2%}")
    print(f"- 假设：增量 ROE {a.roe:.0%}，再投资 {a.b:.0%} → 竞争优势期每股增速 {g:.2%}，持续 {a.T} 年后回落到 {a.gT:.0%}；市场要求回报 {a.k:.1%}")
    mos = f"安全边际 {1 - M0 / fair:.0%}" if M0 < fair else "无安全边际"
    print(f"- 公允倍数 {fair:.1f}× → 公允价 {fair*a.oe:,.2f}；现价相对公允 {M0/fair-1:+.0%}（{mos}）\n")
    print("## 达到目标年化的最高买入价（退出时按公允价）\n")
    print("| 目标年化 | 十年：最高价 | 十年：需打折 | 五年：最高价 | 五年：需打折 |")
    print("|---|---|---|---|---|")
    for r in (0.10, 0.13, 0.16):
        row = []
        for N in (10, 5):
            m = max_entry(r, N, a.roe, a.b, a.k, a.gT, a.T)
            row += [f"{m*a.oe:,.2f}（{m:.1f}×）", f"打 {m/fair*10:.1f} 折" if m < fair else "无需折扣"]
        print(f"| {r:.0%} | " + " | ".join(row) + " |")
    print("\n## 现价买入的隐含年化回报\n")
    print("| 退出情景 | 十年 | 五年 |")
    print("|---|---|---|")
    for lab, ex in (("价值回归到公允", None), ("倍数维持不变", M0), ("倍数压缩到 20×", 20.0)):
        print(f"| {lab} | {implied_irr(M0,10,a.roe,a.b,a.k,a.gT,a.T,ex):.1%} | {implied_irr(M0,5,a.roe,a.b,a.k,a.gT,a.T,ex):.1%} |")
    # 隐含预期
    def fT(T):
        return fair_multiple(a.roe, a.b, a.k, a.gT, T)
    yrs = next((T for T in range(1, 81) if fT(T) >= M0), None)
    k_imp = solve(lambda k: fair_multiple(a.roe, a.b, k, a.gT, a.T), M0, a.gT + 0.001, 0.5, increasing=False)
    print("\n## 现价隐含的市场预期\n")
    print(f"- 按 {a.k:.0%} 要求回报，需要每股 {g:.1%} 的增长持续约 {yrs if yrs else '80+'} 年才配得上现价。")
    print(f"- 若只给 {a.T} 年高增长期，现价隐含的长期要求回报约 {k_imp:.1%}。")
    print("\n公允倍数随高增长年数的变化：" + "；".join(f"{T} 年 {fT(T):.1f}×" for T in (5, 10, 15, 20, 30)))


def cmd_lookback(path):
    d = json.load(open(path, encoding="utf-8"))
    N = d["days"] / 365.25
    cg = lambda x: x ** (1 / N) - 1
    tr = (d["P1"] + d["D"]) / d["P0"]
    R = cg(tr)
    L = math.log(tr)
    div = 1 + d["D"] / d["P1"]

    def lens(F0s, F1s, name):
        if min(F0s) <= 0 or min(F1s) <= 0:
            return f"| {name} | 不适用（存在 ≤0 的年份） | | | | |"
        F0, F1 = sum(F0s) / len(F0s), sum(F1s) / len(F1s)
        g = F1 / F0
        m = (d["P1"] / F1) / (d["P0"] / F0)
        cgp, cmp_, cdp = R * math.log(g) / L, R * math.log(m) / L, R * math.log(div) / L
        warn = " ⚠不稳健" if F0 / d["P0"] < 0.02 else ""
        return (f"| {name}{warn} | {cgp*100:+.1f} | {cdp*100:+.1f} | {cmp_*100:+.1f} | "
                f"{d['P0']/F0:.1f}× → {d['P1']/F1:.1f}× | {F0/d['P0']:.1%} → {F1/d['P1']:.1%} |")

    print("# 十年回看：回报从哪里来\n")
    print(f"- 年化回报（主口径，分红不再投资）：**{R:.1%}**（总倍数 {tr:.2f}×，N = {N:.2f} 年）")
    print("\n| 口径 | 生意增长 pp | 分红 pp | 估值 pp | 倍数 买→卖 | 收益率 买→卖 |")
    print("|---|---|---|---|---|---|")
    print(lens(d["F0"], d["F1"], "所有者 FCF"))
    if d.get("E0") and d.get("E1"):
        print(lens(d["E0"], d["E1"], "所有者收益"))
    print("\n说明：三项相加 = 年化回报；两口径估值贡献相差 > 3pp 时需解释（资本开支周期、营运资本、预收款）。")


def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    v = sp.add_parser("value")
    v.add_argument("--oe", type=float, required=True)
    v.add_argument("--price", type=float, required=True)
    v.add_argument("--roe", type=float, required=True)
    v.add_argument("--b", type=float, required=True)
    v.add_argument("--k", type=float, default=0.09)
    v.add_argument("--gT", type=float, default=0.03)
    v.add_argument("--T", type=int, default=10)
    lb = sp.add_parser("lookback")
    lb.add_argument("path")
    a = p.parse_args()
    if a.cmd == "value":
        cmd_value(a)
    else:
        cmd_lookback(a.path)


if __name__ == "__main__":
    main()
