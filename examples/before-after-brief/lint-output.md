# Lint output: `bad-brief.md`

```
$ python scripts/brief_lint.py examples/before-after-brief/bad-brief.md

Brief Score: 0/100

Missing / weak:
  - Single customer pain (15 pts)
  - Creator clarity (talking points) (10 pts)
  - Product proof (product moment) (10 pts)
  - Hook quality (example hooks present) (10 pts)
  - Visual direction (10 pts)
  - Creator freedom (10 pts)
  - CTA clarity (10 pts)
  - Compliance risks (do-not-say list) (10 pts)
  - Deliverables clarity (count/format/deadline) (10 pts)
  - Performance testability (hooks/angles enumerated) (5 pts)
```

This brief has 8 talking points and no single customer pain, no hooks, no do-not-say list, and no deadline — every box `creator-brief.md` expects is empty.

# Lint output: `improved-brief.md`

```
$ python scripts/brief_lint.py examples/before-after-brief/improved-brief.md

Brief Score: 100/100

All rubric criteria satisfied.
```

Same product, same offer — rewritten around one customer pain ("students never turn lecture recordings into usable study materials"), one product moment, three hooks, a do-not-say list, and clear deliverables/rights/approval terms.
