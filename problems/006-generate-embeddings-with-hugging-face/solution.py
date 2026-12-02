import numpy as np
import torch



def embed(sentences, tokenizer, model):
    """Return normalized sentence embeddings, shape (n, d), as a NumPy array."""
    batch = tokenizer(
        sentences, padding=True, truncation=True, return_tensors="pt"
    )

    with torch.no_grad():
        token_vectors = model(**batch).last_hidden_state

    mask = batch["attention_mask"].unsqueeze(-1)
    vector_sums = (token_vectors * mask).sum(dim=1)
    token_counts = mask.sum(dim=1).clamp(min=1e-9)
    pooled = vector_sums / token_counts

    normalized = torch.nn.functional.normalize(pooled, p=2, dim=1)
    return normalized.cpu().numpy()

