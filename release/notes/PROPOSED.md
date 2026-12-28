# Proposed pin update

Proposal for the next **pinned** image release. Upstream stable and semver
tags are not candidates — those releases lag the branches where new features
land (`devel`, or `main` when that is the development branch).

Each git pin is that branch's tip commit. Each public image pin is the
registry digest of the floating development tag (`devel` / `latest`), not a
stable version tag.

**Review before merge.** This is the input for cutting a release, not the release.

Generated from pin delta (`pins.prev.yaml` → `pins.proposed.yaml`).

## Upstream pins

| Upstream | Previous | Proposed | Link |
|----------|----------|----------|------|
| awx | `007e21f7c044 via devel` | `9d722a724161 via devel` | [compare](https://github.com/ansible/awx/compare/007e21f7c044206716b88dc561dda0871a604a71...9d722a724161179ff43af6e0809ff477d1a064b3) |
| jewel | `ea22cb3083a7 via devel` | `e37d349f8dea via devel` | [compare](https://github.com/ansible/jewel/compare/ea22cb3083a746e825847f3d668ed3cd4b4ace6d...e37d349f8dea7795781b4f56cc193efd2c0485fd) |
| ansible-ui | `5867ac17c4b0 via devel` | `65d8ae637f0e via devel` | [compare](https://github.com/ansible/ansible-ui/compare/5867ac17c4b046bd36e0cb3553f70f3f4eaccbab...65d8ae637f0e418451546156444161b7e283cb08) |

**3** upstream pin(s) changed.

## Upstream commits

Use this list as the release-note changelog when you cut a component.
Subjects are the upstream commit messages.

### `awx` (`devel`)

`007e21f7c044` → `9d722a724161` — 1 commits. [compare](https://github.com/ansible/awx/compare/007e21f7c044206716b88dc561dda0871a604a71...9d722a724161179ff43af6e0809ff477d1a064b3)

- [`9d722a724161`](https://github.com/ansible/awx/commit/9d722a724161179ff43af6e0809ff477d1a064b3) 2026-12-24 Enforce use_role checks on webhook_credential and instance group credential (#16885)

### `jewel` (`devel`)

`ea22cb3083a7` → `e37d349f8dea` — 2 commits. [compare](https://github.com/ansible/jewel/compare/ea22cb3083a746e825847f3d668ed3cd4b4ace6d...e37d349f8dea7795781b4f56cc193efd2c0485fd)

- [`9ab39f677006`](https://github.com/ansible/jewel/commit/9ab39f677006eb6d03360aa413ccdbe8a66c7c3d) 2026-12-21 [AAP-105609] Import role assignments through the DAB pipeline (#386)
- [`e37d349f8dea`](https://github.com/ansible/jewel/commit/e37d349f8dea7795781b4f56cc193efd2c0485fd) 2026-12-22 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 0251eb5 (#387)

### `ansible-ui` (`devel`)

`5867ac17c4b0` → `65d8ae637f0e` — 3 commits. [compare](https://github.com/ansible/ansible-ui/compare/5867ac17c4b046bd36e0cb3553f70f3f4eaccbab...65d8ae637f0e418451546156444161b7e283cb08)

- [`2c179305df84`](https://github.com/ansible/ansible-ui/commit/2c179305df8439b68f62334d7483a6f5f068f9d6) 2026-12-22 Add e2e coverage for OAuth application PKCE Required field (#3406)
- [`cbcecf3bd79f`](https://github.com/ansible/ansible-ui/commit/cbcecf3bd79fddd93007020865dcd399af7b69b0) 2026-12-23 fix(awx): preserve empty kind filter for standard inventories (AAP-101072) (#3883)
- [`65d8ae637f0e`](https://github.com/ansible/ansible-ui/commit/65d8ae637f0e418451546156444161b7e283cb08) 2026-12-23 AAP-102729 Fix authenticator type filter reported as type instead of type__in in query (#3931)

## Public image digests

Resolved from the development tag. Stable version tags are ignored.

| Component | Previous | Proposed | Note |
|-----------|----------|----------|------|
| `awx` | `ghcr.io/ansible/awx:devel@sha256:b369509b4e3be4871b018b0e8dcf3c058d1d3f498739d005ee69cfff903fd0cb` | `ghcr.io/ansible/awx:devel@sha256:5c3ee72acd6e17e7cbd154343b3c404f8b8b1e4d9d97a9a49cdc58609f8124f5` | development tag; stable versions are not used |
| `jewel` | `ghcr.io/ansible/jewel:latest@sha256:3d5e7e08c29fc05ef09fcd2d5c6e034184562291975f5cf1a88592bb346a2c6b` | `ghcr.io/ansible/jewel:latest@sha256:ebd8f01386ec4e241896093d40fecab0d55e83371a73005d4930705853ad45a3` | development tag; stable versions are not used |

## Image tracks to consider

Cut a component tag only after review. Independent trains
(prefer one component per release unless you mean to rebake).

Image versions are calver `YYYY.MM.DD` (zero-padded month and day, UTC).
Another cut the same day uses `YYYY.MM.DD-N`, and N starts at 1.

| Track | Suggested tag | Why |
|-------|---------------|-----|
| `platform-ui` | `platform-ui-v2026.12.28` | upstream moved: `ansible-ui` |
| `jewel-with-ui` | `jewel-with-ui-v2026.12.28` | upstream moved: `jewel` |
| `awx` | — | upstream moved, but `components.awx.build` is false — record the digest, do not cut an awx image |

## Agent next step

1. Read the commits above. Hold a pin whose range is empty or unsafe to ship.
2. Keep `ref` on the development branch. `commit` is that branch's tip.
   `public_image_digest` is the matching image digest — do not substitute a
   stable version tag.
3. Set `published.<component>.version` to the UTC calver only for tracks
   whose triggers moved. The first cut that day is `YYYY.MM.DD`. A later
   cut the same day is `2026.12.28-1`, `2026.12.28-2`, and so on.
4. Render that component's notes (they include this commit list) and add a
   short narrative at the bottom:

```bash
python release/render-notes.py \
  --prev pins.prev.yaml \
  --curr pins.yaml \
  --component platform-ui \
  --version 2026.12.28 \
  --out release/notes/platform-ui-v2026.12.28.md
```

5. Ask before tagging (`platform-ui-v*`, `jewel-with-ui-v*`) or publishing.

## Operator handoff

After a component image is published, `release-images` dispatches
`images-released`. The operator repo pins that tag and digest and cuts
`vYYYY.MM.DD`. Do not open a second pin pull request for the same image.
See `release/AGENTS.md` and `docs/awx-image.md`.

