def generate_chunks(start, end, chunk_size):
    for i in range(start, end, chunk_size):
        yield i, min(i + chunk_size - 1, end)
