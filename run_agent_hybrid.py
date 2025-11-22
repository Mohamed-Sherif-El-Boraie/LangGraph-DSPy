import click
import json
import dspy
from rich.console import Console
from agent.graph_hybrid import app
from agent.rag.retrieval import BM25RetrieverRM, load_docs_from_dir


console = Console()

@click.command()
@click.option('--batch', default='sample_questions_hybrid_eval.jsonl', help='Input JSONL file')
@click.option('--out', default='outputs_hybrid.jsonl', help='Output JSONL file')
def main(batch, out):
    
    # Load Docs &  Custom retreival model
    docs_map = load_docs_from_dir("docs")
    retriever_tool = BM25RetrieverRM(docs_map, k=4)
    
    # Configure DSPy Global Settings
    lm = dspy.LM(model='ollama_chat/phi3.5:3.8b-mini-instruct-q4_K_M', max_tokens=2000,
                 num_retries=2, temperature=0.7,
                 cache=False)
    dspy.configure(lm=lm, rm=retriever_tool)
    
    with open(batch, 'r') as f:
        lines = f.readlines()

    with open(out, 'w') as f_out:
        for line in lines:
            item = json.loads(line)
            q_id = item['id']
            question = item['question']
            fmt = item.get('format_hint', 'str')
            
            console.rule(f"[bold blue]Processing: {q_id}[/]")
            console.print(f"Q: {question}")
            
            inputs = {
                "question": question,
                "format_hint": fmt,
                "retry_count": 0,
                "mode": "",
                "sql_error": None
            }

            try:
                # Invoke LangGraph
                final_state = app.invoke(inputs)
                
                retry_count = final_state.get("retry_count", 0)
                sql_error = final_state.get("sql_error")
                sql_result = final_state.get("sql_result", [])
                retrieval_score = final_state.get("retrieval_score", 0.0)
                mode = final_state.get("mode", "rag")

                # Check for empty rows
                has_rows = True
                if isinstance(sql_result, list) and len(sql_result) == 0:
                    has_rows = False
                # Base Confidence
                confidence = 1.0
                # Penalty: No Docs Found 
                if mode in ["rag", "hybrid"] and retrieval_score < 0.1:
                    confidence -= 0.5
                # Penalty: Empty SQL Results 
                if mode in ["sql", "hybrid"] and not has_rows and not sql_error:
                    confidence -= 0.3
                # Penalty: Repairs (Down-weight 20% per retry)
                confidence -= (0.2 * retry_count)
                # Penalty: Hard SQL Failure
                if sql_error:
                    confidence = 0.0
                confidence = max(0.0, min(1.0, confidence))


                output = {
                    "id": q_id,
                    "final_answer": final_state.get("final_answer"),
                    "sql": final_state.get("sql_query", ""),
                    "confidence": round(confidence, 2), 
                    "explanation": final_state.get("explanation", ""),
                    "citations": final_state.get("citations", [])
                }
                
                f_out.write(json.dumps(output) + "\n")
                f_out.flush()
                
                console.print(f"[green]Answer:[/green] {output['final_answer']}")
                console.print(f"[yellow]SQL:[/yellow] {output['sql']}")
            except Exception as e:
                console.print(f"[bold red]CRITICAL ERROR on {q_id}: {str(e)}[/bold red]")
    
                output = {
                    "id": q_id,
                    "final_answer": "ERROR_DURING_PROCESSING",
                    "sql": "",
                    "confidence": 0.0,
                    "explanation": f"Agent crashed: {str(e)}",
                    "citations": []
                }

                f_out.write(json.dumps(output) + "\n")
                f_out.flush()

if __name__ == '__main__':
    main()