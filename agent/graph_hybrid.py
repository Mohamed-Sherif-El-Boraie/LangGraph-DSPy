import os 
import re
import json
import ast
from typing import TypedDict, List, Any
from langgraph.graph import StateGraph, END
from agent.dspy_signatures import Router, Planner, SQLGenerator, Synthesizer, RAGModule
from agent.tools.sqlite_tool import SQLiteTool



# SQL Tool
db = SQLiteTool()

# Modules
router_module = Router()
rag_module = RAGModule() 
planner_module = Planner()
sql_module = SQLGenerator()
synth_module = Synthesizer()

# Load Optimized Weights for both SQL and Router Modules
if os.path.exists("data/results/randomsearch_router/optimized.json"):
    print("Loading optimized Router...")
    router_module.load("data/results/randomsearch_router/optimized.json")

if os.path.exists("data/results/randomsearch_nl2sql/optimized.json"):
    print("Loading optimized SQL Generator...")
    sql_module.load("data/results/randomsearch_nl2sql/optimized.json")

if os.path.exists("data/results/randomsearch_synthesizer/optimized.json"):
    print("Loading optimized Synthesizer...")
    synth_module.load("data/results/randomsearch_synthesizer/optimized.json")

# State
class AgentState(TypedDict):
    question: str
    format_hint: str
    mode: str
    retrieved_passages: List[str] 
    plan: str
    sql_query: str
    sql_result: Any
    sql_error: str
    final_answer: Any
    explanation: str
    citations: List[str]
    retry_count: int
    retrieval_score: float

# Nodes
def node_router(state: AgentState):
    """Routes the question [hybrid, sql, rag]"""
    pred = router_module(question=state['question'])
    mode = pred.classification.lower().strip()
    if 'hybrid' in mode: mode = 'hybrid'
    elif 'sql' in mode: mode = 'sql'
    else: mode = 'rag'
    print(f"Routing to: {mode}")
    return {"mode": mode}

def node_retrieve(state: AgentState):
    """Retrieves relevant passages from the docs."""
    print("Retrieving")
    passages = rag_module(question=state['question'])

    score = 1.0 if passages  and len(passages) > 0 else 0.0
    return {"retrieved_passages": passages, "retrieval_score": score}

def node_plan(state: AgentState):
    """Plans the SQL query based on the retrieved passages."""
    print("Planning")
    pred = planner_module(question=state['question'], context=state['retrieved_passages'])
    
    plan_str = (f"Analysis: {pred.analysis}\n"
                f"SQL Hints: {pred.sql_hints}")
    return {"plan": plan_str}

def node_generate_sql(state: AgentState):
    """Generates the SQL query based on the plan."""
    print(f"Generating SQL (Attempt {state.get('retry_count', 0) + 1})")
    schema = db.get_schema()
    plan = state.get('plan', "No specific plan.")
    prev_err = state.get('sql_error', "")
    
    try:
        pred = sql_module(
        question=state['question'],
        db_schema=schema,
        plan=plan,
        previous_error=prev_err
        )
        raw_sql = pred.sql_query.replace("```sql", "").replace("```", "").strip()
        print(f"Generated SQL (Attempt {state.get('retry_count', 0) + 1}): {raw_sql}")
        return {"sql_query": raw_sql}

    except Exception as e:
        print(f"SQL Generation Error: {e}")
        return {"sql_query": "", "sql_error": str(e)}
        

def node_execute_sql(state: AgentState):
    """Executes the SQL query."""
    print("Executing SQL")
    rows, error = db.execute_query(state['sql_query'])
    if error:
        print(f"SQL Error: {error}")
        return {"sql_result": None, "sql_error": error}
    return {"sql_result": rows, "sql_error": None}


def node_synthesize(state: AgentState):
    """Synthesizes the final answer."""
    print("Synthesizing Answer")

    sql_q = state.get('sql_query', "")
    sql_r = state.get('sql_result', "No SQL executed")
    
    try:
        pred = synth_module(
            question=state['question'],
            sql_query=sql_q,
            sql_result=sql_r,
            context=state['retrieved_passages'],
            format_hint=state['format_hint']
        )
        
        citations_raw = pred.citations
        citations = [c.strip() for c in citations_raw.split(',')] if isinstance(citations_raw, str) else citations_raw

        ans = pred.final_answer
        fmt = state['format_hint']
        
        # Int
        if fmt == 'int':

            matches = re.findall(r"[-+]?\d+", str(ans))
            if matches:
                ans = int(matches[0])
            else:
                pass 

        # Float
        elif fmt == 'float':
            matches = re.findall(r"[-+]?\d*\.\d+|\d+", str(ans))
            if matches:
                ans = float(matches[0])

        # Lists/JSON
        elif 'list' in fmt or '{' in fmt or 'json' in fmt:
            try:
                if isinstance(ans, str):
                    clean_json = ans.replace("```json", "").replace("```", "").strip()
                    ans = json.loads(clean_json)
            except:
                try:
                    ans = ast.literal_eval(clean_json)
                except:
                    pass 
        
        # String (Default) - Clean quotes
        else:
            ans = str(ans).strip().strip('"').strip("'")
            

        return {
            "final_answer": ans,
            "explanation": pred.explanation,
            "citations": citations
        } 
        
    except Exception as e:
        print(f"Synthesizer Error: {e}")
        return {
            "final_answer": "Error Generating Answer",
            "explanation": "Model failed to synthesize response.",
            "citations": []
        }

def repair_check_sql(state: AgentState):
    '''Loop back if SQL Error AND we have retries left'''
    if state.get('sql_error') and state.get('retry_count', 0) < 2:
        return "retry_sql"
    return "synthesize"

def repair_check_synth(state: AgentState):
    '''Loop back if answer is the Error String AND we have retries left'''
    if state.get("final_answer") == "Error Generating Answer" and state.get("retry_count", 0) < 2:
        return "retry_synth"
    return "end"

def route_check(state: AgentState):
    '''Route to plan if mode is not rag, else synthesize'''
    if state['mode'] == 'rag': return "synthesize"
    return "plan"

# Workflow LangGraph 
workflow = StateGraph(AgentState)
workflow.add_node("router", node_router)
workflow.add_node("retrieve", node_retrieve)
workflow.add_node("plan", node_plan)
workflow.add_node("generate_sql", node_generate_sql)
workflow.add_node("execute_sql", node_execute_sql)
workflow.add_node("synthesize", node_synthesize)
workflow.add_node("update_retry", lambda x: {"retry_count": x.get("retry_count", 0) + 1})
workflow.add_node("update_retry_synth", lambda x: {"retry_count": x.get("retry_count", 0) + 1})

workflow.set_entry_point("router")

workflow.add_edge("router", "retrieve")
workflow.add_conditional_edges("retrieve", route_check, {"synthesize": "synthesize", "plan": "plan"})
workflow.add_edge("plan", "generate_sql")
workflow.add_edge("generate_sql", "execute_sql")
workflow.add_conditional_edges(
    "execute_sql", 
    repair_check_sql, 
    {"retry_sql": "update_retry", "synthesize": "synthesize"}
)
workflow.add_edge("update_retry", "generate_sql")

workflow.add_conditional_edges(
    "synthesize",
    repair_check_synth,
    {"retry_synth": "update_retry_synth", "end": END}
)
workflow.add_edge("update_retry_synth", "synthesize")

app = workflow.compile()