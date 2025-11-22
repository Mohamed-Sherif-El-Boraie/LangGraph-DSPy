D:\Sherif\Projects\AI DSPy\dspy_langgraph>.venv\Scripts\activate

(.venv) D:\Sherif\Projects\AI DSPy\dspy_langgraph>python agent\optimized_train_router.py
12 9
───────────────────────────────────────────────────────── --- Evaluating Base Router (Before) --- ──────────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━┓
┃ Question                                 ┃ Prediction ┃ True Label ┃ Result  ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━┩
│ Top 3 products by inventory count.       │    sql     │    sql     │ ✅ PASS │
│ Total quantity of tofu sold.             │    sql     │    sql     │ ✅ PASS │
│ List all employees in the USA.           │    rag     │    sql     │ ❌ FAIL │
│ Sales of Beverages during Summer 1997?   │   hybrid   │   hybrid   │ ✅ PASS │
│ Who had the highest margin in Winter     │   hybrid   │   hybrid   │ ✅ PASS │
│ 1997?                                    │            │            │         │
│ What is the AOV for orders in 1996?      │    sql     │   hybrid   │ ❌ FAIL │
│ Which category sold best during the      │   hybrid   │   hybrid   │ ✅ PASS │
│ Summer Beverages event?                  │            │            │         │
│ Top customer by Gross Margin (using      │   hybrid   │   hybrid   │ ✅ PASS │
│ approx cost) in 1997.                    │            │            │         │
│ Revenue for Condiments during the Winter │    sql     │   hybrid   │ ❌ FAIL │
│ Classics promo.                          │            │            │         │
└──────────────────────────────────────────┴────────────┴────────────┴─────────┘

Accuracy: 66.67%

Saved base router to data\results\randomsearch_router\before_optimized.json
--- Optimizing Router (Random Search) ---
Going to sample between 1 and 6 traces per predictor.
Will attempt to bootstrap 5 candidate sets.
Average Metric: 6.00 / 9 (66.7%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [00:00<00:00, 78.23it/s]
2025/11/20 22:35:35 INFO dspy.evaluate.evaluate: Average Metric: 6 / 9 (66.7%)
New best score: 66.67 for seed -3
Scores so far: [66.67]
Best score so far: 66.67
Average Metric: 8.00 / 9 (88.9%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [04:09<00:00, 27.77s/it]
2025/11/20 22:39:45 INFO dspy.evaluate.evaluate: Average Metric: 8 / 9 (88.9%)
New best score: 88.89 for seed -2
Scores so far: [66.67, 88.89]
Best score so far: 88.89
 58%|█████████████████████████████████████████████████████████████████████▍                                                 | 7/12 [03:13<02:18, 27.68s/it]
Bootstrapped 6 full traces after 7 examples for up to 1 rounds, amounting to 7 attempts.
Average Metric: 5.00 / 9 (55.6%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [02:15<00:00, 15.08s/it]
2025/11/20 22:45:14 INFO dspy.evaluate.evaluate: Average Metric: 5 / 9 (55.6%)
Scores so far: [66.67, 88.89, 55.56]
Best score so far: 88.89
 58%|█████████████████████████████████████████████████████████████████████▍                                                 | 7/12 [03:07<02:14, 26.84s/it]
Bootstrapped 4 full traces after 7 examples for up to 1 rounds, amounting to 7 attempts.
Average Metric: 7.00 / 9 (77.8%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [02:57<00:00, 19.75s/it]
2025/11/20 22:51:20 INFO dspy.evaluate.evaluate: Average Metric: 7 / 9 (77.8%)
Scores so far: [66.67, 88.89, 55.56, 77.78]
Best score so far: 88.89
 17%|███████████████████▊                                                                                                   | 2/12 [00:42<03:31, 21.17s/it]
Bootstrapped 2 full traces after 2 examples for up to 1 rounds, amounting to 2 attempts.
Average Metric: 7.00 / 9 (77.8%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [03:07<00:00, 20.81s/it]
2025/11/20 22:55:09 INFO dspy.evaluate.evaluate: Average Metric: 7 / 9 (77.8%)
Scores so far: [66.67, 88.89, 55.56, 77.78, 77.78]
Best score so far: 88.89
  8%|█████████▉                                                                                                             | 1/12 [00:27<04:58, 27.15s/it]
Bootstrapped 1 full traces after 1 examples for up to 1 rounds, amounting to 1 attempts.
Average Metric: 6.00 / 9 (66.7%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [02:42<00:00, 18.04s/it]
2025/11/20 22:58:19 INFO dspy.evaluate.evaluate: Average Metric: 6 / 9 (66.7%)
Scores so far: [66.67, 88.89, 55.56, 77.78, 77.78, 66.67]
Best score so far: 88.89
 17%|███████████████████▊                                                                                                   | 2/12 [00:57<04:48, 28.90s/it]
Bootstrapped 2 full traces after 2 examples for up to 1 rounds, amounting to 2 attempts.
Average Metric: 7.00 / 9 (77.8%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [02:27<00:00, 16.34s/it]
2025/11/20 23:01:44 INFO dspy.evaluate.evaluate: Average Metric: 7 / 9 (77.8%)
Scores so far: [66.67, 88.89, 55.56, 77.78, 77.78, 66.67, 77.78]
Best score so far: 88.89
 25%|█████████████████████████████▊                                                                                         | 3/12 [01:37<04:52, 32.55s/it]
Bootstrapped 2 full traces after 3 examples for up to 1 rounds, amounting to 3 attempts.
Average Metric: 8.00 / 9 (88.9%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 9/9 [03:33<00:00, 23.75s/it]
2025/11/20 23:06:55 INFO dspy.evaluate.evaluate: Average Metric: 8 / 9 (88.9%)
Scores so far: [66.67, 88.89, 55.56, 77.78, 77.78, 66.67, 77.78, 88.89]
Best score so far: 88.89
8 candidate programs found.
─────────────────────────────────────────────────────── --- Evaluating Optimized Router (After) --- ────────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━┓
┃ Question                                 ┃                                       Prediction                                       ┃ True Label ┃ Result  ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━┩
│ Top 3 products by inventory count.       │                                          sql                                           │    sql     │ ✅ PASS │
│ Total quantity of tofu sold.             │                                          sql                                           │    sql     │ ✅ PASS │
│ List all employees in the USA.           │                                          sql                                           │    sql     │ ✅ PASS │
│ Sales of Beverages during Summer 1997?   │                                         hybrid                                         │   hybrid   │ ✅ PASS │
│ Who had the highest margin in Winter     │                                         hybrid                                         │   hybrid   │ ✅ PASS │
│ 1997?                                    │                                                                                        │            │         │
│ What is the AOV for orders in 1996?      │   hybrid (Assuming this question involves a named event '1996' and requires specific   │   hybrid   │ ❌ FAIL │
│                                          │     context from documents or data regarding AOV, which may include complex KPIs)      │            │         │
│ Which category sold best during the      │                                         hybrid                                         │   hybrid   │ ✅ PASS │
│ Summer Beverages event?                  │                                                                                        │            │         │
│ Top customer by Gross Margin (using      │                                         hybrid                                         │   hybrid   │ ✅ PASS │
│ approx cost) in 1997.                    │                                                                                        │            │         │
│ Revenue for Condiments during the Winter │                                         hybrid                                         │   hybrid   │ ✅ PASS │
│ Classics promo.                          │                                                                                        │            │         │
└──────────────────────────────────────────┴────────────────────────────────────────────────────────────────────────────────────────┴────────────┴─────────┘

Accuracy: 88.89%

Saved optimized router to data\results\randomsearch_router\optimized.json