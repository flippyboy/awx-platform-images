# awx-platform-images

Build pipelines and compose testing for modern AWX **component images**.

This repository **does not fork** application source trees. CI checks out:

| Component | Upstream (untouched) |
|-----------|----------------------|
| Controller | [ansible/awx](https://github.com/ansible/awx) |
| Jewel | [ansible/jewel](https://github.com/ansible/jewel) |
| Platform UI | [ansible/ansible-ui](https://github.com/ansible/ansible-ui) |

…at pins defined in [`pins.yaml`](./pins.yaml), then builds with **this repo’s Dockerfiles**
(and optional build-time patches, e.g. open-license UI banner).

Jewel is built from source at the pinned commit with upstream's own Containerfile
(`scripts/prepare-jewel-context.sh`), because the public `jewel:latest` image can lag
the source. `docker/jewel/requirements-security.txt` upgrades Python packages that
upstream still pins at vulnerable versions. CI and every release run Trivy.

Companion product repo: **[awx-platform-operator](https://github.com/flippyboy/awx-platform-operator)**  
(operator + Helm + CRDs).

## Images published (GHCR)

All packages under `ghcr.io/flippyboy/awx/…` (shared namespace with the operator repo).
**Each image has its own release train** (independent git tags and versions):

| Image | Git tag | Description |
|-------|---------|-------------|
| `ghcr.io/flippyboy/awx/platform-ui:YYYY.MM.DD` | `platform-ui-vYYYY.MM.DD` | ansible-ui `platform/` workspace + patches |
| `ghcr.io/flippyboy/awx/jewel-with-ui:YYYY.MM.DD` | `jewel-with-ui-vYYYY.MM.DD` | Jewel base + baked Platform UI |
| `ghcr.io/ansible/awx` | — | Default Controller (optional rebuild: `awx-v*` → `ghcr.io/flippyboy/awx/awx`) |

Image tags are calendar versions: `2026.10.21` is the UTC date of the cut. Another
release that day is `2026.10.21-1`. `jewel-with-ui` pulls a **published**
`platform-ui` tag at build time (does not rebuild UI in the same release).

## Layout

```text
pins.yaml                 # source of truth for upstream git refs
docker/                   # Dockerfiles + UI patches
compose/                  # docker-compose for local stack testing
config/                   # compose settings (awx, jewel, …)
scripts/                  # bootstrap, entrypoints, upstream build contexts
release/                  # agent-assisted pin/release tooling
  AGENTS.md               # instructions for coding agents
  propose-pins.py         # devel/main tip SHAs + image digests
  render-notes.py         # generate release notes from pin deltas
  cadence.yaml            # steady-cadence policy
docs/
.github/workflows/
```

## Local compose (testing)

```bash
# Optionally set pins and build
cp .env.example .env   # if present
make build             # platform-ui + jewel-with-ui
make up
make trust             # JWT Jewel ↔ Controller
# UI: https://localhost
```

Upstream git checkouts for **source** builds (optional):

```bash
./scripts/fetch-upstream.sh   # clones ansible/* at pins into .upstream/
```

## Per-component releases (automated)

`.github/workflows/weekly-release.yml` runs every Monday at 09:00 UTC:

1. propose development-branch pins (`release/propose-pins.py`);
2. pick the images to cut and their calver, and set `published.*` (`release/plan-release.py`);
3. render notes with the upstream commit list (`release/render-notes.py`);
4. Claude reviews the candidate, writes the `## Notes` narrative, and may hold the release;
5. CI runs on the release pull request, which is then squash-merged;
6. `platform-ui`, then `jewel-with-ui`, are published, and each dispatches the operator release.

Run it on demand from **Actions → weekly-release** (`dry_run` plans without
publishing). To recut an image by hand, bump its `published.<component>.version`
in `pins.yaml`, add notes, and merge: `release-on-merge.yml` publishes every
untagged version. Details and the reviewer rules: [`release/AGENTS.md`](./release/AGENTS.md).

Repository secrets: `ANTHROPIC_API_KEY` (or `CLAUDE_CODE_OAUTH_TOKEN`) for the
review, `OPERATOR_RELEASE_TOKEN` for the operator handoff.

## Relationship to operator repo

| Repo | Releases |
|------|----------|
| **images** | Per-component tags (`platform-ui-v…`, `jewel-with-ui-v…`). A successful publish dispatches `images-released`. |
| **operator** | Calendar tag (`vYYYY.MM.DD`) started by that dispatch, so the chart pins the image that just shipped. `v0.1.13` is the last semver operator release. |

The controller image stays upstream `ghcr.io/ansible/awx`. The operator repo pins it by the `devel` digest and lists upstream commits in its release notes. See [`docs/awx-image.md`](./docs/awx-image.md).
