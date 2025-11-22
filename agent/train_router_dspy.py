import os
import dspy
from dspy.teleprompt import BootstrapFewShotWithRandomSearch
from pathlib import Path
from rich.console import Console
from rich.table import Table
from agent.dspy_signatures import Router
from agent.router_training_data import ROUTER_TRAIN_EXAMPLES

console = Console()

def evaluate_model(model, dataset, metric, title="Evaluation"):
    console.rule(f"[bold blue]{title}[/]")
    correct = 0
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Question", width=40)
    table.add_column("Prediction", justify="center")
    table.add_column("True Label", justify="center")
    table.add_column("Result", justify="center")

    for ex in dataset:
        pred = model(question=ex.question)
        is_correct = metric(ex, pred)
        if is_correct:
            correct += 1
            result_str = "[green]✅ PASS[/green]"
            pred_str = f"[green]{pred.classification}[/green]"
        else:
            result_str = "[red]❌ FAIL[/red]"
            pred_str = f"[red]{pred.classification}[/red]"

        table.add_row(ex.question, pred_str, ex.classification, result_str)

    console.print(table)
    score = (correct / len(dataset)) * 100 if dataset else 0
    console.print(f"\n[bold]Accuracy: {score:.2f}%[/bold]\n")
    return score

def main():
    lm = dspy.LM(model='ollama/phi3.5:3.8b-mini-instruct-q4_K_M', 
                 api_base="http://localhost:11434", max_tokens=500, cache=False)
    dspy.configure(lm=lm)
    

    split_idx = int(len(ROUTER_TRAIN_EXAMPLES) * 0.6)
    trainset = ROUTER_TRAIN_EXAMPLES[:split_idx]
    valset = ROUTER_TRAIN_EXAMPLES[split_idx:]
    print(len(trainset), len(valset))
    
    def router_metric(gold, pred, trace=None):
        return gold.classification.lower().strip() == pred.classification.lower().strip()

    base_router = Router()
    evaluate_model(base_router, valset, router_metric, title="Evaluating Base Router (Before)")
    os.makedirs("data/results/randomsearch_router", exist_ok=True)
    base_out_path = Path("data/results/randomsearch_router/before_optimized.json")
    base_router.save(str(base_out_path))
    print(f"Saved base router to {base_out_path}")

    print("Optimizing Router (Random Search)")
    
    teleprompter = BootstrapFewShotWithRandomSearch(
        metric=router_metric, 
        max_bootstrapped_demos=6,    
        max_labeled_demos=6,         
        num_candidate_programs=5,                   
    )
    
    optimized_router = teleprompter.compile(Router(), trainset=trainset, valset=valset)

    evaluate_model(optimized_router, valset, router_metric, title="Evaluating Optimized Router (After)")

    Path("data/results/randomsearch_router").mkdir(parents=True, exist_ok=True)
    out_path = Path("data/results/randomsearch_router/optimized.json")
    optimized_router.save(str(out_path))
    print(f"Saved optimized router to {out_path}")

if __name__ == "__main__":
    main()