import os
import re
import dspy
from rank_bm25 import BM25Okapi
from typing import List, Union, Optional

import nltk
# nltk.download('punkt_tab')

class BM25RetrieverRM(dspy.Retrieve):
    """
    DSPy Retrieval Model that uses local BM25 with NLTK tokenization.
    """
    def __init__(self, docs_dict: dict, k: int = 4):
        self.docs_dict = docs_dict
        self.docs_ids = list(docs_dict.keys())
        self.docs_list = list(docs_dict.values())
        self.k = k
        
        # Tokenize the corpus using NLTK
        tokenized_corpus = [nltk.word_tokenize(doc.lower()) for doc in self.docs_list]
        
        # Build the Index
        self.bm25 = BM25Okapi(tokenized_corpus)
        
        super().__init__(k=k)

    def forward(self, query_or_queries: Union[str, List[str]], k: Optional[int] = None) -> dspy.Prediction:
        """
        Search and return dspy.Prediction containing dspy.Example objects.
        """
        # Handle single query or list of queries
        query = query_or_queries[0] if isinstance(query_or_queries, list) else query_or_queries
        k = k if k else self.k
        
        # Tokenize the Query with NLTK
        tokenized_query = nltk.word_tokenize(query.lower())
        
        # Get Scores
        scores = self.bm25.get_scores(tokenized_query)
        
        # Rank Results 
        top_n_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        
        passages = []
        for i in top_n_indices:
            doc_id = self.docs_ids[i]
            content = self.docs_list[i]
            
            # Create the text with citation ID
            formatted_passage = f"[Source ID: {doc_id}]\n{content}"
            passages.append(dspy.Example(long_text=formatted_passage, score=scores[i]))
        return passages

        

def load_docs_from_dir(docs_dir: str = "docs") -> dict:
    """Helper to read MD files and split into chunks for the RM."""
    docs_map = {}
    if not os.path.exists(docs_dir):
        return docs_map

    for filename in os.listdir(docs_dir):
        if not filename.endswith(".md"):
            continue
        
        path = os.path.join(docs_dir, filename)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        chunk_id = f"{filename}::full"
        docs_map[chunk_id] = content.strip()
            
    return docs_map
