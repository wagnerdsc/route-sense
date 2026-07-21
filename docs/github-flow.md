# GitHub Flow for RouteSense

RouteSense uses **GitHub Flow**: short-lived branches, pull requests into `main`, and a always-stable default branch.

---

## Principles

1. **`main` is protected (conceptually)** — only merge reviewed, green PRs. Never develop directly on `main`.
2. **Branch per change** — phases, features, fixes, docs, and chores each get their own branch.
3. **PR required** — every change reaches `main` through a Pull Request.
4. **Review before merge** — present a summary; do not auto-merge without explicit approval.
5. **No force push** — especially not to `main`. Do not rewrite published history on shared branches.
6. **Validate before push** — run available tests/linters/builds for touched areas; review `git status` and `git diff`.
7. **Secrets stay local** — never commit credentials, `.env`, keys, or Terraform state.

---

## Starting work

```bash
git checkout main
git pull origin main
git checkout -b <prefix>/<description>
```

### Branch naming

| Pattern | Example |
|---------|---------|
| `phase/<nn>-<descricao>` | `phase/01-data-platform` |
| `feature/<descricao>` | `feature/synthetic-sales-generator` |
| `fix/<descricao>` | `fix/bigquery-partition-filter` |
| `docs/<descricao>` | `docs/update-architecture` |
| `refactor/<descricao>` | `refactor/api-repository-layer` |
| `test/<descricao>` | `test/generator-determinism` |
| `chore/<descricao>` | `chore/foundation-governance` |
| `ci/<descricao>` | `ci/add-generator-job` |

Large phases may spawn smaller `feature/*` branches merged into the phase branch (or stacked PRs) before the phase PR into `main`.

---

## During development

1. Keep commits **small and cohesive** (Conventional Commits — see [CONTRIBUTING.md](../CONTRIBUTING.md)).
2. Do **not** mix unrelated concerns in one commit when they can be split.
3. Prefer `git add <paths>` over blind `git add .`.
4. Before each commit: review status/diff, check for secrets, ensure the tree stays consistent.
5. Before each push: re-run applicable validations.

```bash
git push -u origin <branch-name>
```

---

## Ending a phase

1. Run all available tests, linters, and builds for the phase.
2. Update README / roadmap / docs as needed.
3. Push the phase branch.
4. Open a Pull Request using `.github/pull_request_template.md`.
5. Share: change summary, commit list, risks, and follow-ups.
6. **Wait for authorization** before merging into `main`.

### Phase readiness checklist

- [ ] Acceptance criteria met
- [ ] CI green on the PR
- [ ] Documentation updated
- [ ] `.env.example` updated if new variables exist
- [ ] No secrets in the diff
- [ ] Follow-up items listed for later phases

---

## Pull request expectations

PRs should explain **why** as well as **what**. Required sections are defined in the PR template:

Summary · Changes · Architecture · Validation · Screenshots · Risks · Follow-up · Checklist

---

## What not to do

- Commit or push to `main` directly
- `git push --force` to `main` or shared phase branches
- Amend/rebase commits already pushed to shared branches without agreement
- Merge without presenting the change summary
- Version secrets, state files, or real `*.tfvars`
