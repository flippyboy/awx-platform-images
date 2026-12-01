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
| awx | `0717600bb067 via devel` | `b082892ec0c4 via devel` | [compare](https://github.com/ansible/awx/compare/0717600bb067dc817cacaad4e5add83199528764...b082892ec0c4c215f05d75fb29e1f86426f116f0) |
| jewel | `eec6b8a9e89c via devel` | `eec6b8a9e89c via devel` | (unchanged) |
| ansible-ui | `66f240e63eaf via devel` | `7bc3665345d3 via devel` | [compare](https://github.com/ansible/ansible-ui/compare/66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e...7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8) |

**2** upstream pin(s) changed.

## Upstream commits

Use this list as the release-note changelog when you cut a component.
Subjects are the upstream commit messages.

### `awx` (`devel`)

`0717600bb067` → `b082892ec0c4` — 1 commits. [compare](https://github.com/ansible/awx/compare/0717600bb067dc817cacaad4e5add83199528764...b082892ec0c4c215f05d75fb29e1f86426f116f0)

- [`b082892ec0c4`](https://github.com/ansible/awx/commit/b082892ec0c4c215f05d75fb29e1f86426f116f0) 2026-12-01 fix: add galaxy_service_account to expected default credential types (#16831)

### `jewel` (`devel`)

Unchanged at `eec6b8a9e89c`.

### `ansible-ui` (`devel`)

`66f240e63eaf` → `7bc3665345d3` — 5 commits. [compare](https://github.com/ansible/ansible-ui/compare/66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e...7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8)

- [`5ecb0fe1abaf`](https://github.com/ansible/ansible-ui/commit/5ecb0fe1abaf77e5b2c76c749d6f42e6d0f11a30) 2026-11-30 AAP-102995 Add minHeight prop to DataEditor and PageFormDataEditor (#3929)
- [`c6e57258e108`](https://github.com/ansible/ansible-ui/commit/c6e57258e108c5dcaef1d4efef8d9e837df25680) 2026-12-01 test(e2e): restore overview hosts Ready/Failed redirect coverage (#3926)
- [`0be952f9d116`](https://github.com/ansible/ansible-ui/commit/0be952f9d11684f3cdb3273ad410fdbe5a316d0f) 2026-12-01 AAP-94326 XLAB Use the local date as the default custom end date (#3972)
- [`aefc61cadb48`](https://github.com/ansible/ansible-ui/commit/aefc61cadb480ac8bb27ffb05d0cd7dcc91f65dc) 2026-12-01 fix(platform): remove correct org on edit user save (AAP-89675) (#3912)
- [`7bc3665345d3`](https://github.com/ansible/ansible-ui/commit/7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8) 2026-12-01 ci: migrate PR automation off pull_request_target (#3934)

## Public image digests

Resolved from the development tag. Stable version tags are ignored.

| Component | Previous | Proposed | Note |
|-----------|----------|----------|------|
| `awx` | `ghcr.io/ansible/awx:devel@sha256:9bea64ba30c65b574a0298b7fbc08d70b36ab341023a0b1615ebd4f7d0f0fd81` | `ghcr.io/ansible/awx:devel@sha256:16400094a8ae2f3293959df876cf3034d969bef0bfd18e4d30b9678f36eb5ea6` | development tag; stable versions are not used |
| `jewel` | `ghcr.io/ansible/jewel:latest@sha256:add2bddb44e2f84d456304a29af4fe0c405676b977ce271040f89895f4f9643d` | `ghcr.io/ansible/jewel:latest@sha256:add2bddb44e2f84d456304a29af4fe0c405676b977ce271040f89895f4f9643d` | (unchanged) |

## Image tracks to consider

Cut a component tag only after review. Independent trains
(prefer one component per release unless you mean to rebake).

Image versions are calver `YYYY.MM.DD` (zero-padded month and day, UTC).
Another cut the same day uses `YYYY.MM.DD-N`, and N starts at 1.

| Track | Suggested tag | Why |
|-------|---------------|-----|
| `platform-ui` | `platform-ui-v2026.12.01` | upstream moved: `ansible-ui` |
| `jewel-with-ui` | keep `2026.11.30` | no trigger pin changed |
| `awx` | — | upstream moved, but `components.awx.build` is false — record the digest, do not cut an awx image |

## Agent next step

1. Read the commits above. Hold a pin whose range is empty or unsafe to ship.
2. Keep `ref` on the development branch. `commit` is that branch's tip.
   `public_image_digest` is the matching image digest — do not substitute a
   stable version tag.
3. Set `published.<component>.version` to the UTC calver only for tracks
   whose triggers moved. The first cut that day is `YYYY.MM.DD`. A later
   cut the same day is `2026.12.01-1`, `2026.12.01-2`, and so on.
4. Render that component's notes (they include this commit list) and add a
   short narrative at the bottom:

```bash
python release/render-notes.py \
  --prev pins.prev.yaml \
  --curr pins.yaml \
  --component platform-ui \
  --version 2026.12.01 \
  --out release/notes/platform-ui-v2026.12.01.md
```

5. Ask before tagging (`platform-ui-v*`, `jewel-with-ui-v*`) or publishing.

## Operator handoff

After a component image is published, `release-images` dispatches
`images-released`. The operator repo pins that tag and digest and cuts
`vYYYY.MM.DD`. Do not open a second pin pull request for the same image.
See `release/AGENTS.md` and `docs/awx-image.md`.

