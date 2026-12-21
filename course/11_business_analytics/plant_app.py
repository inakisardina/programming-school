"""The made-up company behind Track 11: a plant-care app with a paid plan and a small web shop.

Spoiler warning: this file contains every effect planted in the data. Do the analysis first, then read this file to see
what you found and what you missed.

    make_app()      users, activity, subscriptions, payments and marketing spend
    make_visits()   visits to the web shop, step by step
    make_orders()   three years of web shop orders
    make_daily()    daily totals of the business, for forecasting and alerts

Everything is simulated, and the same seed always gives the same data.
"""
import numpy as np
import pandas as pd

START = pd.Timestamp("2024-07-01")
END = pd.Timestamp("2025-12-31")
NEW_ONBOARDING = pd.Timestamp("2025-06-01")
MONTHLY_PRICE = 5.99
ANNUAL_PRICE = 47.88

CHANNELS = ["organic", "search ads", "social ads", "referral"]
#                 share of signups, chance to stick, monthly renewal, cost per signup
CHANNEL_FACTS = {
    "organic":    (0.40, 0.40, 0.93, 0.00),
    "search ads": (0.27, 0.37, 0.92, 2.60),
    "social ads": (0.22, 0.17, 0.84, 1.50),
    "referral":   (0.11, 0.50, 0.95, 1.80),
}


def make_app(seed=1, n_users=12_000, campaign_month="2025-10", campaign_size=1.2):
    """Return a dict of DataFrames: users, activity, subscriptions, payments, spend."""
    rng = np.random.default_rng(seed)
    n_days = (END - START).days + 1
    days = pd.date_range(START, END)

    # --- users: growing signups, plus a big social campaign in one month
    weight = np.exp(0.0016 * np.arange(n_days)) * np.where(days.dayofweek >= 5, 1.2, 1.0) * np.where(days.month.isin([3, 4, 5]), 1.25, 1.0)
    signup = rng.choice(n_days, n_users, p=weight / weight.sum())
    channel = rng.choice(CHANNELS, n_users, p=[CHANNEL_FACTS[c][0] for c in CHANNELS])
    campaign_days = np.flatnonzero(days.strftime("%Y-%m") == campaign_month)
    if len(campaign_days):
        extra = int(campaign_size * np.isin(signup, campaign_days).sum())
        signup = np.concatenate([signup, rng.choice(campaign_days, extra)])
        channel = np.concatenate([channel, np.repeat("social ads", extra)])
    order = np.argsort(signup, kind="stable")
    signup, channel = signup[order], channel[order]
    n = len(signup)
    device = rng.choice(["android", "ios", "web"], n, p=[0.48, 0.37, 0.15])
    country = rng.choice(["DE", "ES", "FR", "UK"], n, p=[0.35, 0.25, 0.22, 0.18])
    users = pd.DataFrame({"user_id": np.arange(1, n + 1), "signup_date": START + pd.to_timedelta(signup, unit="D"),
                          "channel": channel, "country": country, "device": device})

    # --- does the app become a habit?
    p_stick = np.array([CHANNEL_FACTS[c][1] for c in channel]) + 0.09 * (users.signup_date >= NEW_ONBOARDING).to_numpy()
    sticks = rng.random(n) < p_stick
    lifetime = np.where(sticks, 60 + rng.exponential(420, n), rng.exponential(5, n)).astype(int)
    rate = np.where(sticks, rng.beta(2.2, 4, n), 0.35)

    # --- subscriptions
    subscribes = rng.random(n) < np.where(sticks, 0.24, 0.015)
    wait = np.minimum(rng.exponential(12, n).astype(int), lifetime)
    begin = signup + wait
    annual = rng.random(n) < 0.25
    renewal = np.array([CHANNEL_FACTS[c][2] for c in channel])
    subs, payments = [], []
    for i in np.flatnonzero(subscribes & (begin < n_days)):
        started = START + pd.Timedelta(days=int(begin[i]))
        k, ended = 0, pd.NaT
        while True:
            paid_on = started + pd.DateOffset(months=k * (12 if annual[i] else 1))
            if paid_on > END:
                break
            if k:
                keep = 0.62 if annual[i] else min(renewal[i] - (0.10 if k == 1 else 0) + min(0.004 * k, 0.03), 0.985)
                if rng.random() > keep:
                    ended = paid_on
                    break
            payments.append((i + 1, paid_on, ANNUAL_PRICE if annual[i] else MONTHLY_PRICE))
            k += 1
        subs.append((len(subs) + 1, i + 1, "annual" if annual[i] else "monthly", started, ended))
        last = (ended if ended is not pd.NaT else END) - START
        lifetime[i] = max(lifetime[i], last.days - signup[i])         # people who pay keep using the app
        rate[i] = max(rate[i], 0.3)
    subscriptions = pd.DataFrame(subs, columns=["subscription_id", "user_id", "plan", "started", "ended"])
    payments = pd.DataFrame(payments, columns=["user_id", "paid_on", "amount"]).sort_values(["paid_on", "user_id"], ignore_index=True)

    # --- activity: one row per user and active day
    grid = np.arange(n_days)
    weekend = np.where(days.dayofweek >= 5, 1.3, 0.9)
    pieces = []
    for lo in range(0, n, 2000):
        s, l, r = (a[lo:lo + 2000, None] for a in (signup, lifetime, rate))
        active = (grid >= s) & (grid <= s + l) & (rng.random((len(s), n_days)) < r * weekend)
        active[np.arange(len(s)), s[:, 0]] = True                      # everybody is active on the signup day
        u, d = np.nonzero(active)
        pieces.append((u + lo + 1, d))
    who, when = (np.concatenate(p) for p in zip(*pieces))
    activity = pd.DataFrame({"user_id": who, "day": START + pd.to_timedelta(when, unit="D"), "actions": 1 + rng.poisson(2.5, len(who))})

    # --- marketing spend per month and channel
    signups = users.groupby([users.signup_date.dt.strftime("%Y-%m").rename("month"), "channel"]).size().rename("signups").reset_index()
    cost = signups.channel.map({c: f[3] for c, f in CHANNEL_FACTS.items()})
    crowded = np.where((signups.month == campaign_month) & (signups.channel == "social ads"), 2.2, 1.0)
    signups["spend"] = (signups.signups * cost * crowded * rng.normal(1, 0.04, len(signups))).round(2)
    spend = signups.loc[signups.spend > 0, ["month", "channel", "spend"]].reset_index(drop=True)
    return {"users": users, "activity": activity, "subscriptions": subscriptions, "payments": payments, "spend": spend}


