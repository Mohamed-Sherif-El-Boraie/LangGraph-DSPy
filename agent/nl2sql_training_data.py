import dspy
from agent.tools.sqlite_tool import SQLiteTool

db = SQLiteTool()
schema = db.get_schema()


NL2SQL_TRAIN_EXAMPLES = [
    dspy.Example(
        question="List all products that are discontinued.",
        db_schema=schema,
        plan="Filter vw_products by Discontinued = 1 (or true).",
        previous_error="",
        sql_query="SELECT ProductName FROM vw_products WHERE Discontinued = 1"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Which customers are located in London?",
        db_schema=schema,
        plan="Filter vw_customers by City = 'London'.",
        previous_error="",
        sql_query="SELECT CompanyName, ContactName FROM vw_customers WHERE City = 'London'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Show me the list of employees in the USA.",
        db_schema=schema,
        plan="Filter vw_employees by Country = 'USA'.",
        previous_error="",
        sql_query="SELECT FirstName, LastName, Title FROM vw_employees WHERE Country = 'USA'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What are the contact names for suppliers in Germany?",
        db_schema=schema,
        plan="Filter vw_suppliers by Country = 'Germany'.",
        previous_error="",
        sql_query="SELECT ContactName, CompanyName FROM vw_suppliers WHERE Country = 'Germany'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="List products with a unit price greater than 50.",
        db_schema=schema,
        plan="Filter vw_products where UnitPrice > 50.",
        previous_error="",
        sql_query="SELECT ProductName, UnitPrice FROM vw_products WHERE UnitPrice > 50"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="How many orders have been placed in total?",
        db_schema=schema,
        plan="Count rows in vw_orders.",
        previous_error="",
        sql_query="SELECT COUNT(*) FROM vw_orders"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What is the total quantity of products sold?",
        db_schema=schema,
        plan="Sum Quantity from vw_order_items.",
        previous_error="",
        sql_query="SELECT SUM(Quantity) FROM vw_order_items"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Count the number of customers in each country.",
        db_schema=schema,
        plan="Group vw_customers by Country and count.",
        previous_error="",
        sql_query="SELECT Country, COUNT(CustomerID) FROM vw_customers GROUP BY Country"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What is the average unit price of all products?",
        db_schema=schema,
        plan="Average UnitPrice from vw_products.",
        previous_error="",
        sql_query="SELECT AVG(UnitPrice) FROM vw_products"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="List all products in the 'Beverages' category.",
        db_schema=schema,
        plan="Join vw_products and vw_categories. Filter by CategoryName = 'Beverages'.",
        previous_error="",
        sql_query="SELECT p.ProductName FROM vw_products p JOIN vw_categories c ON p.CategoryID = c.CategoryID WHERE c.CategoryName = 'Beverages'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Show the supplier name for the product 'Chai'.",
        db_schema=schema,
        plan="Join vw_products and vw_suppliers. Filter by ProductName = 'Chai'.",
        previous_error="",
        sql_query="SELECT s.CompanyName FROM vw_suppliers s JOIN vw_products p ON s.SupplierID = p.SupplierID WHERE p.ProductName = 'Chai'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Find the total number of orders handled by employee 'Nancy Davolio'.",
        db_schema=schema,
        plan="Join vw_orders and vw_employees. Filter by FirstName='Nancy' and LastName='Davolio'. Count Orders.",
        previous_error="",
        sql_query="SELECT COUNT(o.OrderID) FROM vw_orders o JOIN vw_employees e ON o.EmployeeID = e.EmployeeID WHERE e.FirstName = 'Nancy' AND e.LastName = 'Davolio'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="List the customer names who bought 'Tofu'.",
        db_schema=schema,
        plan="Join Customers -> Orders -> Order Items -> Products. Filter Product = 'Tofu'.",
        previous_error="",
        sql_query="SELECT DISTINCT c.CompanyName FROM vw_customers c JOIN vw_orders o ON c.CustomerID = o.CustomerID JOIN vw_order_items oi ON o.OrderID = oi.OrderID JOIN vw_products p ON oi.ProductID = p.ProductID WHERE p.ProductName = 'Tofu'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="How many orders were placed in 1997?",
        db_schema=schema,
        plan="Filter vw_orders by OrderDate between '1997-01-01' and '1997-12-31'.",
        previous_error="",
        sql_query="SELECT COUNT(*) FROM vw_orders WHERE OrderDate BETWEEN '1997-01-01' AND '1997-12-31'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Total revenue in the first quarter of 1998.",
        db_schema=schema,
        plan="Sum revenue (UnitPrice * Quantity * (1-Discount)). Date range: 1998-01-01 to 1998-03-31.",
        previous_error="",
        sql_query="SELECT SUM(oi.UnitPrice * oi.Quantity * (1 - oi.Discount)) FROM vw_orders o JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE o.OrderDate BETWEEN '1998-01-01' AND '1998-03-31'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What is the total revenue generated by 'Seafood' products?",
        db_schema=schema,
        plan="Join Products/Categories/OrderItems. Filter Category='Seafood'. Sum Revenue.",
        previous_error="",
        sql_query="SELECT SUM(oi.UnitPrice * oi.Quantity * (1 - oi.Discount)) FROM vw_order_items oi JOIN vw_products p ON oi.ProductID = p.ProductID JOIN vw_categories c ON p.CategoryID = c.CategoryID WHERE c.CategoryName = 'Seafood'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Calculate the Average Order Value (AOV) for 1997.",
        db_schema=schema,
        plan="KPI: Total Revenue / Count Distinct Orders. Filter Year=1997.",
        previous_error="",
        sql_query="SELECT SUM(oi.UnitPrice * oi.Quantity * (1 - oi.Discount)) / COUNT(DISTINCT o.OrderID) FROM vw_orders o JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE o.OrderDate BETWEEN '1997-01-01' AND '1997-12-31'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What is the total Gross Margin for the 'Beverages' category?",
        db_schema=schema,
        plan="KPI: Gross Margin. Approx Cost = 0.7 * UnitPrice. Margin = Sum((Price - 0.7*Price) * Qty * (1-Disc)). Filter Category='Beverages'.",
        previous_error="",
        sql_query="SELECT SUM((oi.UnitPrice - (oi.UnitPrice * 0.7)) * oi.Quantity * (1 - oi.Discount)) FROM vw_order_items oi JOIN vw_products p ON oi.ProductID = p.ProductID JOIN vw_categories c ON p.CategoryID = c.CategoryID WHERE c.CategoryName = 'Beverages'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Who is the top customer by Gross Margin in 1997?",
        db_schema=schema,
        plan="KPI: Gross Margin (Approx 30% of revenue). Join Customers/Orders/Items. Filter Year=1997. Group by Customer. Order Desc Limit 1.",
        previous_error="",
        sql_query="SELECT c.CompanyName, SUM((oi.UnitPrice * 0.3) * oi.Quantity * (1 - oi.Discount)) as Margin FROM vw_customers c JOIN vw_orders o ON c.CustomerID = o.CustomerID JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE o.OrderDate BETWEEN '1997-01-01' AND '1997-12-31' GROUP BY c.CustomerID ORDER BY Margin DESC LIMIT 1"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Total Gross Margin for Employee 'Andrew Fuller'.",
        db_schema=schema,
        plan="KPI: Gross Margin. Join Employees/Orders/Items. Filter Name. Sum Margin.",
        previous_error="",
        sql_query="SELECT SUM(oi.UnitPrice * 0.3 * oi.Quantity * (1 - oi.Discount)) FROM vw_employees e JOIN vw_orders o ON e.EmployeeID = o.EmployeeID JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE e.FirstName = 'Andrew' AND e.LastName = 'Fuller'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What are the top 5 products by quantity sold?",
        db_schema=schema,
        plan="Group vw_order_items by ProductID. Sum Quantity. Order Desc Limit 5.",
        previous_error="",
        sql_query="SELECT p.ProductName, SUM(oi.Quantity) as TotalQty FROM vw_products p JOIN vw_order_items oi ON p.ProductID = oi.ProductID GROUP BY p.ProductID ORDER BY TotalQty DESC LIMIT 5"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Which 3 countries have the most customers?",
        db_schema=schema,
        plan="Group vw_customers by Country. Count ID. Order Desc Limit 3.",
        previous_error="",
        sql_query="SELECT Country, COUNT(CustomerID) as Cnt FROM vw_customers GROUP BY Country ORDER BY Cnt DESC LIMIT 3"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Top 3 best-selling categories by revenue.",
        db_schema=schema,
        plan="Join Category->Product->OrderItem. Sum Revenue. Group by Category. Order Desc Limit 3.",
        previous_error="",
        sql_query="SELECT c.CategoryName, SUM(oi.UnitPrice * oi.Quantity * (1 - oi.Discount)) as Revenue FROM vw_categories c JOIN vw_products p ON c.CategoryID = p.CategoryID JOIN vw_order_items oi ON p.ProductID = oi.ProductID GROUP BY c.CategoryID ORDER BY Revenue DESC LIMIT 3"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="List products that have never been ordered.",
        db_schema=schema,
        plan="Find products in vw_products not in vw_order_items.",
        previous_error="",
        sql_query="SELECT ProductName FROM vw_products WHERE ProductID NOT IN (SELECT DISTINCT ProductID FROM vw_order_items)"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Which employee has processed the most orders?",
        db_schema=schema,
        plan="Group vw_orders by EmployeeID. Count Orders. Order Desc Limit 1.",
        previous_error="",
        sql_query="SELECT e.FirstName, e.LastName, COUNT(o.OrderID) as OrderCount FROM vw_employees e JOIN vw_orders o ON e.EmployeeID = o.EmployeeID GROUP BY e.EmployeeID ORDER BY OrderCount DESC LIMIT 1"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Revenue for the 'Dairy Products' category in 1997.",
        db_schema=schema,
        plan="Join Category->Product->OrderItem->Order. Filter Category and Year. Sum Revenue.",
        previous_error="",
        sql_query="SELECT SUM(oi.UnitPrice * oi.Quantity * (1 - oi.Discount)) FROM vw_categories c JOIN vw_products p ON c.CategoryID = p.CategoryID JOIN vw_order_items oi ON p.ProductID = oi.ProductID JOIN vw_orders o ON oi.OrderID = o.OrderID WHERE c.CategoryName = 'Dairy Products' AND o.OrderDate BETWEEN '1997-01-01' AND '1997-12-31'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="List orders with a freight cost higher than 100.",
        db_schema=schema,
        plan="Filter vw_orders by Freight > 100.",
        previous_error="",
        sql_query="SELECT OrderID, Freight FROM vw_orders WHERE Freight > 100"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="What is the total quantity of 'Alice Mutton' sold?",
        db_schema=schema,
        plan="Join Product->OrderItem. Filter Product Name. Sum Quantity.",
        previous_error="",
        sql_query="SELECT SUM(oi.Quantity) FROM vw_products p JOIN vw_order_items oi ON p.ProductID = oi.ProductID WHERE p.ProductName = 'Alice Mutton'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="Which shipper was used the most?",
        db_schema=schema,
        plan="Group vw_orders by ShipVia (Shipper). Count Orders. Note: ShipperName is not in vw_orders, mostly ShipVia ID.",
        previous_error="",
        sql_query="SELECT ShipVia, COUNT(*) as NumOrders FROM vw_orders GROUP BY ShipVia ORDER BY NumOrders DESC LIMIT 1"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),

    dspy.Example(
        question="How many distinct products has customer 'ALFKI' ordered?",
        db_schema=schema,
        plan="Join Customer->Order->Item. Filter CustomerID='ALFKI'. Count Distinct ProductID.",
        previous_error="",
        sql_query="SELECT COUNT(DISTINCT oi.ProductID) FROM vw_customers c JOIN vw_orders o ON c.CustomerID = o.CustomerID JOIN vw_order_items oi ON o.OrderID = oi.OrderID WHERE c.CustomerID = 'ALFKI'"
    ).with_inputs("question", "db_schema", "plan", "previous_error"),
]