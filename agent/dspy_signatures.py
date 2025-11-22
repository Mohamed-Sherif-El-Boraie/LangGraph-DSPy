import dspy



# Router
class RouterSignature(dspy.Signature):
    """Classify the user question into one of three categories"""
    
    question = dspy.InputField()
    classification = dspy.OutputField(desc="One of: rag, sql, hybrid")

class Router(dspy.Module):
    '''
    Router Module
    '''
    def __init__(self):
        super().__init__()
        self.prog = dspy.Predict(RouterSignature)
    
    def forward(self, question):
        return self.prog(question=question)

        
class RAGModule(dspy.Module):
    '''
    RAG Module
    '''
    def __init__(self,  num_passages=4):
        super().__init__()
        self.retrieve = dspy.Retrieve(k=num_passages)
        self.generate_answer = dspy.ChainOfThought("context, question -> answer")
    
    def forward(self, question):
        context = self.retrieve(question)
        print(context)
        prediction = self.generate_answer(context=context, question=question)
        return prediction.answer

class PlannerSignature(dspy.Signature):
    """Analyze the question and retrieved documents to extract specific constraints for a SQL query."""
    
    question = dspy.InputField()
    context = dspy.InputField(desc="Retrieved document chunks")
    
    analysis = dspy.OutputField(desc="Brief analysis of dates, formulas, and entities found in context")
    sql_hints = dspy.OutputField(desc="Generate SQL query hints and filters (e.g., Date='1997-01-01', Category='Beverages')")

class Planner(dspy.Module):
    '''
    Analyze the question and retrieved documents to extract specific constraints for a SQL query.
    '''
    def __init__(self):
        super().__init__()
        self.prog = dspy.ChainOfThought(PlannerSignature)
    
    def forward(self, question, context):
        # Join context if it's a list
        ctx_str = "\n\n".join(context) if isinstance(context, list) else str(context)
        planner_thoughts = self.prog(question=question, context=ctx_str)
        print(f"Planner Thoughts: {planner_thoughts}")
        return planner_thoughts

class SQLSignature(dspy.Signature):
    """Generate a SQLite query. 
    Rules:
    1. Use views: vw_orders, vw_order_items, vw_products, vw_customers, vw_categories, vw_suppliers, vw_employees.
    2. Revenue = SUM(UnitPrice * Quantity * (1 - Discount)).
    3. CostOfGoods ≈ 0.7 * UnitPrice
    4. Use ONLY column names and table names EXACTLY as shown in the schema.
    5. Do NOT invent column names.
    6. Do NOT use snake_case versions of PascalCase names.
    7. Every SELECT must include a FROM clause.
    8. Every GROUP BY must match the columns in SELECT.
    9. NEVER write illustrative or placeholder SQL.
    10. NEVER include comments in the SQL.
    11. The output MUST be valid SQLite SQL.
    """
    
    question = dspy.InputField()
    db_schema = dspy.InputField()
    plan = dspy.InputField()
    previous_error = dspy.InputField(desc="Error from previous run, if any", default="")
    
    sql_query = dspy.OutputField(desc="Executable SQL query.")

class SQLGenerator(dspy.Module):
    '''
    SQL Generator Module
    '''
    def __init__(self):
        super().__init__()
        self.prog = dspy.ChainOfThought(SQLSignature)
    
    def forward(self, question, db_schema, plan, previous_error=""):
        return self.prog(question=question, db_schema=db_schema, plan=plan, previous_error=previous_error)

# Synthesizer
class SynthesizerSignature(dspy.Signature):
    """
    Answer the question based on the SQL results and context provided. Do NOT invent column names.
    """
    
    question = dspy.InputField()
    sql_query = dspy.InputField()
    sql_result = dspy.InputField()
    context = dspy.InputField()
    format_hint = dspy.InputField()
    
    final_answer = dspy.OutputField(desc="The final answer value matching the requested format.")
    explanation = dspy.OutputField(desc="A brief explanation of the answer.")
    citations = dspy.OutputField(desc="A comma-separated list of sources used (e.g. 'policy.md::chunk1') and DB tables used (e.g. 'vw_products').")

class Synthesizer(dspy.Module):
    '''
    Synthesizer Module
    '''
    def __init__(self):
        super().__init__()
        self.prog = dspy.Predict(SynthesizerSignature)
        # self.prog = dspy.ChainOfThought(SynthesizerSignature)
    
    def forward(self, question, sql_query, sql_result, context, format_hint):
        ctx_str = "\n\n".join(context) if isinstance(context, list) else str(context)
        return self.prog(
            question=question, 
            sql_query=sql_query, 
            sql_result=str(sql_result), 
            context=ctx_str, 
            format_hint=format_hint
        )