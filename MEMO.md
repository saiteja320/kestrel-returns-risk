# Memo: Returns risk at Kestrel Home

**To:** Ritu Deshpande, Head of D2C Operations
**Cc:** Farhan Sheikh, Meenal Joshi, Tanmay Kulkarni

## The decision

Do not hold risky orders. Call the customer before dispatch on the riskiest orders, about 1 in 5 (150 a month). Dispatch the rest as normal.

A hold does not stop a return. It only helps when the customer gives up and cancels, which happens about 12% of the time, and it also loses good orders. A confirmation call costs Rs 45 and, in your spring pilot, prevented about 35% of returns. Calling also keeps Shield customers happy, which Meenal asked for.

## The number

The 95% accuracy target cannot be met, and it is the wrong target. Only 11 in 100 orders come back, so a "nobody returns" rule is already 88.6% accurate and catches nothing.

What the model does well is rank orders by risk. We tested it on the three most recent months of past orders, which it had never seen (2,126 orders, 245 returns). The orders it puts in the top 21% contain 53% of all returns. In that group, 29 in 100 orders actually come back, against 11 in 100 overall.

I recommend telling the board: "We will cut return cost by about Rs 10,700 a month, and we will measure it." Do not promise a percentage of accuracy.

## The rupees (about 700 orders a month)

| | Per month |
|---|---|
| Returns today: about 80 returns x Rs 1,150 | about Rs 92,000 |
| Orders called: about 150 x Rs 45 | Rs 6,700 |
| Returns avoided: about 15 x Rs 1,150 (35% of the 43 returns among called orders) | Rs 17,400 |
| **Net saving** | **about Rs 10,700** |

This is about 12% of the return bill, not most of it. The model finds about half of the returns, and a call stops about a third of those.

Why not hold: holding the same 150 orders would lose about 18 orders to cancellation, and save about 5 returns (Rs 6,000). That only breaks even if Kestrel earns under about Rs 470 on a lost good order. Finance should check this number, because I did not have the margin per order.

## What to do next week

1. **Start calls on the top 150 orders a month** (score of 0.15 or more) for two weeks. Keep about one in five of the flagged orders uncalled, chosen at random, so we can measure whether calls really prevent 35% of returns.
2. **Finance (Farhan):** send the margin lost per cancelled order, so the hold-versus-call comparison uses a real number.
3. **Service desk (Meenal):** use the calls on Shield orders too. They return twice as often (18.6% against 9.4%) and are about 22% of orders, so they will make up a large share of the calls.
4. **Data (Tanmay):** the October festive orders were stored 100 times too large (the new gateway used paise). Fix this at source. Also send the service data as it looks at dispatch time, because the current service columns are filled in after the return and cannot be used.
5. **Tell the board** the target is rupees saved, measured after the two-week trial.

## What to keep in mind

- The Rs 10,700 is an estimate from three months of history. It assumes calls work as well as in the spring pilot.
- The model will be wrong often: 7 in 10 orders it flags will not be returned. That is why the action is a cheap call and not a hold.
- It was trained on 15 months of orders and should be retrained every few months.