STEPS = ["visit", "product", "cart", "checkout", "purchase"]


def make_visits(seed=2, n=20_000, start="2025-09-01", days=56):
    """Events of the web shop: one row per visitor and step, with the time it happened."""
    rng = np.random.default_rng(seed)
    device = rng.choice(["desktop", "phone"], n, p=[0.42, 0.58])
    source = rng.choice(["direct", "ads", "newsletter"], n, p=[0.45, 0.40, 0.15])
    begin = pd.Timestamp(start) + pd.to_timedelta(np.sort(rng.random(n)) * days * 86400, unit="s")
    phone, ads, news = device == "phone", source == "ads", source == "newsletter"
    chance = {
        "product": 0.62 - 0.10 * ads + 0.12 * news,
        "cart": 0.30 - 0.02 * phone + 0.04 * news,
        "checkout": np.full(n, 0.68),
        "purchase": np.where(phone, 0.47, 0.76),                       # the payment form is painful on a phone
    }
    typical_minutes = {"product": 2, "cart": 6, "checkout": 9, "purchase": 5}
    alive, elapsed, rows = np.ones(n, bool), np.zeros(n), [(np.arange(n), "visit", np.zeros(n))]
    for step, p in chance.items():
        alive = alive & (rng.random(n) < p)
        elapsed = elapsed + rng.exponential(typical_minutes[step], n)
        if step == "purchase":                                         # some people think about it for days
            elapsed = elapsed + np.where(rng.random(n) < 0.30, rng.exponential(3.5 * 1440, n), 0)
        rows.append((np.flatnonzero(alive), step, elapsed[alive]))
    events = pd.concat([pd.DataFrame({"visitor_id": who + 1, "step": step, "moment": begin[who] + pd.to_timedelta(minutes, unit="min")})
                        for who, step, minutes in rows])
    # some people open the checkout from a saved link, without passing the cart
    saved = rng.choice(n, 260, replace=False)
    events = pd.concat([events, pd.DataFrame({"visitor_id": saved + 1, "step": "checkout", "moment": begin[saved] + pd.Timedelta(seconds=20)})])
    end = pd.Timestamp(start) + pd.Timedelta(days=days)
    events = events[events.moment < end]
    events = events.assign(moment=events.moment.dt.floor("s")).sort_values(["moment", "visitor_id"], ignore_index=True)
    visitors = pd.DataFrame({"visitor_id": np.arange(1, n + 1), "device": device, "source": source})
    return visitors, events


