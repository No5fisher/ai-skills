#!/usr/bin/env python3
"""股东视角财报指标计算（事实层）。

用法: python3 compute_metrics.py data.json
输入格式见附录 F。只计算、不下结论；红旗为启发式提示。
prior_year_reserve_development: 正数 = 有利进展（释放），负数 = 不利进展（补提）。
"""
import json
import math
import statistics
import sys


def g(d, k):
    v = d.get(k)
    return None if v is None else float(v)


def div(a, b):
    if a is None or b is None or b == 0:
        return None
    return a / b


def ssum(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) if vals else None


def cagr(first, last, years):
    if first is None or last is None or years <= 0 or first <= 0 or last <= 0:
        return None
    return (last / first) ** (1 / years) - 1


def pct(x, nd=1):
    return "—" if x is None else f"{x * 100:.{nd}f}%"


def num(x, nd=0):
    if x is None:
        return "—"
    return f"{x:,.{nd}f}"


def ratio(x, nd=2):
    return "—" if x is None else f"{x:.{nd}f}"


def avg(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None


def endpoint_avg(series, head=True, k=3):
    vals = [v for v in series if v is not None]
    if not vals:
        return None
    k = min(k, max(1, len(vals) // 3))
    chunk = vals[:k] if head else vals[-k:]
    return sum(chunk) / len(chunk)


def compute(data):
    meta = data.get("meta", {})
    ys = sorted(data["years"], key=lambda r: r["year"])
    interest_in_fin = bool(meta.get("interest_paid_in_financing"))
    rows = []
    prev = None
    for r in ys:
        o = {"year": r["year"]}
        rev, gp, ni = g(r, "revenue"), g(r, "gross_profit"), g(r, "net_income")
        da, capex, ocf = g(r, "d_and_a"), g(r, "capex"), g(r, "ocf")
        sbc = g(r, "sbc") or 0.0
        lease = g(r, "lease_principal_paid") or 0.0
        intp = g(r, "interest_paid") or 0.0
        wc_raw = [g(r, k) for k in ("accounts_receivable", "inventory", "accounts_payable", "contract_liabilities")]
        has_wc = any(v is not None for v in wc_raw)
        ar, inv, ap, cl = [v or 0.0 for v in wc_raw]
        ppe = g(r, "ppe_net")

        o["revenue"] = rev
        o["net_income"] = ni
        o["gross_margin"] = div(gp, rev)
        # 税率
        tr = div(g(r, "income_tax"), g(r, "pretax_income"))
        tr = 0.25 if tr is None or tr < 0 or tr > 0.5 else tr
        oi = g(r, "operating_income")
        o["nopat"] = None if oi is None else oi * (1 - tr)

        # 调整后经营现金流（租赁本金、利息分类统一）
        adj_ocf = None
        if ocf is not None:
            adj_ocf = ocf - lease - (intp if interest_in_fin else 0.0)
        o["adj_ocf"] = adj_ocf
        o["fcf"] = None if adj_ocf is None or capex is None else adj_ocf - capex
        o["fcf_after_sbc"] = None if o["fcf"] is None else o["fcf"] - sbc
        o["ocf_to_ni"] = div(adj_ocf, ni)
        o["sbc_to_ocf"] = div(sbc, adj_ocf) if sbc else 0.0 if adj_ocf else None

        # 经营性营运资本 & 有形经营资本
        nwc = ar + inv - ap - cl if has_wc else None
        o["nwc"] = nwc
        o["nwc_to_rev"] = div(nwc, rev)
        o["tangible_cap"] = None if ppe is None or nwc is None else nwc + ppe

        # 维持性资本开支：折旧代理 & Greenwald
        maint_da = da
        maint_gw = None
        if capex is not None and prev is not None and rev is not None and prev.get("revenue"):
            ppe_prev = prev.get("ppe_net")
            ppe_ratio = avg([div(ppe, rev), div(ppe_prev, prev["revenue"])])
            d_rev = rev - prev["revenue"]
            if ppe_ratio is not None:
                growth_capex = ppe_ratio * max(d_rev, 0.0)
                maint_gw = max(capex - growth_capex, 0.0)
        o["maint_capex_da"] = maint_da
        o["maint_capex_gw"] = maint_gw

        # 所有者收益（现金口径）：调整后OCF − SBC − 维持性capex，两种估计成区间
        oes = []
        for m in (maint_da, maint_gw):
            if adj_ocf is not None and m is not None:
                oes.append(adj_ocf - sbc - m)
        o["oe_low"] = min(oes) if oes else None
        o["oe_high"] = max(oes) if oes else None
        o["oe_mid"] = avg(oes)
        o["oe_to_ni"] = div(o["oe_mid"], ni)

        # 应计比率
        if prev is not None and ni is not None and adj_ocf is not None:
            ta = avg([g(r, "total_assets"), prev.get("total_assets")])
            o["accrual_ratio"] = div(ni - adj_ocf, ta)
        else:
            o["accrual_ratio"] = None

        # ROTCE / ROE
        if prev is not None:
            o["rotce"] = div(o["nopat"], avg([o["tangible_cap"], prev.get("tangible_cap")]))
            o["roe"] = div(ni, avg([g(r, "total_equity"), prev.get("total_equity")]))
        else:
            o["rotce"] = div(o["nopat"], o["tangible_cap"])
            o["roe"] = div(ni, g(r, "total_equity"))

        # 再投资
        if prev is not None and capex is not None and da is not None and nwc is not None and prev["nwc"] is not None:
            o["reinvestment"] = capex - da + (nwc - prev["nwc"]) + (g(r, "acquisitions") or 0.0)
        else:
            o["reinvestment"] = None

        o["capex_to_da"] = div(capex, da)
        o["capex_to_rev"] = div(capex, rev)
        debt, cash = g(r, "total_debt"), g(r, "cash")
        o["net_debt"] = None if debt is None else debt - (cash or 0.0)
        o["net_debt_to_oe"] = div(o["net_debt"], o["oe_mid"]) if o["oe_mid"] and o["oe_mid"] > 0 else None
        gw = (g(r, "goodwill") or 0.0) + (g(r, "intangibles") or 0.0)
        o["gw_to_equity"] = div(gw, g(r, "total_equity"))
        o["shares"] = g(r, "shares_diluted")
        o["oe_per_share"] = div(o["oe_mid"], o["shares"])
        o["retained"] = None if ni is None else ni - (g(r, "dividends_paid") or 0.0) - (g(r, "buybacks") or 0.0) + (g(r, "share_issuance") or 0.0)
        o["mcap"] = g(r, "market_cap_year_end")
        o["ar"], o["inv"] = ar, inv
        o["ppe_net"] = ppe
        o["total_assets"] = g(r, "total_assets")
        o["total_equity"] = g(r, "total_equity")
        o["capex"], o["sbc"], o["ni_reported"] = capex, sbc, g(r, "net_income_reported")
        o["dividends"], o["buybacks"], o["acq"] = g(r, "dividends_paid"), g(r, "buybacks"), g(r, "acquisitions")

        # 保险
        for k in ("combined_ratio", "underwriting_profit", "float", "prior_year_reserve_development",
                  "book_value_per_share", "nbv", "embedded_value", "csm"):
            o[k] = g(r, k)
        o["float_cost"] = None
        if o["underwriting_profit"] is not None and o["float"]:
            fl = avg([o["float"], prev.get("float") if prev else None])
            o["float_cost"] = div(-o["underwriting_profit"], fl)

        rows.append(o)
        prev = o

    return meta, rows


def summarize(meta, rows):
    n = len(rows)
    span = rows[-1]["year"] - rows[0]["year"]
    S = {"n_years": n, "span": span}
    S["cum_ocf_ni"] = div(ssum(r["adj_ocf"] for r in rows), ssum(r["net_income"] for r in rows))
    S["cum_fcf_ni"] = div(ssum(r["fcf"] for r in rows), ssum(r["net_income"] for r in rows))
    S["cum_fcf_sbc_ni"] = div(ssum(r["fcf_after_sbc"] for r in rows), ssum(r["net_income"] for r in rows))
    S["cum_oe_ni"] = div(ssum(r["oe_mid"] for r in rows), ssum(r["net_income"] for r in rows))
    gms = [r["gross_margin"] for r in rows if r["gross_margin"] is not None]
    S["gm_mean"] = avg(gms)
    S["gm_stdev"] = statistics.pstdev(gms) if len(gms) >= 2 else None
    S["gm_min"] = min(gms) if gms else None
    S["rotce_avg"] = avg(r["rotce"] for r in rows[1:])
    S["roe_avg"] = avg(r["roe"] for r in rows[1:])
    S["accrual_avg"] = avg(r["accrual_ratio"] for r in rows)
    S["sbc_ocf_avg"] = avg(r["sbc_to_ocf"] for r in rows)
    S["capex_da_avg"] = avg(r["capex_to_da"] for r in rows)
    S["nwc_rev_first"] = rows[0]["nwc_to_rev"]
    S["nwc_rev_last"] = rows[-1]["nwc_to_rev"]

    # 增量回报
    reinv = ssum(r["reinvestment"] for r in rows[1:])
    S["cum_reinvestment"] = reinv
    oe_series = [r["oe_mid"] for r in rows]
    nopat_series = [r["nopat"] for r in rows]
    oe0, oe1 = endpoint_avg(oe_series, True), endpoint_avg(oe_series, False)
    np0, np1 = endpoint_avg(nopat_series, True), endpoint_avg(nopat_series, False)
    S["incr_return_oe"] = div(None if oe0 is None or oe1 is None else oe1 - oe0, reinv) if reinv and reinv > 0 else None
    S["incr_return_nopat"] = div(None if np0 is None or np1 is None else np1 - np0, reinv) if reinv and reinv > 0 else None

    # 一美元测试
    m0, m1 = rows[0]["mcap"], rows[-1]["mcap"]
    retained = ssum(r["retained"] for r in rows[1:])
    S["cum_retained"] = retained
    S["one_dollar"] = div(None if m0 is None or m1 is None else m1 - m0, retained) if retained and retained > 0 else None

    # 增长对比
    S["rev_cagr"] = cagr(rows[0]["revenue"], rows[-1]["revenue"], span)
    S["ar_cagr"] = cagr(rows[0]["ar"] or None, rows[-1]["ar"] or None, span)
    S["inv_cagr"] = cagr(rows[0]["inv"] or None, rows[-1]["inv"] or None, span)
    S["oe_cagr"] = cagr(oe0, oe1, span)
    S["shares_cagr"] = cagr(rows[0]["shares"], rows[-1]["shares"], span)
    S["oeps_cagr"] = cagr(rows[0]["oe_per_share"], rows[-1]["oe_per_share"], span)
    S["net_debt_to_oe_last"] = rows[-1]["net_debt_to_oe"]
    S["gw_equity_last"] = rows[-1]["gw_to_equity"]

    # 资本配置去向
    alloc = {k: ssum(r[k] for r in rows) for k in ("capex", "acq", "dividends", "buybacks")}
    S["alloc"] = alloc
    S["cum_ocf"] = ssum(r["adj_ocf"] for r in rows)

    # 保险
    crs = [r["combined_ratio"] for r in rows if r["combined_ratio"] is not None]
    if crs:
        S["cr_avg"] = avg(crs)
        S["cr_years_over_100"] = sum(1 for c in crs if c > (1.0 if c < 5 else 100.0))
    S["float_cost_avg"] = avg(r["float_cost"] for r in rows)
    S["float_cagr"] = cagr(rows[0]["float"], rows[-1]["float"], span)
    S["bvps_cagr"] = cagr(rows[0]["book_value_per_share"], rows[-1]["book_value_per_share"], span)
    dev = [r["prior_year_reserve_development"] for r in rows if r["prior_year_reserve_development"] is not None]
    if dev:
        S["reserve_dev_adverse_years"] = sum(1 for d in dev if d < 0)
        S["reserve_dev_n"] = len(dev)
    return S


def flags(meta, rows, S):
    F = []
    ins = meta.get("sector_type") in ("pc_insurance", "life_insurance")

    def add(level, text):
        F.append((level, text))

    if not ins:
        if S["cum_ocf_ni"] is not None and S["cum_ocf_ni"] < 0.8:
            add("高", f"累计经营现金流/净利润仅 {ratio(S['cum_ocf_ni'])}，利润跑在现金前面")
        if S["accrual_avg"] is not None and S["accrual_avg"] > 0.07:
            add("中", f"平均应计比率 {pct(S['accrual_avg'])}，偏高")
        if S["cum_oe_ni"] is not None and S["cum_oe_ni"] < 0.6:
            add("中", f"累计所有者收益/净利润 {ratio(S['cum_oe_ni'])}，会计利润明显高估股东可得")
        if S["sbc_ocf_avg"] is not None and S["sbc_ocf_avg"] > 0.15:
            add("中", f"股权激励平均占经营现金流 {pct(S['sbc_ocf_avg'])}")
        if S["gm_stdev"] is not None and S["gm_stdev"] > 0.05:
            add("低", f"毛利率波动大（标准差 {pct(S['gm_stdev'])}），定价权存疑或为周期性")
        if S["rev_cagr"] is not None and S["ar_cagr"] is not None and S["ar_cagr"] - S["rev_cagr"] > 0.05:
            add("高", f"应收账款CAGR {pct(S['ar_cagr'])} 显著高于收入CAGR {pct(S['rev_cagr'])}")
        if S["rev_cagr"] is not None and S["inv_cagr"] is not None and S["inv_cagr"] - S["rev_cagr"] > 0.05:
            add("中", f"存货CAGR {pct(S['inv_cagr'])} 显著高于收入CAGR {pct(S['rev_cagr'])}")
        if S["capex_da_avg"] is not None and S["capex_da_avg"] > 1.5 and (S["rev_cagr"] or 0) < 0.05:
            add("中", f"资本开支/折旧平均 {ratio(S['capex_da_avg'])} 而收入增长缓慢——跑步机迹象或折旧计提不足")
        if S["incr_return_nopat"] is not None and S["incr_return_nopat"] < 0.08:
            add("高", f"增量资本回报（NOPAT口径）仅 {pct(S['incr_return_nopat'])}，留存在毁灭价值")
        if S["net_debt_to_oe_last"] is not None and S["net_debt_to_oe_last"] > 4:
            add("中", f"净有息负债约为所有者收益的 {ratio(S['net_debt_to_oe_last'],1)} 倍")
    if S["gw_equity_last"] is not None and S["gw_equity_last"] > 0.5:
        add("中", f"商誉+无形资产占股东权益 {pct(S['gw_equity_last'])}")
    if S["shares_cagr"] is not None and S["shares_cagr"] > 0.02:
        add("中", f"稀释后股本年均增长 {pct(S['shares_cagr'])}，股东被持续稀释")
    if S["one_dollar"] is not None and S["one_dollar"] < 1:
        add("低", f"一美元测试 {ratio(S['one_dollar'])} <1（受起止估值影响，需结合增量回报看）")
    last = rows[-1]
    if last.get("ni_reported") and last["net_income"] and abs(last["ni_reported"] - last["net_income"]) / abs(last["ni_reported"]) > 0.2:
        add("中", "最新年度报告净利润与扣非/经常性净利润差距超过20%")
    if ins:
        if S.get("cr_years_over_100") and S["cr_years_over_100"] > S["n_years"] / 2:
            add("高", f"{S['cr_years_over_100']}/{S['n_years']} 年综合成本率超过100%，利润依赖投资收益")
        if S.get("reserve_dev_adverse_years") and S["reserve_dev_adverse_years"] >= 2:
            add("高", f"{S['reserve_dev_adverse_years']}/{S['reserve_dev_n']} 年出现不利准备金进展")
    return F


def general_tables(rows):
    out = ["## 逐年：盈利质量",
           "| 年 | 收入 | 净利润 | 毛利率 | 调整后OCF | OCF/NI | FCF | FCF−SBC | 所有者收益区间 | OE/NI | 应计比率 |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        rng = "—" if r["oe_low"] is None else f"{num(r['oe_low'])} ~ {num(r['oe_high'])}"
        out.append(f"| {r['year']} | {num(r['revenue'])} | {num(r['net_income'])} | {pct(r['gross_margin'])} | {num(r['adj_ocf'])} | {ratio(r['ocf_to_ni'])} | {num(r['fcf'])} | {num(r['fcf_after_sbc'])} | {rng} | {ratio(r['oe_to_ni'])} | {pct(r['accrual_ratio'])} |")
    out += ["\n## 逐年：资产质量",
            "| 年 | ROTCE | ROE | NWC/收入 | Capex/折旧 | Capex/收入 | 再投资 | 净负债/OE | 商誉无形/权益 | 稀释股本 | 每股OE |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['year']} | {pct(r['rotce'])} | {pct(r['roe'])} | {pct(r['nwc_to_rev'])} | {ratio(r['capex_to_da'])} | {pct(r['capex_to_rev'])} | {num(r['reinvestment'])} | {ratio(r['net_debt_to_oe'],1)} | {pct(r['gw_to_equity'])} | {num(r['shares'],1)} | {ratio(r['oe_per_share'])} |")
    return out


def render(meta, rows, S, F):
    out = []
    unit = f"{meta.get('currency','')} {meta.get('unit','')}".strip()
    out.append(f"# 指标底稿：{meta.get('company','')} ({meta.get('ticker','')}) | {meta.get('standard','')} | 单位 {unit}")
    out.append(f"区间 {rows[0]['year']}–{rows[-1]['year']}，共 {S['n_years']} 年\n")

    ins = meta.get("sector_type") in ("pc_insurance", "life_insurance")
    if not ins:
        out.extend(general_tables(rows))
    else:
        out.append("## 逐年：通用")
        out.append("| 年 | 收入 | 净利润 | ROE | 稀释股本 |")
        out.append("|---|---|---|---|---|")
        for r in rows:
            out.append(f"| {r['year']} | {num(r['revenue'])} | {num(r['net_income'])} | {pct(r['roe'])} | {num(r['shares'],1)} |")
    if ins:
        out.append("\n## 逐年：保险")
        out.append("| 年 | 综合成本率 | 承保利润 | 浮存金 | 浮存金成本 | 往年准备金进展(+有利) | 每股账面 | NBV | EV | CSM |")
        out.append("|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            cr = r["combined_ratio"]
            crs = "—" if cr is None else (pct(cr) if cr < 5 else f"{cr:.1f}%")
            out.append(f"| {r['year']} | {crs} | {num(r['underwriting_profit'])} | {num(r['float'])} | {pct(r['float_cost'],2)} | {num(r['prior_year_reserve_development'])} | {ratio(r['book_value_per_share'])} | {num(r['nbv'])} | {num(r['embedded_value'])} | {num(r['csm'])} |")

    out.append("\n## 跨期汇总")
    lines = [] if ins else [
        ("累计 OCF / 净利润", ratio(S["cum_ocf_ni"])),
        ("累计 FCF / 净利润", ratio(S["cum_fcf_ni"])),
        ("累计 (FCF−SBC) / 净利润", ratio(S["cum_fcf_sbc_ni"])),
        ("累计 所有者收益 / 净利润", ratio(S["cum_oe_ni"])),
        ("毛利率 均值 / 标准差 / 最低", f"{pct(S['gm_mean'])} / {pct(S['gm_stdev'])} / {pct(S['gm_min'])}"),
        ("平均 ROTCE / 平均 ROE", f"{pct(S['rotce_avg'])} / {pct(S['roe_avg'])}"),
        ("累计再投资", num(S["cum_reinvestment"])),
        ("增量回报（所有者收益口径）", pct(S["incr_return_oe"])),
        ("增量回报（NOPAT口径，更稳定）", pct(S["incr_return_nopat"])),
        ("一美元测试（市值增量/累计留存）", ratio(S["one_dollar"])),
        ("收入 / 所有者收益 / 每股OE CAGR", f"{pct(S['rev_cagr'])} / {pct(S['oe_cagr'])} / {pct(S['oeps_cagr'])}"),
        ("应收 / 存货 CAGR", f"{pct(S['ar_cagr'])} / {pct(S['inv_cagr'])}"),
        ("稀释股本 CAGR", pct(S["shares_cagr"])),
        ("NWC/收入：期初 → 期末", f"{pct(S['nwc_rev_first'])} → {pct(S['nwc_rev_last'])}"),
    ]
    if ins:
        lines = [("平均 ROE", pct(S["roe_avg"])), ("稀释股本 CAGR", pct(S["shares_cagr"]))]
    for k, v in lines:
        out.append(f"- {k}：{v}")
    if S.get("cum_ocf") and not ins:
        a = S["alloc"]
        parts = [f"{lab} {pct(div(a[k], S['cum_ocf']),0)}" for k, lab in
                 (("capex", "资本开支"), ("acq", "收购"), ("dividends", "分红"), ("buybacks", "回购")) if a[k]]
        out.append(f"- 累计经营现金流去向：{'，'.join(parts) if parts else '—'}")
    if meta.get("sector_type") in ("pc_insurance", "life_insurance"):
        out.append(f"- 平均浮存金成本：{pct(S['float_cost_avg'],2)}；浮存金 CAGR：{pct(S['float_cagr'])}；每股账面 CAGR：{pct(S['bvps_cagr'])}")

    out.append("\n## 启发式红旗（提示，非结论）")
    if F:
        for lvl, t in sorted(F, key=lambda x: {"高": 0, "中": 1, "低": 2}[x[0]]):
            out.append(f"- [{lvl}] {t}")
    else:
        out.append("- 未触发阈值")

    missing = [] if ins else sorted({k for i, r in enumerate(rows) for k, v in r.items() if v is None and (i > 0 or k != "maint_capex_gw") and k in
                      ("adj_ocf", "maint_capex_gw", "tangible_cap", "nwc", "shares", "mcap")})
    if missing:
        out.append(f"\n> 数据缺口影响的指标：{', '.join(missing)}")
    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    if not data.get("years"):
        sys.exit("years 为空")
    meta, rows = compute(data)
    S = summarize(meta, rows)
    F = flags(meta, rows, S)
    print(render(meta, rows, S, F))


if __name__ == "__main__":
    main()
