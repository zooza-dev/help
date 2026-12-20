# Field names the app no longer has

1 label(s) in `content/` are written in backticks — our convention for a
field name — and do not appear in the app's or the widgets' current English strings.

A miss is a question, not a verdict. The usual innocent explanations are example
data, a label built at runtime from parts, and a screen belonging to somebody else's
product. What it catches when it is right is the expensive case: a control we tell
people to look for under a name it no longer has.

164 backticked string(s) were skipped as not being Zooza field names,
14 of them because somebody has already judged them fine - the reasons
are in `scripts/ui-labels-allow.yml`, and deleting an entry re-opens the question.

### `content/guides/bulk-network-transfer.md` — 1

- `Label: value`  ×2
  - no close match; check the screen by hand

