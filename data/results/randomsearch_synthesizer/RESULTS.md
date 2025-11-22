Training: 14 , validating: 6
────────────────────────────────────────────────────────────────────── Base (Before) ───────────────────────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┓
┃ Question                                                     ┃ Format               ┃ Pred                 ┃ True Label           ┃ Status ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━┩
│ Customer with highest margin in 1998.                        │ {customer:str,       │ Save-a-lot Markets   │ {"customer":         │   ❌   │
│                                                              │ margin:float}        │                      │ "Save-a-lot          │        │
│                                                              │                      │                      │ Markets", "margin":  │        │
│                                                              │                      │                      │ 5000.0}              │        │
│ Return window for non-perishables?                           │ int                  │ 30                   │ 30                   │   ✅   │
│ Which product has the most stock?                            │ ERROR                │ N/A                  │ CRASH                │        │
│ How many suppliers are there?                                │ int                  │ 29                   │ 29                   │   ✅   │
│ Quantity of Condiments sold during Summer 1997.              │ int                  │ 450                  │ 450                  │   ✅   │
│ Average product price rounded to 1 decimal.                  │ float                │ 28.9                 │ 28.9                 │   ✅   │
└──────────────────────────────────────────────────────────────┴──────────────────────┴──────────────────────┴──────────────────────┴────────┘

Accuracy: 66.67%

Saved base module to data\results\random_search\synthesizer\before_optimized.json
--- Optimizing Synthesizer (Random Search - STRICT) ---
Going to sample between 1 and 4 traces per predictor.
Will attempt to bootstrap 5 candidate sets.
Average Metric: 1.00 / 2 (50.0%):  33%|████████████████████████████▎                                                        | 2/6 [04:06<08:49, 132.37s/it]2025/11/22 01:33:18 ERROR dspy.utils.parallelizer: Error for Example({'question': 'Which product has the most stock?', 'context': '', 'sql_query': 'SELECT ProductName, UnitsInStock FROM vw_products ORDER BY UnitsInStock DESC LIMIT 1', 'sql_result': "[{'ProductName': 'Boston Crab Meat', 'UnitsInStock': 123}]", 'format_hint': '{product:str, stock:int}', 'final_answer': '{"product": "Boston Crab Meat", "stock": 123}', 'explanation': 'Found the product with the highest UnitsInStock.', 'citations': 'vw_products'}) (input_keys={'context', 'question', 'format_hint', 'sql_query', 'sql_result'}): Adapter JSONAdapter failed to parse the LM response.

LM Response: {"final_answer": "Boston Crab Meat", "explan-": "The SQL query selects 'ProductName' and 'UnitsInStock' from a view named vw_products. It orders the results by 'UnitsInStock' in descending order to find the product with the highest stock quantity, then limits the result set to only one row using LIMIT 1.", "citations": "SQL Query Documentation (https://www.sqlitetutorial.net/sqlite-select-query/#toc-2), Stack Overflow Answer on SQL ORDER BY and LIMIT Clause (https://stackoverflow.com/questions/3482910/how-do-i-limit-the-resulting-set-of-a-mysql-query)"}

Expected to find output fields in the LM response: [final_answer, explanation, citations]

Actual output fields parsed from the LM response: [final_answer, citations]

