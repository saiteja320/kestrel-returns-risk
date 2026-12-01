# Kestrel returns risk

Scores an order for return risk before dispatch. Runs locally, no API key, no paid calls.

## Run (clean machine)
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --port 8000
```
Open http://localhost:8000 and press "Fill example", then "Score".

`model.joblib` must sit next to `app.py`. Use the same scikit-learn version as the notebook (`pip install scikit-learn==<version printed in Colab>` if loading fails).

## Endpoint
`POST /predict` with a JSON order, for example:
```
curl -X POST localhost:8000/predict -H "Content-Type: application/json" \
 -d '{"sku":"KH-AF-01","sales_channel":"app","payment_mode":"cod","discount_pct":25,"qty":1,"order_value_inr":3900,"promised_delivery_days":7,"is_gift":"N","customer_prior_orders":3,"customer_prior_returns":2,"shield_member":"Y","family":"Air Fryer","list_price_inr":5199,"warranty_months":12}'
```
Returns `score`, `risk_band`, `action`, `reasons` (plain language), `threshold`. Bad input returns HTTP 400 with an error message.

## Decisions
- Action at score >= 0.15 is a confirmation call (Rs 45), not a hold.
- Dropped as leaks: `last_service_event_type`, `pickup_scheduled_at` (written after a return; absent in test).
- October 2025 order values were stored in paise (x100); fixed in training.
- Reasons come from "what if this fact were typical" checks. They explain the score, not the cause of a return.
- Customer data is not in this repo (Kestrel policy section 10).
