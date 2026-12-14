def main(documents: list) -> dict:
    docs = [d.strip() for d in documents if isinstance(d, str) and d.strip()]
    return {'context': '\n\n---\n\n'.join(docs), 'loaded_count': len(docs)}
