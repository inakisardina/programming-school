"""Generates the deliberately messy online-store data used in Job-Ready 04 and the capstones.

Spoiler warning: this file lists every problem planted in the data. Clean the data first, then read this file to see
what you missed.

make_store(seed) returns a dict of DataFrames that look like a real export:
    "orders", "customers", "targets"
With with_truth=True it also returns "truth_orders" and "truth_customers": the clean versions, used by check cells.
"""
import io

import numpy as np
import pandas as pd

DATA_DICTIONARY = """
orders.csv (one row per order, exported from the store's order system)
  order_id     text, like O00042. Unique per order.
  customer_id  the customer who placed it. Should match customers.customer_id.
  order_date   date of the order. The European office's system writes dates as day/month/year.
  region       North, South, East or West
  channel      web, app or phone
  quantity     items in the order. The warehouse system uses -1 for "unknown".
  amount       order total in US dollars. Refunds are shown in parentheses, accounting style: (25.00)
  updated_at   when the row was last changed. If an order was corrected, the latest row is the right one.

customers.csv (one row per customer)
  customer_id   whole number
  email         the customer's email address
  signup_date   date they created an account (YYYY-MM-DD)
  age           age in years, typed in by the customer
  tier          loyalty tier: gold, silver or bronze
  email_variant which version of the January welcome-back email they were randomly sent: A (old) or B (new)

targets.csv (monthly revenue targets set by finance, one row per region, one column per month)
"""

REGIONS = {
    "North": ["North", "north", "NORTH", "North ", "N", "Nrth"],
    "South": ["South", "south", "SOUTH", " South", "S", "Sth"],
    "East": ["East", "east", "EAST", "East ", "E"],
    "West": ["West", "west", "WEST", " West", "W", "Wst"],
}
CHANNELS = {
    "web": ["web", "Web", "WEB", "website", "web "],
    "app": ["app", "App", "mobile app", "Mobile App"],
    "phone": ["phone", "Phone", "PHONE", "phone order"],
}
TIERS = {
    "gold": ["gold", "Gold", "GOLD", "gold "],
    "silver": ["silver", "Silver", "SILVER", " silver"],
    "bronze": ["bronze", "Bronze", "BRONZE"],
}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MISSING_TOKENS = ["", "N/A", "n/a", "-"]


def _messy(rng, values, variants, clean_share=0.7):
    return [variants[v][0] if rng.random() < clean_share else rng.choice(variants[v][1:]) for v in values]


def _fmt_date(rng, d):
    r = rng.random()
    if r < 0.70:
        return d.strftime("%Y-%m-%d")
    if r < 0.90:
        return d.strftime("%d/%m/%Y")
    return f"{MONTHS[d.month - 1]} {d.day:02d}, {d.year}"


def _fmt_money(rng, x):
    if x < 0:
        return f"({abs(x):.2f})"
    r = rng.random()
    if r < 0.45:
        return f"${x:,.2f}"
    if r < 0.85:
        return f"{x:.2f}"
    return f"USD {x:.2f}"


def _fmt_customer_id(rng, cid):
    r = rng.random()
    if r < 0.50:
        return f"C{cid:04d}"
    if r < 0.65:
        return f"c{cid}"
    if r < 0.75:
        return f" C{cid:04d} "
    return str(cid)


def _roundtrip(df):
    """Write to CSV text and read it back, so the types come out the way a real export would."""
    return pd.read_csv(io.StringIO(df.to_csv(index=False)), keep_default_na=False, na_values=[""])


