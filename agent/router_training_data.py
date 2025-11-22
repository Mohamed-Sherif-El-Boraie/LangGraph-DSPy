import dspy

ROUTER_TRAIN_EXAMPLES = [
    dspy.Example(question="What is the return policy for cheese?", classification="rag").with_inputs("question"),
    dspy.Example(question="How many days can I return milk?", classification="rag").with_inputs("question"),
    dspy.Example(question="What are the details for Winter Classics 1997?", classification="rag").with_inputs("question"),
    dspy.Example(question="Can I return opened beverages?", classification="rag").with_inputs("question"),
    dspy.Example(question="List the categories in the catalog.", classification="rag").with_inputs("question"),
    dspy.Example(question="How is Gross Margin defined?", classification="rag").with_inputs("question"),
    dspy.Example(question="What constitutes a perishable item?", classification="rag").with_inputs("question"),
    
    dspy.Example(question="Total revenue for all products?", classification="sql").with_inputs("question"),
    dspy.Example(question="List top 5 customers by sales.", classification="sql").with_inputs("question"),
    dspy.Example(question="How many orders were placed in 1997?", classification="sql").with_inputs("question"),
    dspy.Example(question="What is the unit price of Chang?", classification="sql").with_inputs("question"),
    dspy.Example(question="Which supplier has the most products?", classification="sql").with_inputs("question"),
    dspy.Example(question="Top 3 products by inventory count.", classification="sql").with_inputs("question"),
    dspy.Example(question="Total quantity of tofu sold.", classification="sql").with_inputs("question"),
    dspy.Example(question="List all employees in the USA.", classification="sql").with_inputs("question"),

    dspy.Example(question="Sales of Beverages during Summer 1997?", classification="hybrid").with_inputs("question"),
    dspy.Example(question="Who had the highest margin in Winter 1997?", classification="hybrid").with_inputs("question"),
    dspy.Example(question="What is the AOV for orders in 1996?", classification="hybrid").with_inputs("question"),
    dspy.Example(question="Which category sold best during the Summer Beverages event?", classification="hybrid").with_inputs("question"),
    dspy.Example(question="Top customer by Gross Margin (using approx cost) in 1997.", classification="hybrid").with_inputs("question"),
    dspy.Example(question="Revenue for Condiments during the Winter Classics promo.", classification="hybrid").with_inputs("question"),
]