# Operational Briefs and Handoffs

`cogsecskills brief` composes the library's existing deterministic discovery
surfaces into one request-scoped starting point:

1. `route` candidates for the free-text need,
2. `playbooks` matches with their ordered steps, and
3. next-step handoff edges derived from adjacent skills in playbooks.

It does not call a live model or harness, and it does not establish that an
authored sequence or handoff improves field outcomes.

## Command

```bash
cogsecskills brief "rule out competing explanations" \
  --limit 2 --playbook-limit 1
```

| Argument / flag | Meaning |
| --- | --- |
| `query` | Free-text need; quote multi-word queries. |
| `--limit N` | Maximum route candidates to include. Default `3`. |
| `--playbook-limit N` | Maximum matching playbooks to include. Default `2`. |
| `--group G` | Restrict route and playbook candidates to one taxonomy group. |
| `--format text` | Human-readable route, playbook, and handoff sections (default). |
| `--format json` | Structured `query`, `group`, `seeds`, `playbooks`, `handoffs`, and `counts`. |

Text mode exits `1` when neither a route candidate nor a playbook matches. JSON
mode emits empty lists and exits `0` for automation.

## Handoff graph

Every rendered `SKILL.md` has a generated `## Handoffs` section when the skill
has at least one outgoing playbook edge. An edge is an adjacent pair of
different skills inside one playbook; each playbook contributes at most one
count per directed edge. The current closed-book registry produces:

- **232** directed handoff edges;
- **147** skills with at least one outgoing handoff target; and
- **42** cross-group handoff edges.

For one skill, use the reverse lookup directly:

```bash
cogsecskills playbooks --skill osint_integrity.claim_provenance_verification
```

The reverse lookup reports the playbooks that include a skill. Handoffs report
what typically follows a skill inside those playbooks. Both are navigation aids
based on authored sequences, not dependency declarations or empirical
recommendation scores.

## Inspect one sequence

```bash
cogsecskills playbooks --id verify_viral_claim
cogsecskills playbooks --coverage
```

The generated quality dashboard also reports the handoff graph totals and the
top handoff edges. See [`playbooks.md`](playbooks.md) and
[`cli.md`](cli.md#brief--compose-route-candidates-playbooks-and-handoffs).
