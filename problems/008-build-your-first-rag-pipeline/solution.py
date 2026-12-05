def answer(question, documents, model, k=3):
    """Chunk, retrieve, build context, and ask the model."""
    chunks = []
    for text in documents:
        chunks.extend(chunk_document(text, 40, 10))

    context = ""
    if chunks:
        vectors = embed(chunks)
        query = embed([question])[0]
        scores = vectors @ query

        ranked_indices = sorted(
            range(len(chunks)),
            key=lambda i: (-scores[i], i),
        )
        top_chunks = [chunks[i] for i in ranked_indices[:k]]
        context = "\n\n".join(top_chunks)

    prompt = (
        "Use the context below to answer the question.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )
    return model.ask(prompt)
