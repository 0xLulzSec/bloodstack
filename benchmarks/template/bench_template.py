import time
from jinja2 import Environment, DictLoader, select_autoescape

BASE = '<html><head><title>{% block title %}Default{% endblock %}</title></head><body><nav>{{ site | upper }}</nav>{% block content %}{% endblock %}<footer>{{ users | length }} users</footer></body></html>'
PAGE = '{% extends "base" %}{% block title %}{{ title }}{% endblock %}{% block content %}<h1>{{ title | upper }}</h1><ul>{% for u in users %}<li>{{ loop.index }}. {{ u.name }} - {{ u.role }}{% if u.admin %} (admin){% endif %} [{{ u.score }}]</li>{% endfor %}</ul>{% endblock %}'

ctx = {
    "site": "bloodstack",
    "title": "Team & Roles",
    "users": [
        {"name": f"User {i} <tag> & Co",
         "role": "editor" if i % 3 == 0 else "viewer",
         "admin": i % 10 == 0,
         "score": 100 - i}
        for i in range(50)
    ],
}

def fnv(s: str) -> int:
    h = 0
    for b in s.encode():
        h = (h * 31 + b) % 1000000007
    return h

env = Environment(loader=DictLoader({"base": BASE, "page": PAGE}), autoescape=True)
tpl = env.get_template("page")
sample = tpl.render(ctx)
print(f"sample_len={len(sample.encode())} sample_fnv={fnv(sample)}")
print(f"sample={sample}")

for _ in range(200):
    tpl.render(ctx)
n = 3000
total = 0
t0 = time.perf_counter_ns()
for _ in range(n):
    total += len(tpl.render(ctx))
t1 = time.perf_counter_ns()
print(f"cached_ns_per_render={(t1-t0)//n} total_len={total}")

env2 = Environment(loader=DictLoader({"base": BASE}), autoescape=True)
for _ in range(50):
    env2.from_string(PAGE).render(ctx)
n2 = 1000
total2 = 0
t2 = time.perf_counter_ns()
for _ in range(n2):
    total2 += len(env2.from_string(PAGE).render(ctx))
t3 = time.perf_counter_ns()
print(f"fresh_ns_per_render={(t3-t2)//n2} total_len={total2}")
