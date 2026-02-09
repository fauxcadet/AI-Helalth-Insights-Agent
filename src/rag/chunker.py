def chunk_text(text: str, chunk_size=600, overlap=100):
    """
    Splits text into overlapping chunks
    """
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks
