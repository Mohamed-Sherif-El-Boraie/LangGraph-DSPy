import dspy
import sqlite3
from dspy.teleprompt import BootstrapFewShotWithRandomSearch
from pathlib import Path
from rich.console import Console
from rich.table import Table
from agent.dspy_signatures import SQLGenerator
from agent.nl2sql_training_data import NL2SQL_TRAIN_EXAMPLES
from agent.tools.sqlite_tool import SQLiteTool

console = Console()
DB_PATH = "data/northwind.sqlite"

def sql_executes_ok(query: str, db_path: str) -> bool:
    """Returns True if SQL executes without error, False otherwise."""
    if not query or not query.strip(): return False
    clean_query = query.replace("```sql", "").replace("```", "").strip()
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute(clean_query)
        cur.fetchall() 
        conn.close()
        return True
    except Exception:
        return False

def evaluate_model(model, dataset, metric, title="Evaluation"):
    """Helper function to print detailed SQL predictions."""
    console.rule(f"[bold blue]{title}[/]")
    
    correct = 0
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Question", width=30)
    table.add_column("Generated SQL", style="dim")
    table.add_column("Status", justify="center")

    for ex in dataset:
        pred = model(
            question=ex.question, 
            db_schema=ex.db_schema, 
            plan=ex.plan, 
            previous_error=ex.previous_error
        )
        
        is_valid = metric(ex, pred)
        raw_sql = getattr(pred, "sql_query", "NO_OUTPUT")
        
        display_sql = raw_sql

        if is_valid:
            correct += 1
            status_str = "[green]✅ VALID[/green]"
        else:
            status_str = "[red]❌ ERROR[/red]"

        table.add_row(ex.question, display_sql, status_str)

    console.print(table)
    score = (correct / len(dataset)) * 100 if dataset else 0
    console.print(f"\n[bold]Valid SQL Rate: {score:.2f}%[/bold]\n")
    return score

def main():
    # Configure LLM
    lm = dspy.LM(model='ollama/phi3.5:3.8b-mini-instruct-q4_K_M', 
                 api_base="http://localhost:11434", max_tokens=1000)
    dspy.configure(lm=lm)
    
    # Split Data
    split_idx = int(len(NL2SQL_TRAIN_EXAMPLES) * 0.7)
    trainset = NL2SQL_TRAIN_EXAMPLES[:split_idx]
    valset = NL2SQL_TRAIN_EXAMPLES[split_idx:]

    print(f"Training on {len(trainset)} examples, Validating on {len(valset)} examples.")

    # Metric
    def nl2sql_metric(gold, pred, trace=None):
        sql = getattr(pred, "sql_query", "")
        return sql_executes_ok(sql, DB_PATH)

    # Evaluate BEFORE
    base_module = SQLGenerator()
    evaluate_model(base_module, valset, nl2sql_metric, title="Evaluating Base SQL Gen (Before)")
    Path("data/results/randomsearch_nl2sql").mkdir(parents=True, exist_ok=True)
    base_out_path = Path("data/results/randomsearch_nl2sql/before_optimized.json")
    base_module.save(str(base_out_path))
    print(f"Saved base module to {base_out_path}")

    # Optimize with Random Search
    print("Optimizing NL2SQL (Random Search)")
    
    teleprompter = BootstrapFewShotWithRandomSearch(
        metric=nl2sql_metric, 
        max_bootstrapped_demos=3,    
        max_labeled_demos=3,        
        num_candidate_programs=5,    #  5 different prompt variations               
    )
    

    try:
        optimized_module = teleprompter.compile(SQLGenerator(), trainset=trainset, valset=valset)
        
        # Evaluate AFTER
        evaluate_model(optimized_module, valset, nl2sql_metric, title="Evaluating Optimized SQL Gen (After)")

        # Save
        out_path = Path("data/results/randomsearch_nl2sql/optimized.json")
        optimized_module.save(str(out_path))
        print(f"✅ Saved optimized SQL module to {out_path}")
        
    except Exception as e:
        console.print(f"[red]Optimization failed: {e}[/red]")
        console.print("[yellow]Tip: Ensure your trainset has at least a few examples the base model can get right![/yellow]")

if __name__ == "__main__":
    main()