"""Kestrel returns-risk service. One endpoint (POST /predict) and one screen (GET /)."""
import os
import joblib
import numpy as np
import pandas as pd
from fastapi import Body, FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

CALL_THRESHOLD = 0.15  # chosen on Apr-Jun 2026 validation, see memo
HERE = os.path.dirname(os.path.abspath(__file__))
bundle = joblib.load(os.path.join(HERE, "model.joblib"))
model, levels, NUM, CATS = bundle["model"], bundle["levels"], bundle["num"], bundle["cats"]

app = FastAPI(title="Kestrel returns risk")


def feats(df):
    # Must match the Colab training code exactly.
    X = df.reindex(columns=NUM).apply(pd.to_numeric, errors="coerce")
    X["prior_return_rate"] = df.customer_prior_returns / df.customer_prior_orders.replace(0, np.nan)
    X["tenure_days"] = (df.order_placed_at - pd.to_datetime(df.signup_date)).dt.days
    X["product_age_days"] = (df.order_placed_at - pd.to_datetime(df.launch_date)).dt.days
    for c in CATS:
        X[c] = pd.Categorical(df[c], categories=levels[c])
    return X


def to_frame(rec):
    df = pd.DataFrame([rec])
    for c in NUM + CATS + ["signup_date", "launch_date"]:
        if c not in df:
            df[c] = np.nan
    df["order_placed_at"] = pd.to_datetime(rec.get("order_placed_at") or pd.Timestamp.now())
    df["customer_prior_orders"] = pd.to_numeric(df["customer_prior_orders"], errors="coerce")
    df["customer_prior_returns"] = pd.to_numeric(df["customer_prior_returns"], errors="coerce")
    return df


def score(df):
    return float(model.predict_proba(feats(df))[:, 1][0])


# (label, fields set to a typical value, sentence). Reason = how much the score drops if that fact were typical.
CHECKS = [
    ("history", {"customer_prior_returns": 0}, "Customer has earlier returns on record"),
    ("shield", {"shield_member": "N"}, "Kestrel Shield member (this group returns about twice as often)"),
    ("discount", {"discount_pct": 10}, "Discount is higher than usual"),
    ("promise", {"promised_delivery_days": 5}, "Delivery promise is longer than usual"),
    ("channel", {"sales_channel": "app"}, "Sales channel carries more returns"),
    ("payment", {"payment_mode": "prepaid_upi"}, "Payment mode carries more returns"),
    ("gift", {"is_gift": "N"}, "Order is marked as a gift"),
    ("qty", {"qty": 1}, "Multiple units in one order"),
]


def reasons(df, base):
    out = []
    for _, change, text in CHECKS:
        d2 = df.copy()
        for k, v in change.items():
            if df[k].isna().all() or d2[k].iloc[0] == v:
                break
            d2[k] = v
        else:
            drop = base - score(d2)
            if drop >= 0.01:
                out.append((drop, f"{text} (adds about {drop*100:.0f} points of risk)"))
    out.sort(reverse=True)
    return [t for _, t in out[:3]] or ["No single strong risk driver in this order."]


@app.post("/predict")
def predict(record: dict = Body(...)):
    try:
        df = to_frame(record)
        s = score(df)
        call = s >= CALL_THRESHOLD
        return {
            "score": round(s, 4),
            "risk_band": "high" if s >= 0.3 else "medium" if call else "low",
            "action": "Call the customer to confirm before dispatch" if call else "Dispatch normally",
            "reasons": reasons(df, s),
            "note": "Do not hold the order. A confirmation call costs Rs 45; a hold loses about 12% of orders.",
            "threshold": CALL_THRESHOLD,
        }
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": f"Could not score this record: {e}"})


@app.get("/", response_class=HTMLResponse)
def screen():
    return open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
