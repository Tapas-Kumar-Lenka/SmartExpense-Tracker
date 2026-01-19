from sentence_transformers import SentenceTransformer, util
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from services.expense_service import get_expenses
from config.config import HF_MODEL

# Retriever: lightweight embeddings
retriever = SentenceTransformer("all-MiniLM-L6-v2")

reader_model = AutoModelForCausalLM.from_pretrained(HF_MODEL)

reader_tokenizer = AutoTokenizer.from_pretrained(HF_MODEL)
reader = pipeline("text-generation", model=reader_model, tokenizer=reader_tokenizer,
                  max_new_tokens=150, do_sample=True, temperature=0.7)

def get_context(user_query, top_k=3):
    expenses = get_expenses()
    contexts = [f"{e['date']} - {e['category']}: {e['amount']} ({e['description']})" for e in expenses]
    embeddings = retriever.encode(contexts, convert_to_tensor=True)
    query_emb = retriever.encode(user_query, convert_to_tensor=True)
    cos_scores = util.cos_sim(query_emb, embeddings)[0]
    top_indices = torch.topk(cos_scores, k=min(top_k, len(contexts))).indices
    return "\n".join([contexts[int(i)] for i in top_indices])

def get_rag_response(user_query):
    ctx = get_context(user_query)
    prompt = f"Use the following expense records to answer the user's question:\n{ctx}\n\nUser asked: {user_query}\nAnswer naturally:"
    response = reader(prompt)
    return response[0]["generated_text"].strip()