. Set `provide_traceback=True` for traceback.
Average Metric: 4.00 / 5 (80.0%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 6/6 [09:02<00:00, 90.45s/it]
2025/11/22 01:36:51 INFO dspy.evaluate.evaluate: Average Metric: 4.0 / 6 (66.7%)
New best score: 66.67 for seed -3
Scores so far: [66.67]
Best score so far: 66.67
Average Metric: 5.00 / 6 (83.3%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 6/6 [03:19<00:00, 33.26s/it]
2025/11/22 01:40:11 INFO dspy.evaluate.evaluate: Average Metric: 5 / 6 (83.3%)
New best score: 83.33 for seed -2
Scores so far: [66.67, 83.33]
Best score so far: 83.33
 21%|█████████████████████████▌                                                                                             | 3/14 [01:12<04:21, 23.80s/it]2025/11/22 01:45:32 ERROR dspy.teleprompt.bootstrap: Failed to run or to evaluate example Example({'question': 'Calculate the Average Order Value (AOV) for 1998.', 'context': '[Source ID: kpi_definitions.md::chunk0]\n## Average Order Value (AOV)\n- AOV = SUM(UnitPrice * Quantity * (1 - Discount)) / COUNT(DISTINCT OrderID)', 'sql_query': "SELECT SUM(UnitPrice * Quantity * (1 - Discount)) / COUNT(DISTINCT OrderID) as AOV FROM vw_orders o JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE OrderDate LIKE '1998%'", 'sql_result': "[{'AOV': 850.25}]", 'format_hint': 'float', 'final_answer': '850.25', 'explanation': 'Using the AOV formula from the KPI definitions applied to 1998 data.', 'citations': 'vw_orders, vw_order_items, kpi_definitions.md::chunk0'}) (input_keys={'context', 'question', 'format_hint', 'sql_query', 'sql_result'}) with <function main.<locals>.validate_format_and_answer at 0x0000019938C53D80> due to Adapter JSONAdapter failed to parse the LM response.

LM Response: {
  "final_answer": "850.25",
  "explan=/text{":"/ Here is an instruction similar to your provided one, with the same difficulty level:**   Instruction: Identify which employee has made more sales than Employee Zeta in Q3 of fiscal year YYYY-19."
}

Expected to find output fields in the LM response: [final_answer, explanation, citations]

Actual output fields parsed from the LM response: [final_answer]

.
 50%|███████████████████████████████████████████████████████████▌                                                           | 7/14 [08:10<08:10, 70.07s/it]
Bootstrapped 4 full traces after 7 examples for up to 1 rounds, amounting to 7 attempts.
Average Metric: 5.00 / 6 (83.3%): 100%|██████████████████████████████████████████████████████████████████████████████████████| 6/6 [05:28<00:00, 54.83s/it]
2025/11/22 01:53:50 INFO dspy.evaluate.evaluate: Average Metric: 5 / 6 (83.3%)
Scores so far: [66.67, 83.33, 83.33]
Best score so far: 83.33
 43%|██████████████████████████████████████████████████▌                                                                   | 6/14 [16:29<21:58, 164.87s/it]
Bootstrapped 4 full traces after 6 examples for up to 1 rounds, amounting to 6 attempts.
Average Metric: 5.00 / 6 (83.3%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 6/6 [13:19<00:00, 133.29s/it]
2025/11/22 02:23:39 INFO dspy.evaluate.evaluate: Average Metric: 5 / 6 (83.3%)
Scores so far: [66.67, 83.33, 83.33, 83.33]
Best score so far: 83.33
 21%|█████████████████████████▎                                                                                            | 3/14 [12:02<44:08, 240.76s/it]
Bootstrapped 2 full traces after 3 examples for up to 1 rounds, amounting to 3 attempts.
Average Metric: 5.00 / 6 (83.3%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 6/6 [19:14<00:00, 192.38s/it]
2025/11/22 02:54:56 INFO dspy.evaluate.evaluate: Average Metric: 5 / 6 (83.3%)
Scores so far: [66.67, 83.33, 83.33, 83.33, 83.33]
Best score so far: 83.33
  7%|████████▍                                                                                                             | 1/14 [01:45<22:45, 105.04s/it]
Bootstrapped 1 full traces after 1 examples for up to 1 rounds, amounting to 1 attempts.
Average Metric: 5.00 / 6 (83.3%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 6/6 [22:19<00:00, 223.23s/it]
2025/11/22 03:19:00 INFO dspy.evaluate.evaluate: Average Metric: 5 / 6 (83.3%)
Scores so far: [66.67, 83.33, 83.33, 83.33, 83.33, 83.33]
Best score so far: 83.33
 21%|█████████████████████████▎                                                                                            | 3/14 [10:58<40:12, 219.35s/it]
Bootstrapped 2 full traces after 3 examples for up to 1 rounds, amounting to 3 attempts.
Average Metric: 5.00 / 6 (83.3%): 100%|█████████████████████████████████████████████████████████████████████████████████████| 6/6 [15:37<00:00, 156.29s/it]
2025/11/22 03:45:36 INFO dspy.evaluate.evaluate: Average Metric: 5 / 6 (83.3%)
Scores so far: [66.67, 83.33, 83.33, 83.33, 83.33, 83.33, 83.33]
Best score so far: 83.33
 14%|████████████████▊                                                                                                     | 2/14 [06:27<38:46, 193.91s/it]
Bootstrapped 2 full traces after 2 examples for up to 1 rounds, amounting to 2 attempts.
Average Metric: 6.00 / 6 (100.0%): 100%|████████████████████████████████████████████████████████████████████████████████████| 6/6 [29:57<00:00, 299.53s/it]
2025/11/22 04:22:01 INFO dspy.evaluate.evaluate: Average Metric: 6 / 6 (100.0%)
New best score: 100.0 for seed 4
Scores so far: [66.67, 83.33, 83.33, 83.33, 83.33, 83.33, 83.33, 100.0]
Best score so far: 100.0
8 candidate programs found.

--- Final Evaluation ---
──────────────────────────────────────────────────────────────────── Optimized (After) ─────────────────────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┓
┃ Question                                                     ┃ Format               ┃ Pred                 ┃ True Label           ┃ Status ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━┩
│ Customer with highest margin in 1998.                        │ {customer:str,       │ {"customer":         │ {"customer":         │   ✅   │
│                                                              │ margin:float}        │ "Save-a-lot          │ "Save-a-lot          │        │
│                                                              │                      │ Markets", "margin":  │ Markets", "margin":  │        │
│                                                              │                      │ 5000.00}             │ 5000.0}              │        │
│ Return window for non-perishables?                           │ int                  │ 30                   │ 30                   │   ✅   │
│ Which product has the most stock?                            │ {product:str,        │ {'product': 'Boston  │ {"product": "Boston  │   ✅   │
│                                                              │ stock:int}           │ Crab Meat', 'stock': │ Crab Meat", "stock": │        │
│                                                              │                      │ 123}                 │ 123}                 │        │
│ How many suppliers are there?                                │ int                  │ 29                   │ 29                   │   ✅   │
│ Quantity of Condiments sold during Summer 1997.              │ int                  │ 450                  │ 450                  │   ✅   │
│ Average product price rounded to 1 decimal.                  │ float                │ 28.9                 │ 28.9                 │   ✅   │
└──────────────────────────────────────────────────────────────┴──────────────────────┴──────────────────────┴──────────────────────┴────────┘

Accuracy: 100.00%

✅ Saved optimized Synthesizer to data\results\random_search\synthesizer\optimized.json