def make_store(seed=0, n_customers=400, n_orders=3000, lift=0.15, with_truth=False):
    rng = np.random.default_rng(seed)

    # ---- customers -------------------------------------------------------
    ids = np.arange(1, n_customers + 1)
    region = rng.choice(list(REGIONS), size=n_customers, p=[0.3, 0.25, 0.25, 0.2])
    variant = rng.choice(["A", "B"], size=n_customers)
    tier = rng.choice(list(TIERS), size=n_customers, p=[0.15, 0.35, 0.5])
    age = np.clip(rng.normal(38, 12, n_customers).round(), 18, 85)
    signup = pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 730, n_customers), unit="D")
    truth_customers = pd.DataFrame({
        "customer_id": ids, "email": [f"user{i}@example.com" for i in ids], "signup_date": signup,
        "age": age, "tier": tier, "email_variant": variant, "region": region,
    })
    truth_customers["tier"] = truth_customers["tier"].astype(object)
    truth_customers.loc[rng.random(n_customers) < 0.05, "tier"] = np.nan
    truth_customers.loc[rng.random(n_customers) < 0.03, "age"] = np.nan

    raw_c = truth_customers.drop(columns="region").copy()
    raw_c["email"] = [(" " if rng.random() < 0.1 else "") + (e.upper() if rng.random() < 0.2 else e) for e in raw_c["email"]]
    raw_c["signup_date"] = raw_c["signup_date"].dt.strftime("%Y-%m-%d")
    raw_c["tier"] = [np.nan if pd.isna(t) else _messy(rng, [t], TIERS)[0] for t in raw_c["tier"]]
    bad_age = rng.random(n_customers) < 0.015
    raw_c["age"] = raw_c["age"].astype(object)
    raw_c.loc[bad_age, "age"] = rng.choice([-1, 0, 230, 999], size=bad_age.sum())
    truth_customers.loc[bad_age, "age"] = np.nan

    # ---- orders ----------------------------------------------------------
    weight = rng.gamma(2.0, 1.0, n_customers) * np.where(variant == "B", 1 + lift, 1.0)
    cust = rng.choice(ids, size=n_orders, p=weight / weight.sum())
    orphan = rng.random(n_orders) < 0.02
    cust = np.where(orphan, rng.integers(n_customers + 1, n_customers + 31, n_orders), cust)
    cust_region = dict(zip(ids, region))
    order_region = [cust_region.get(c, rng.choice(list(REGIONS))) for c in cust]
    channel = rng.choice(list(CHANNELS), size=n_orders, p=[0.55, 0.35, 0.10])
    dates = pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 181, n_orders), unit="D")
    qty = rng.integers(1, 6, n_orders).astype(float)
    price = np.round(rng.lognormal(3.2, 0.5, n_orders), 2)
    amount = np.round(qty * price, 2)
    refund = rng.random(n_orders) < 0.02
    amount = np.where(refund, -np.round(price, 2), amount)
    miss_p = np.where(channel == "phone", 0.15, 0.02)            # phone orders are typed by hand
    amount_missing = rng.random(n_orders) < miss_p
    updated = dates + pd.to_timedelta(rng.integers(1, 48, n_orders), unit="h")

    truth = pd.DataFrame({
        "order_id": [f"O{i:05d}" for i in range(1, n_orders + 1)], "customer_id": cust, "order_date": dates,
        "region": order_region, "channel": channel, "quantity": qty, "amount": np.where(amount_missing, np.nan, amount),
        "updated_at": updated,
    })

    raw = truth.copy()
    raw["customer_id"] = [_fmt_customer_id(rng, c) for c in cust]
    raw["order_date"] = [_fmt_date(rng, d) for d in dates]
    raw["region"] = _messy(rng, order_region, REGIONS)
    raw["channel"] = _messy(rng, channel, CHANNELS)
    unknown_qty = rng.random(n_orders) < 0.02
    typo_qty = rng.random(n_orders) < 0.005
    raw["quantity"] = np.where(unknown_qty, -1, np.where(typo_qty, 999, qty)).astype(int)
    truth.loc[unknown_qty | typo_qty, "quantity"] = np.nan
    raw["amount"] = [rng.choice(MISSING_TOKENS) if m else _fmt_money(rng, a) for a, m in zip(amount, amount_missing)]
    raw["updated_at"] = raw["updated_at"].dt.strftime("%Y-%m-%d %H:%M:%S")

    # corrections: a later row with a different amount replaces the original
    fix = rng.choice(np.nonzero(~refund)[0], size=int(n_orders * 0.01), replace=False)
    fixes = raw.iloc[fix].copy()
    new_amounts = np.round(np.abs(amount[fix]) * rng.uniform(0.8, 1.2, len(fix)), 2)
    fixes["amount"] = [f"{a:.2f}" for a in new_amounts]
    fixes["updated_at"] = (updated[fix] + pd.Timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")
    truth.loc[fix, "amount"] = new_amounts
    truth.loc[fix, "updated_at"] = updated[fix] + pd.Timedelta(days=2)

    # exact duplicates from a re-run export
    dups = raw.iloc[rng.choice(n_orders, size=int(n_orders * 0.015), replace=False)]
    raw = pd.concat([raw, fixes, dups], ignore_index=True)
    raw = raw.iloc[rng.permutation(len(raw))].reset_index(drop=True)

    # ---- targets (wide, one column per month) ------------------------------
    monthly = truth.assign(m=truth["order_date"].dt.month).groupby(["region", "m"])["amount"].sum().unstack()
    targets = pd.DataFrame({"region": list(REGIONS)})
    for m in range(1, 7):
        targets[MONTHS[m - 1]] = [int(round(monthly.loc[r, m] * rng.uniform(0.9, 1.15), -2)) for r in REGIONS]

    out = {"orders": _roundtrip(raw), "customers": _roundtrip(raw_c), "targets": _roundtrip(targets)}
    if with_truth:
        out["truth_orders"] = truth.drop(columns="updated_at").sort_values("order_id").reset_index(drop=True)
        out["truth_customers"] = truth_customers.drop(columns="region").reset_index(drop=True)
    return out
