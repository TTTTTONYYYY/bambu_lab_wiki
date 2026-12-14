def main(body: str, status_code: int) -> dict:
    if status_code == 200 and isinstance(body, str) and body.strip() and body.lstrip().startswith('# '):
        return {'markdown': body}
    return {'markdown': ''}
