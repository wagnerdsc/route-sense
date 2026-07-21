# Contributing to RouteSense

Thank you for your interest in RouteSense. This is primarily a **portfolio / learning** repository maintained with GitHub Flow. The product name is **RouteSense**; the GitHub repository is [`wagnerdsc/route-sense`](https://github.com/wagnerdsc/route-sense).

Detailed branching rules: [docs/github-flow.md](docs/github-flow.md).  
Coding conventions: [docs/coding-standards.md](docs/coding-standards.md).  
Architecture decisions: [architecture/decisions/](architecture/decisions/).

---

## Ground rules

1. **`main` stays stable** — treat it as always publishable. Do not develop on `main`.
2. **One concern per PR** — prefer small, reviewable changes.
3. **No force push** to `main` (or shared branches). Do not rewrite `main` history.
4. **No secrets** — never commit `.env`, keys, service-account JSON, or real `*.tfvars`.
5. **Validate before push** — run the checks that exist for the area you touched.
6. **No automatic merge** — open a PR, summarize changes, and wait for explicit approval before merge.

---

## How to work

```bash
git checkout main
git pull origin main
git checkout -b phase/01-data-platform   # or feature/…, fix/…, docs/…, chore/…
```

Implement incrementally with [Conventional Commits](#conventional-commits), push the branch, and open a Pull Request into `main`.

### Branch prefixes

| Prefix | Use |
|--------|-----|
| `phase/<nn>-<slug>` | Full delivery phase |
| `feature/<slug>` | Slice inside a phase |
| `fix/<slug>` | Bug fix |
| `docs/<slug>` | Documentation only |
| `refactor/<slug>` | Behavior-preserving restructure |
| `test/<slug>` | Tests only |
| `chore/<slug>` | Tooling / governance / maintenance |
| `ci/<slug>` | CI workflow changes |

---

## Conventional Commits

```
<type>(optional-scope): <imperative summary>
```

Allowed types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`, `build`, `perf`, `style`.

Examples:

- `feat(generator): add synthetic vehicle event generator`
- `docs(architecture): document data ingestion flow`
- `chore(github): add pull request template`

Avoid vague subjects (`update`, `changes`, `final`).

---

## Pull requests

Use the repository PR template. Every phase-ending PR should include Summary, Changes, Architecture, Validation, Risks, Follow-up, and Checklist.

Do **not** merge your own PR without maintainer authorization when collaborating under these rules.

---

## Secrets and security

- Copy `.env.example` → `.env` locally; never commit `.env`.
- Keep GCP keys and Terraform state out of Git (see `.gitignore`).
- Before push, scan your diff for tokens, passwords, and private URLs.

---

## Phase completion criteria

A phase is ready for PR review when:

- [ ] Scoped acceptance criteria are met
- [ ] Applicable tests / typechecks / builds pass
- [ ] Documentation and roadmap status are updated
- [ ] No secrets are present in the diff
- [ ] PR body is complete and follow-ups are listed
