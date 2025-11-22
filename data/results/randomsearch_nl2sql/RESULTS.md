python agent\optimized_train_nl2sql.py
Training on 5 examples, Validating on 3 examples.
─────────────────── --- Evaluating Base SQL Gen (Before) --- ───────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┓
┃ Question                       ┃ Generated SQL                    ┃  Status  ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━┩
│ Customer with most orders      │ ```sql                           │ ✅ VALID │
│                                │ SELECT CustomerID,               │          │
│                                │ COUNT(OrderID) AS NumberOfOrders │          │
│                                │ F...                             │          │
│ Average product price          │ ```sql                           │ ❌ ERROR │
│                                │ SELECT AVG(o.UnitPrice) AS       │          │
│                                │ AvgUnitPrice                     │          │
│                                │ FROM orders ...                  │          │
│ Revenue for Alice Mutton       │ ```sql                           │ ❌ ERROR │
│                                │ SELECT SUM(oi.UnitPrice *        │          │
│                                │ oi.Quantity * (1 - COALESCE...   │          │
└────────────────────────────────┴──────────────────────────────────┴──────────┘

Valid SQL Rate: 33.33%

Saved base module to data\results\randomsearch_nl2sql\before_optimized.json
--- Optimizing NL2SQL (Random Search) ---
Going to sample between 1 and 3 traces per predictor.
Will attempt to bootstrap 5 candidate sets.
Average Metric: 1.00 / 3 (33.3%): 100%|█████████| 3/3 [00:00<00:00, 111.96it/s]
2025/11/20 23:45:45 INFO dspy.evaluate.evaluate: Average Metric: 1 / 3 (33.3%)
New best score: 33.33 for seed -3
Scores so far: [33.33]
Best score so far: 33.33
Average Metric: 2.00 / 3 (66.7%): 100%|██████████| 3/3 [00:00<00:00, 15.74it/s]
2025/11/20 23:45:45 INFO dspy.evaluate.evaluate: Average Metric: 2 / 3 (66.7%)
New best score: 66.67 for seed -2
Scores so far: [33.33, 66.67]
Best score so far: 66.67
 80%|███████████████████████████████████▏        | 4/5 [01:56<00:29, 29.16s/it]
Bootstrapped 3 full traces after 4 examples for up to 1 rounds, amounting to 4 attempts.
Average Metric: 3.00 / 3 (100.0%): 100%|████████████████████████████████████████████████████████████████████████████████████| 3/3 [05:10<00:00, 103.63s/it]
2025/11/20 23:52:52 INFO dspy.evaluate.evaluate: Average Metric: 3 / 3 (100.0%)
New best score: 100.0 for seed -1
Scores so far: [33.33, 66.67, 100.0]
Best score so far: 100.0
 40%|████████████████████████████████████████████████                                                                        | 2/5 [03:16<04:55, 98.34s/it]
Bootstrapped 2 full traces after 2 examples for up to 1 rounds, amounting to 2 attempts.
Average Metric: 2.00 / 3 (66.7%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 3/3 [04:41<00:00, 93.73s/it]
2025/11/21 00:00:50 INFO dspy.evaluate.evaluate: Average Metric: 2 / 3 (66.7%)
Scores so far: [33.33, 66.67, 100.0, 66.67]
Best score so far: 100.0
 20%|███████████████████████▊                                                                                               | 1/5 [01:54<07:38, 114.64s/it]
Bootstrapped 1 full traces after 1 examples for up to 1 rounds, amounting to 1 attempts.
Average Metric: 2.00 / 3 (66.7%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 3/3 [04:17<00:00, 85.88s/it]
2025/11/21 00:07:03 INFO dspy.evaluate.evaluate: Average Metric: 2 / 3 (66.7%)
Scores so far: [33.33, 66.67, 100.0, 66.67, 66.67]
Best score so far: 100.0
 20%|███████████████████████▊                                                                                               | 1/5 [01:57<07:50, 117.68s/it]
Bootstrapped 1 full traces after 1 examples for up to 1 rounds, amounting to 1 attempts.
Average Metric: 3.00 / 3 (100.0%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 3/3 [04:34<00:00, 91.67s/it]
2025/11/21 00:13:35 INFO dspy.evaluate.evaluate: Average Metric: 3 / 3 (100.0%)
Scores so far: [33.33, 66.67, 100.0, 66.67, 66.67, 100.0]
Best score so far: 100.0
 20%|███████████████████████▊                                                                                               | 1/5 [01:47<07:10, 107.62s/it]
Bootstrapped 1 full traces after 1 examples for up to 1 rounds, amounting to 1 attempts.
Average Metric: 2.00 / 3 (66.7%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 3/3 [06:13<00:00, 124.59s/it]
2025/11/21 00:21:37 INFO dspy.evaluate.evaluate: Average Metric: 2 / 3 (66.7%)
Scores so far: [33.33, 66.67, 100.0, 66.67, 66.67, 100.0, 66.67]
Best score so far: 100.0
 20%|████████████████████████                                                                                                | 1/5 [01:38<06:35, 98.90s/it]
Bootstrapped 1 full traces after 1 examples for up to 1 rounds, amounting to 1 attempts.
Average Metric: 3.00 / 3 (100.0%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 3/3 [03:57<00:00, 79.01s/it]
2025/11/21 00:27:13 INFO dspy.evaluate.evaluate: Average Metric: 3 / 3 (100.0%)
Scores so far: [33.33, 66.67, 100.0, 66.67, 66.67, 100.0, 66.67, 100.0]
Best score so far: 100.0
8 candidate programs found.
─────────────────────────────────────────────────────── --- Evaluating Optimized SQL Gen (After) --- ───────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┓
┃ Question                       ┃ Generated SQL                                                   ┃  Status  ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━┩
│ Customer with most orders      │ SELECT c.CustomerID, COUNT(DISTINCT o.OrderID) as OrderCount... │ ✅ VALID │
│ Average product price          │ SELECT AVG(UnitPrice) as AverageProductPrice FROM products;     │ ✅ VALID │
│ Revenue for Alice Mutton       │ SELECT SUM(oi.UnitPrice * oi.Quantity * (1 - oi.Discount)) A... │ ✅ VALID │
└────────────────────────────────┴─────────────────────────────────────────────────────────────────┴──────────┘

Valid SQL Rate: 100.00%

✅ Saved optimized SQL module to data\results\randomsearch_nl2sql\optimized.json