def make_orders(seed=3, n_customers=3_000):
    """Web shop orders from 2023 to 2025: order_id, customer_id, order_date, amount."""
    rng = np.random.default_rng(seed)
    start, n_days = pd.Timestamp("2023-01-01"), 1096
    rate = rng.gamma(0.75, 1 / 110, n_customers)                       # orders per day while the customer is alive
    basket = rng.lognormal(3.3, 0.45, n_customers)
    first = rng.integers(0, n_days, n_customers)
    life = rng.exponential(500, n_customers)
    rows = []
    for i in range(n_customers):
        t = float(first[i])
        while t < min(n_days, first[i] + life[i] + 1):
            rows.append((i + 1, int(t), basket[i] * rng.lognormal(0, 0.35)))
            t += rng.exponential(1 / rate[i]) if rate[i] > 1e-5 else 1e9
    orders = pd.DataFrame(rows, columns=["customer_id", "day", "amount"]).sort_values(["day", "customer_id"], ignore_index=True)
    orders["order_date"] = start + pd.to_timedelta(orders.day, unit="D")
    orders["order_id"] = np.arange(1, len(orders) + 1)
    orders["amount"] = orders.amount.round(2)
    return orders[["order_id", "customer_id", "order_date", "amount"]]


INCIDENTS = {
    "2025-02-11": "the payment provider was down for half the day",
    "2025-04-23": "a tracking bug counted every visit twice",
    "2025-06-07": "a famous gardener recommended the app",
    "2025-08-19": "the nightly export stopped at noon",
    "2025-10-14": "a broken app update",
}


def make_daily(seed=4, incidents=True):
    """Daily visits, orders and revenue of the web shop, 2023 to 2025."""
    rng = np.random.default_rng(seed)
    days = pd.date_range("2023-01-01", "2025-12-31")
    t = np.arange(len(days))
    week = np.array([1.00, 0.96, 0.95, 0.98, 1.02, 1.22, 1.30])[days.dayofweek]
    year = 1 + 0.28 * np.cos(2 * np.pi * (days.dayofyear.to_numpy() - 120) / 365.25)      # plants sell in spring
    level = 900 * (1 + 0.00055 * t)
    promo = (days.month == 11) & (days.day >= 24) & (days.day <= 30)
    closed = (days.month == 12) & np.isin(days.day, [25, 26])
    noise = np.exp(rng.normal(0, 0.045, len(days)))
    visits = level * week * year * noise * np.where(promo, 1.6, 1) * np.where(closed, 0.45, 1)
    rate = 0.061 * np.where(promo, 1.25, 1) * np.ones(len(days))
    names = days.strftime("%Y-%m-%d")
    if incidents:
        rate = np.where(names == "2025-02-11", rate * 0.45, rate)
        visits = np.where(names == "2025-06-07", visits * 1.9, visits)
        rate = np.where(names == "2025-10-14", rate * 0.4, rate)
        rate = np.where((names >= "2025-09-08") & (names <= "2025-10-05"), rate * 0.88, rate)       # a slow leak, not a spike
    visits = rng.poisson(visits)
    orders = rng.binomial(visits, rate)
    if incidents:
        visits = np.where(names == "2025-04-23", visits * 2, visits)
        half = names == "2025-08-19"
        visits, orders = np.where(half, visits * 0.4, visits).astype(int), np.where(half, orders * 0.4, orders).astype(int)
    revenue = np.array([rng.gamma(4 * k, 34 / 4) if k else 0 for k in orders]).round(2)
    return pd.DataFrame({"day": days, "visits": visits, "orders": orders, "revenue": revenue})
