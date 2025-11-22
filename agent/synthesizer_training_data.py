import dspy

SYNTHESIZER_TRAIN_EXAMPLES = [
    dspy.Example(
        question="What is the maximum return window (days) for Perishables?",
        context="[Source ID: product_policy.md::chunk0]\n# Returns & Policy\n- Perishables (Produce, Seafood, Dairy): 3–7 days.\n- Beverages unopened: 14 days.",
        sql_query="",
        sql_result="No SQL executed",
        format_hint="int",
        final_answer="7",
        explanation="The product policy states that Perishables have a return window of 3–7 days; the maximum is 7.",
        citations="product_policy.md::chunk0"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="How many employees are there?",
        context="",
        sql_query="SELECT COUNT(*) as Cnt FROM vw_employees",
        sql_result="[{'Cnt': 9}]",
        format_hint="int",
        final_answer="9",
        explanation="The SQL query counted the rows in the employees table.",
        citations="vw_employees"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="What is the total freight cost for all orders?",
        context="",
        sql_query="SELECT SUM(Freight) as TotalFreight FROM vw_orders",
        sql_result="[{'TotalFreight': 64942.69}]",
        format_hint="float",
        final_answer="64942.69",
        explanation="Aggregated the Freight column from the orders table.",
        citations="vw_orders"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Calculate the Average Order Value (AOV) for 1998.",
        context="[Source ID: kpi_definitions.md::chunk0]\n## Average Order Value (AOV)\n- AOV = SUM(UnitPrice * Quantity * (1 - Discount)) / COUNT(DISTINCT OrderID)",
        sql_query="SELECT SUM(UnitPrice * Quantity * (1 - Discount)) / COUNT(DISTINCT OrderID) as AOV FROM vw_orders o JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE OrderDate LIKE '1998%'",
        sql_result="[{'AOV': 850.25}]",
        format_hint="float",
        final_answer="850.25",
        explanation="Using the AOV formula from the KPI definitions applied to 1998 data.",
        citations="vw_orders, vw_order_items, kpi_definitions.md::chunk0"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="List the top 2 most expensive products.",
        context="",
        sql_query="SELECT ProductName, UnitPrice FROM vw_products ORDER BY UnitPrice DESC LIMIT 2",
        sql_result="[{'ProductName': 'Côte de Blaye', 'UnitPrice': 263.5}, {'ProductName': 'Thüringer Rostbratwurst', 'UnitPrice': 123.79}]",
        format_hint="list[{product:str, price:float}]",
        final_answer='[{"product": "Côte de Blaye", "price": 263.5}, {"product": "Thüringer Rostbratwurst", "price": 123.79}]',
        explanation="Retrieved the top 2 products by UnitPrice from the database.",
        citations="vw_products"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Total revenue for 'Seafood' in 1997.",
        context="[Source ID: catalog.md::chunk0]\nCategories include Beverages, Condiments... Seafood.",
        sql_query="SELECT SUM(UnitPrice * Quantity * (1 - Discount)) as Rev FROM vw_order_items oi JOIN vw_products p ON oi.ProductID = p.ProductID JOIN vw_categories c ON p.CategoryID = c.CategoryID WHERE c.CategoryName = 'Seafood' AND OrderDate LIKE '1997%'",
        sql_result="[{'Rev': 25000.10}]",
        format_hint="float",
        final_answer="25000.10",
        explanation="Calculated revenue for the Seafood category during 1997 using the standard revenue formula.",
        citations="vw_order_items, vw_products, vw_categories"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="How many products are named 'iPhone'?",
        context="",
        sql_query="SELECT COUNT(*) as Cnt FROM vw_products WHERE ProductName = 'iPhone'",
        sql_result="[{'Cnt': 0}]",
        format_hint="int",
        final_answer="0",
        explanation="The database returned a count of 0 for products named 'iPhone'.",
        citations="vw_products"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="List the product categories mentioned in the catalog.",
        context="[Source ID: catalog.md::chunk0]\nCategories include Beverages, Condiments, Confections, Dairy Products, Grains/Cereals, Meat/Poultry, Produce, Seafood.",
        sql_query="",
        sql_result="No SQL executed",
        format_hint="list[str]",
        final_answer='["Beverages", "Condiments", "Confections", "Dairy Products", "Grains/Cereals", "Meat/Poultry", "Produce", "Seafood"]',
        explanation="Extracted the list of categories directly from the catalog document.",
        citations="catalog.md::chunk0"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Total Gross Margin for 'Confections' in 1996.",
        context="[Source ID: kpi_definitions.md::chunk1]\n- GM = SUM((UnitPrice - CostOfGoods) * Quantity * (1 - Discount))\n- If cost is missing, approximate with 70% of UnitPrice.",
        sql_query="SELECT SUM((UnitPrice * 0.3) * Quantity * (1 - Discount)) as GM FROM vw_order_items oi ... WHERE CategoryName='Confections'",
        sql_result="[{'GM': 4500.55}]",
        format_hint="float",
        final_answer="4500.55",
        explanation="Calculated Gross Margin using the approximation (30% of revenue) defined in the KPI docs.",
        citations="vw_order_items, kpi_definitions.md::chunk1"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Which city has the most customers?",
        context="",
        sql_query="SELECT City FROM vw_customers GROUP BY City ORDER BY COUNT(*) DESC LIMIT 1",
        sql_result="[{'City': 'London'}]",
        format_hint="str",
        final_answer="London",
        explanation="London is the city with the highest count of customers.",
        citations="vw_customers"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Who is the employee with ID 5?",
        context="",
        sql_query="SELECT FirstName, LastName FROM vw_employees WHERE EmployeeID = 5",
        sql_result="[{'FirstName': 'Steven', 'LastName': 'Buchanan'}]",
        format_hint="{first:str, last:str}",
        final_answer='{"first": "Steven", "last": "Buchanan"}',
        explanation="Retrieved the first and last name for EmployeeID 5.",
        citations="vw_employees"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="What happens if I open a beverage?",
        context="[Source ID: product_policy.md::chunk0]\nBeverages unopened: 14 days; opened: no returns.",
        sql_query="",
        sql_result="No SQL executed",
        format_hint="str",
        final_answer="No returns allowed",
        explanation="The policy states that opened beverages cannot be returned.",
        citations="product_policy.md::chunk0"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Revenue during 'Winter Classics 1997'.",
        context="[Source ID: marketing_calendar.md::chunk1]\nWinter Classics 1997: 1997-12-01 to 1997-12-31.",
        sql_query="SELECT SUM(UnitPrice*Quantity*(1-Discount)) FROM ... WHERE OrderDate BETWEEN '1997-12-01' AND '1997-12-31'",
        sql_result="[{'Total': 12000.00}]",
        format_hint="float",
        final_answer="12000.00",
        explanation="Revenue calculated for the specific dates defined in the Winter Classics 1997 calendar entry.",
        citations="vw_orders, marketing_calendar.md::chunk1"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Who reports to Employee 1?",
        context="",
        sql_query="SELECT LastName FROM vw_employees WHERE ReportsTo = 1",
        sql_result="[{'LastName': 'Fuller'}, {'LastName': 'Callahan'}]",
        format_hint="list[str]",
        final_answer='["Fuller", "Callahan"]',
        explanation="Listed employees who report to ID 1.",
        citations="vw_employees"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Customer with highest margin in 1998.",
        context="[Source ID: kpi_definitions.md::chunk1]\nMargin approx cost 70%.",
        sql_query="SELECT CompanyName, SUM(Margin) as TotalMargin ... ORDER BY TotalMargin DESC LIMIT 1",
        sql_result="[{'CompanyName': 'Save-a-lot Markets', 'TotalMargin': 5000}]",
        format_hint="{customer:str, margin:float}",
        final_answer='{"customer": "Save-a-lot Markets", "margin": 5000.0}',
        explanation="Identified top customer by approximate gross margin for 1998.",
        citations="vw_customers, vw_orders, kpi_definitions.md::chunk1"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Return window for non-perishables?",
        context="[Source ID: product_policy.md::chunk0]\nNon-perishables: 30 days.",
        sql_query="",
        sql_result="No SQL executed",
        format_hint="int",
        final_answer="30",
        explanation="The policy explicitly states 30 days for non-perishables.",
        citations="product_policy.md::chunk0"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Which product has the most stock?",
        context="",
        sql_query="SELECT ProductName, UnitsInStock FROM vw_products ORDER BY UnitsInStock DESC LIMIT 1",
        sql_result="[{'ProductName': 'Boston Crab Meat', 'UnitsInStock': 123}]",
        format_hint="{product:str, stock:int}",
        final_answer='{"product": "Boston Crab Meat", "stock": 123}',
        explanation="Found the product with the highest UnitsInStock.",
        citations="vw_products"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="How many suppliers are there?",
        context="",
        sql_query="SELECT COUNT(*) as Cnt FROM vw_suppliers",
        sql_result="[{'Cnt': 29}]",
        format_hint="int",
        final_answer="29",
        explanation="Counted the total number of records in the suppliers table.",
        citations="vw_suppliers"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Quantity of Condiments sold during Summer 1997.",
        context="[Source ID: marketing_calendar.md::chunk0]\nSummer Beverages 1997 (June). Focus on Beverages and Condiments.",
        sql_query="SELECT SUM(Quantity) FROM ... WHERE Date BETWEEN '1997-06-01' AND '1997-06-30' AND Category='Condiments'",
        sql_result="[{'Total': 450}]",
        format_hint="int",
        final_answer="450",
        explanation="Summed quantity of Condiments during the Summer 1997 date range (June).",
        citations="vw_order_items, marketing_calendar.md::chunk0"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),

    dspy.Example(
        question="Average product price rounded to 1 decimal.",
        context="",
        sql_query="SELECT AVG(UnitPrice) FROM vw_products",
        sql_result="[{'Avg': 28.8663}]",
        format_hint="float",
        final_answer="28.9",
        explanation="Calculated average unit price and rounded to 1 decimal place as requested.",
        citations="vw_products"
    ).with_inputs("question", "context", "sql_query", "sql_result", "format_hint"),
]