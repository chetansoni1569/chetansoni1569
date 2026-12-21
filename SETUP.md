# GitHub Profile Setup Guide (`chetansoni1569/chetansoni1569`)

This repository contains the complete animated GitHub profile README, custom pixel-art GIF assets, and automated GitHub Actions workflows for **Chetan Kumar Verma** (`@chetansoni1569`).

## 1. Publish as Your GitHub Profile Repository

A GitHub profile README appears on `https://github.com/chetansoni1569` when hosted in a public repository named `chetansoni1569/chetansoni1569` with `README.md` at the root of the `main` branch.

From inside this directory:

```bash
gh repo create chetansoni1569/chetansoni1569 --public --source=. --remote=origin --push
```

## 2. Enable & Verify GitHub Actions

Three workflows are configured under `.github/workflows/`:

1. **`3d-contrib.yml`** — Generates the 3D contribution calendar (`profile-3d-contrib/profile-night-rainbow.svg`) daily at `00:00 UTC` and on push/manual dispatch.
2. **`snake.yml`** — Generates the light & dark contribution snake SVGs (`output/github-contribution-grid-snake.svg` and `output/github-contribution-grid-snake-dark.svg`) daily at `00:00 UTC` and on push/manual dispatch.
3. **`metrics.yml`** — Generates `generated/github-metrics.svg` via `lowlighter/metrics` daily at `00:00 UTC` and on push/manual dispatch.

### Repository Permissions

Ensure GitHub Actions has write permission so workflows can commit generated SVGs back to `main`:

- **Settings → Actions → General → Workflow permissions → Read and write permissions** (also explicitly declared via `permissions: contents: write` in each workflow).

### Optional `METRICS_TOKEN` Secret (for richer `metrics.yml` data)

`metrics.yml` automatically falls back to `${{ secrets.GITHUB_TOKEN }}` so it works immediately without extra setup. To include private-repo contribution counts or extended GraphQL metrics in `generated/github-metrics.svg`:

1. Create a classic Personal Access Token (`repo`, `read:user`) at **GitHub Settings → Developer settings → Personal access tokens**.
2. Add it as a repository secret named `METRICS_TOKEN` in `chetansoni1569/chetansoni1569`.

### Trigger Workflows Immediately (Optional)

Workflows run automatically on push to `main`. You can also trigger them manually:

```bash
gh workflow run 3d-contrib.yml -R chetansoni1569/chetansoni1569
gh workflow run snake.yml -R chetansoni1569/chetansoni1569
gh workflow run metrics.yml -R chetansoni1569/chetansoni1569
```

## 3. Regenerating Custom GIF Assets

To tweak colors, text, or frame timings in the four pixel-art GIFs (`assets/hero-workspace.gif`, `assets/dev-mascot.gif`, `assets/tech-stack.gif`, `assets/footer-banner.gif`), edit `scripts/generate_gifs.py` and run:

```bash
python3 scripts/generate_gifs.py
```
