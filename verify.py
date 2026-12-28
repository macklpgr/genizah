"""Mack Grenfell and Wilhelm Klopp. Check a release with the Python standard library."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlparse

base = Path(__file__).resolve().parent
data = json.loads((base / 'register.json').read_text(encoding='utf-8'))
with (base / 'register.csv').open(encoding='utf-8', newline='') as f:
    assert list(csv.DictReader(f)) == data['rows']

graph = {}
ids = set()
edges = set()
for entry in data['rows']:
    assert entry['creators'] == data['creators']
    assert entry['id'] not in ids
    ids.add(entry['id'])
    a, b = entry['recordA'], entry['recordB']
    assert a != b and (min(a, b), max(a, b)) not in edges
    edges.add((min(a, b), max(a, b)))
    for side in ['A', 'B']:
        assert re.fullmatch('[0-9]{18}', entry['record' + side])
        link = urlparse(entry['url' + side])
        assert link.scheme == 'https' and link.netloc in {
            'geniza.princeton.edu', 'cudl.lib.cam.ac.uk', 'www.nli.org.il'}
    graph.setdefault(a, set()).add(b)
    graph.setdefault(b, set()).add(a)

assert ids.isdisjoint(w['id'] for w in data.get('withdrawn', []))
left = set(graph)
groups = 0
while left:
    groups += 1
    queue = [left.pop()]
    while queue:
        more = graph[queue.pop()] & left
        queue.extend(more)
        left.difference_update(more)

assert (len(graph), groups, len(graph) - groups) == (data['records'], data['groups'], data['links'])
print(f'{len(edges)} pairs, {len(graph)} records, {groups} groups, {len(graph)-groups} forest edges')
test = json.loads((base / 'blind-test.json').read_text(encoding='utf-8'))
pos = test['recorded_physical_joins']
neg = test['constructed_alternatives']
assert sum(pos.values()) == sum(neg.values()) == 300
n = pos['accepted'] + neg['accepted']
p = pos['accepted'] / n
z = 1.95996398454
den = 1 + z**2/n
mid = (p + z**2/(2*n))/den
half = z * ((p*(1-p)+z**2/(4*n))/n)**0.5/den
print(f'Precision {p:.1%}, Wilson 95% interval {mid-half:.1%} to {mid+half:.1%}')
print(f'Recall {pos["accepted"]/300:.1%}, acceptance {n/600:.1%}, abstentions {pos["abstained"]+neg["abstained"]}')
