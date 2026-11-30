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
| awx | `f323b9ae61e5 via devel` | `0717600bb067 via devel` | [compare](https://github.com/ansible/awx/compare/f323b9ae61e5ae4237355bd4b584d52ac55cfdd6...0717600bb067dc817cacaad4e5add83199528764) |
| jewel | `0438448e3787 via devel` | `eec6b8a9e89c via devel` | [compare](https://github.com/ansible/jewel/compare/0438448e3787ca26ae31a16ebd527f1b2ef152e8...eec6b8a9e89ca29e888e2d4990a9d6f079be295d) |
| ansible-ui | `ba68849e3337 via devel` | `66f240e63eaf via devel` | [compare](https://github.com/ansible/ansible-ui/compare/ba68849e33371727efc6099231c0644248f0efc1...66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e) |

**3** upstream pin(s) changed.

## Upstream commits

Use this list as the release-note changelog when you cut a component.
Subjects are the upstream commit messages.

### `awx` (`devel`)

`f323b9ae61e5` → `0717600bb067` — 4 commits. [compare](https://github.com/ansible/awx/compare/f323b9ae61e5ae4237355bd4b584d52ac55cfdd6...0717600bb067dc817cacaad4e5add83199528764)

- [`6a862c2bcc85`](https://github.com/ansible/awx/commit/6a862c2bcc85b99900ea30351e51a4f6fa3213a8) 2026-11-24 AAP-89602 Cross-controller job adoption (#16799)
- [`7088468f6154`](https://github.com/ansible/awx/commit/7088468f6154ba6c78b0ee6522572367522b678a) 2026-11-24 [AAP-86434] Add API contract CI workflows (#16806)
- [`210ac1de757e`](https://github.com/ansible/awx/commit/210ac1de757ec7ffe9909d25ec51a6d6b034dcfd) 2026-11-25 fix: avoid duplicate metric lines (#16801)
- [`0717600bb067`](https://github.com/ansible/awx/commit/0717600bb067dc817cacaad4e5add83199528764) 2026-11-25 fix: sensitive change detection needs to treat empty strings and None… (#16815)

### `jewel` (`devel`)

`0438448e3787` → `eec6b8a9e89c` — 1 commits. [compare](https://github.com/ansible/jewel/compare/0438448e3787ca26ae31a16ebd527f1b2ef152e8...eec6b8a9e89ca29e888e2d4990a9d6f079be295d)

- [`eec6b8a9e89c`](https://github.com/ansible/jewel/commit/eec6b8a9e89ca29e888e2d4990a9d6f079be295d) 2026-11-25 AAP-98732: Add MS SQL Server support for AAP Gateway (#354)

### `ansible-ui` (`devel`)

`ba68849e3337` → `66f240e63eaf` — 8 commits. [compare](https://github.com/ansible/ansible-ui/compare/ba68849e33371727efc6099231c0644248f0efc1...66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e)

- [`028247b0134d`](https://github.com/ansible/ansible-ui/commit/028247b0134df8f363fa50515f168ffb1f9c15b5) 2026-11-25 Update node-forge to 1.4.1 for CVE-2026-118779 (#3910)
- [`c968363ce1bc`](https://github.com/ansible/ansible-ui/commit/c968363ce1bc9e401576d5c12c62b61e237318fd) 2026-11-25 fix: show credential on ad hoc job details (AAP-95407) (#3699)
- [`f520d78adcff`](https://github.com/ansible/ansible-ui/commit/f520d78adcffb6ff1e62f29551e3e99839655537) 2026-11-25 test(platform): drop i18n suppression from org team columns test (#3868)
- [`7b069ca0acd7`](https://github.com/ansible/ansible-ui/commit/7b069ca0acd72a0ca483044bd3f569c163bc3e4d) 2026-11-25 fix: use exact name filter for Hub task management (AAP-99022) (#3874)
- [`2f8b48a4bfcd`](https://github.com/ansible/ansible-ui/commit/2f8b48a4bfcdb03406da9546cf9a232d6bcf95ed) 2026-11-25 fix(awx): show host checkboxes for constructed inventories (AAP-93628) (#3911)
- [`434f6718dd25`](https://github.com/ansible/ansible-ui/commit/434f6718dd25717f571da9a5d0ce79a731502a7e) 2026-11-25 chore(deps-dev): update node-forge in Hub Insights (#3900)
- [`5baa0ae3810d`](https://github.com/ansible/ansible-ui/commit/5baa0ae3810db5b73992b79003e790b235722f65) 2026-11-26 test(awx): add Playwright smoke tests for automation dashboard leaderboards (AAP-91527) (#3887)
- [`66f240e63eaf`](https://github.com/ansible/ansible-ui/commit/66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e) 2026-11-26 AAP-103514 XLAB Use a generic success message when applying template defaults (#3951)

## Public image digests

Resolved from the development tag. Stable version tags are ignored.

| Component | Previous | Proposed | Note |
|-----------|----------|----------|------|
| `awx` | `ghcr.io/ansible/awx:devel@sha256:2f81c5e63dd291e92166ce831efc0ead567dd042313343dac70e646abe47dbc6` | `ghcr.io/ansible/awx:devel@sha256:9bea64ba30c65b574a0298b7fbc08d70b36ab341023a0b1615ebd4f7d0f0fd81` | development tag; stable versions are not used |
| `jewel` | `ghcr.io/ansible/jewel:latest@sha256:e4edb0dd45e1131515691be2db694cdf91c470cde48d0c3ca2b5d496da13b0d2` | `ghcr.io/ansible/jewel:latest@sha256:add2bddb44e2f84d456304a29af4fe0c405676b977ce271040f89895f4f9643d` | development tag; stable versions are not used |

## Image tracks to consider

Cut a component tag only after review. Independent trains
(prefer one component per release unless you mean to rebake).

Image versions are calver `YYYY.MM.DD` (zero-padded month and day, UTC).
Another cut the same day uses `YYYY.MM.DD-N`, and N starts at 1.

| Track | Suggested tag | Why |
|-------|---------------|-----|
| `platform-ui` | `platform-ui-v2026.11.30` | upstream moved: `ansible-ui` |
| `jewel-with-ui` | `jewel-with-ui-v2026.11.30` | upstream moved: `jewel` |
| `awx` | — | upstream moved, but `components.awx.build` is false — record the digest, do not cut an awx image |

## Agent next step

1. Read the commits above. Hold a pin whose range is empty or unsafe to ship.
2. Keep `ref` on the development branch. `commit` is that branch's tip.
   `public_image_digest` is the matching image digest — do not substitute a
   stable version tag.
3. Set `published.<component>.version` to the UTC calver only for tracks
   whose triggers moved. The first cut that day is `YYYY.MM.DD`. A later
   cut the same day is `2026.11.30-1`, `2026.11.30-2`, and so on.
4. Render that component's notes (they include this commit list) and add a
   short narrative at the bottom:

```bash
python release/render-notes.py \
  --prev pins.prev.yaml \
  --curr pins.yaml \
  --component platform-ui \
  --version 2026.11.30 \
  --out release/notes/platform-ui-v2026.11.30.md
```

5. Ask before tagging (`platform-ui-v*`, `jewel-with-ui-v*`) or publishing.

## Operator handoff

After a component image is published, `release-images` dispatches
`images-released`. The operator repo pins that tag and digest and cuts
`vYYYY.MM.DD`. Do not open a second pin pull request for the same image.
See `release/AGENTS.md` and `docs/awx-image.md`.

