import dspy
import json
from dspy.teleprompt import BootstrapFewShotWithRandomSearch
from pathlib import Path
from rich.console import Console
from rich.table import Table
from agent.dspy_signatures import Synthesizer
from agent.synthesizer_training_data import SYNTHESIZER_TRAIN_EXAMPLES

console = Console()

def evaluate_model(model, dataset, metric, title="Evaluation"):
    console.rule(f"[bold blue]{title}[/]")
    correct = 0
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Question", width=60)
    table.add_column("Format", width=20)
    table.add_column("Pred", style="dim", width=20)
    table.add_column("True Label", style="dim", width=20)
    table.add_column("Status", justify="center")

    for ex in dataset:
        try:
            pred = model(
                question=ex.question, 
                sql_query=ex.sql_query, 
                sql_result=ex.sql_result, 
                context=ex.context,
                format_hint=ex.format_hint
            )
            
            score = metric(ex, pred)
            p_ans = str(getattr(pred, "final_answer", ""))
            g_ans = str(ex.final_answer)

            if score:
                correct += 1
                status = "[green]✅[/green]"
            else:
                status = "[red]❌[/red]"

            table.add_row(ex.question, ex.format_hint, p_ans, g_ans, status)
        except:
            table.add_row(ex.question, "ERROR", "N/A", "[red]CRASH[/red]")

    console.print(table)
    acc = (correct / len(dataset)) * 100 if dataset else 0
    console.print(f"\n[bold]Accuracy: {acc:.2f}%[/bold]\n")
    return acc

def main():
    # Configure LLM
    lm = dspy.LM(model='ollama/phi3.5:3.8b-mini-instruct-q4_K_M', 
                 api_base="http://localhost:11434", 
                 max_tokens=1000,
                 temperature=0.7,
                 cache=False) 
    
    dspy.configure(lm=lm)

    split_idx = int(len(SYNTHESIZER_TRAIN_EXAMPLES) * 0.7)
    trainset = SYNTHESIZER_TRAIN_EXAMPLES[:split_idx]
    valset = SYNTHESIZER_TRAIN_EXAMPLES[split_idx:]
    print(f"Training: {len(trainset)} , validating: {len(valset)}")

    def validate_format_and_answer(gold, pred, trace=None):
        """
        Validates format and answer
        """
        # Get Inputs
        p_val = getattr(pred, "final_answer", "")
        g_val = gold.final_answer
        hint = gold.format_hint
        
        p_str = str(p_val).strip()
        g_str = str(g_val).strip()

        # Format Validity
        try:
            if hint == 'int':
                # int
                if not p_str.lstrip('-').isdigit(): return False
                return p_str == g_str

            elif hint == 'float':
                # float
                return p_str == g_str

            elif 'list' in hint or '{' in hint or hint == 'json':
                # json/list valid
                if "'" in p_str and '"' not in p_str:
                    p_str = p_str.replace("'", '"')
                p_obj = json.loads(p_str)
                g_obj = json.loads(g_str)
                return p_obj == g_obj

            else:           
                # normalize
                clean_p = p_str.lower().replace('"', '').replace("'", "").strip()
                clean_g = g_str.lower().replace('"', '').replace("'", "").strip()
                
                # exact match
                if clean_p == clean_g:
                    return True
                # for RAG
                if clean_g in clean_p:
                    return True
                
        except Exception:

            return False
    # Measure BEFORE
    base_module = Synthesizer()
    evaluate_model(base_module, valset, validate_format_and_answer, title="Base (Before)")
    Path("data/results/random_search/synthesizer").mkdir(parents=True, exist_ok=True)
    base_out_path = Path("data/results/random_search/synthesizer/before_optimized.json")
    base_module.save(str(base_out_path))
    print(f"Saved base module to {base_out_path}")

    # Optimize with Random Search
    print("Optimizing Synthesizer (Random Search - STRICT)")
    
    teleprompter = BootstrapFewShotWithRandomSearch(
        metric=validate_format_and_answer, 
        max_bootstrapped_demos=4,    
        max_labeled_demos=4,       
        num_candidate_programs=5,            
    )
    
    try:
        optimized_module = teleprompter.compile(Synthesizer(), trainset=trainset, valset=valset)
        
        # Measure AFTER
        print("\nFinal Evaluation")
        evaluate_model(optimized_module, valset, validate_format_and_answer, title="Optimized (After)")

        # Save 
        out_path = Path("data/results/random_search/synthesizer/optimized.json")
        optimized_module.save(str(out_path))
        print(f"Saved optimized Synthesizer to {out_path}")
        
    except Exception as e:
        console.print(f"[red]Optimization failed: {e}[/red]")

if __name__ == "__main__":
    main()