import re

def main(results: list, base_url: str) -> dict:
    # Preserve ranking order; use the original wiki IDs, not Dify segment IDs.
    ids = []
    seen = set()
    for item in results:
        if not isinstance(item, dict):
            continue
        content = item.get('content') or ''
        for wiki_id in re.findall(r'^\s*Wiki\s*编号\s*[：:]\s*([A-Za-z0-9_]+)\s*$', content, flags=re.M):
            if wiki_id not in seen:
                seen.add(wiki_id)
                ids.append(wiki_id)
    base = base_url.strip().rstrip('/')
    return {'wiki_ids': ids, 'urls': [f'{base}/wiki/{i}.md' for i in ids], 'matched_count': len(ids)}
