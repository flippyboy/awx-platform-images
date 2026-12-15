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
| awx | `18e0be1ab2cf via devel` | `789be8f12298 via devel` | [compare](https://github.com/ansible/awx/compare/18e0be1ab2cf026ed06fb39c052074865a7d0e99...789be8f122982ebfe127a665bfc144cddaba72a0) |
| jewel | `09ee2b8ef33d via devel` | `df339ca32a7d via devel` | [compare](https://github.com/ansible/jewel/compare/09ee2b8ef33daa579d208d6546e9c52bd137c61c...df339ca32a7d2e8c3ef8541c7552926243e2f8d6) |
| ansible-ui | `0fb1b822914e via devel` | `0febc78e5fea via devel` | [compare](https://github.com/ansible/ansible-ui/compare/0fb1b822914e535e8f034ff028ce7fd6dac0ac8c...0febc78e5feab23426d8a6e9048a1cea48121b3b) |

**3** upstream pin(s) changed.

## Upstream commits

Use this list as the release-note changelog when you cut a component.
Subjects are the upstream commit messages.

### `awx` (`devel`)

`18e0be1ab2cf` → `789be8f12298` — 5 commits. [compare](https://github.com/ansible/awx/compare/18e0be1ab2cf026ed06fb39c052074865a7d0e99...789be8f122982ebfe127a665bfc144cddaba72a0)

- [`bb4130f6f564`](https://github.com/ansible/awx/commit/bb4130f6f56461a9b8bf53ac78cf55c3b9129a65) 2026-12-08 Update changelog fragment workflow pins for actions#177 (#16851)
- [`d6fa7686d56b`](https://github.com/ansible/awx/commit/d6fa7686d56b3d7da094970d98b5874948dbc6a8) 2026-12-10 Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 27d0417 (#16662)
- [`3ff5f021d9fe`](https://github.com/ansible/awx/commit/3ff5f021d9fe6f96cc354f7cd6a1e1216325cb4d) 2026-12-10 [Devel] [AAP-103936] Added new fragment for new deprecations (#16820)
- [`c38c2f7e063a`](https://github.com/ansible/awx/commit/c38c2f7e063adab708a7401495719b98b71be747) 2026-12-10 [AAP-98734] Dispatch transport on the SQL Server Service Broker (#16842)
- [`789be8f12298`](https://github.com/ansible/awx/commit/789be8f122982ebfe127a665bfc144cddaba72a0) 2026-12-14 Fix the Sonar CI security findings in the workflow files (#16856)

### `jewel` (`devel`)

`09ee2b8ef33d` → `df339ca32a7d` — 7 commits. [compare](https://github.com/ansible/jewel/compare/09ee2b8ef33daa579d208d6546e9c52bd137c61c...df339ca32a7d2e8c3ef8541c7552926243e2f8d6)

- [`d062abeba209`](https://github.com/ansible/jewel/commit/d062abeba20972a96ff69f8b157df5a07a54979f) 2026-12-08 [AAP-105013] Rename changelogs/ to api_changelog/ (#372)
- [`26b30930fca4`](https://github.com/ansible/jewel/commit/26b30930fca416b8ccb1e7fbcf3c9c9d80d1646c) 2026-12-09 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 4262ef8 (#364)
- [`67ac554ec12e`](https://github.com/ansible/jewel/commit/67ac554ec12ecb65ee4027053b917b8059949396) 2026-12-09 Revert "AAP-105004 Run ATF only for runtime path changes (#366)" (#369)
- [`5078a5d83502`](https://github.com/ansible/jewel/commit/5078a5d83502d652fb468ef98e4645545cff02b4) 2026-12-09 AAP-84488 Add configurable CORS policy to gateway API (#373)
- [`e6d91c8a6fdd`](https://github.com/ansible/jewel/commit/e6d91c8a6fdd6913fc7f45bf39458b37c7564e4b) 2026-12-10 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 4dc9228 (#377)
- [`df256118d4ed`](https://github.com/ansible/jewel/commit/df256118d4ed5eb4f6cccd7797283a14b508da6d) 2026-12-10 [AAP-103936] Added new fragment for new deprecation headers (#361)
- [`df339ca32a7d`](https://github.com/ansible/jewel/commit/df339ca32a7d2e8c3ef8541c7552926243e2f8d6) 2026-12-14 AAP-105741: Stabilize flaky tests (#376)

### `ansible-ui` (`devel`)

`0fb1b822914e` → `0febc78e5fea` — 16 commits. [compare](https://github.com/ansible/ansible-ui/compare/0fb1b822914e535e8f034ff028ce7fd6dac0ac8c...0febc78e5feab23426d8a6e9048a1cea48121b3b)

- [`e9ef5ed69ef5`](https://github.com/ansible/ansible-ui/commit/e9ef5ed69ef5aed6e81af658e013979ee2b29015) 2026-12-08 test(awx): match host-list MSW handlers across API prefixes (#4019)
- [`e95352c15ee8`](https://github.com/ansible/ansible-ui/commit/e95352c15ee83e968e6cfeeb253c93e6e7a34ca3) 2026-12-08 test(awx): provide deterministic localStorage in Vitest (#4020)
- [`cb69174dda03`](https://github.com/ansible/ansible-ui/commit/cb69174dda03cc1ff8b4a8c23edb4602da4f3c39) 2026-12-08 Add UI for galaxy_update_on_launch project setting (#3740)
- [`1f3b91b376a7`](https://github.com/ansible/ansible-ui/commit/1f3b91b376a701e28c89f59c7a5a9891e25d27f2) 2026-12-08 fix: persist cleared workflow node job/skip tags (AAP-65215) (#3706)
- [`01e7c0923c65`](https://github.com/ansible/ansible-ui/commit/01e7c0923c659837718bc604bcd4b74ebb65e2d9) 2026-12-09 chore(eslint): promote clean React-effect rules in Vitest tests (#4022)
- [`cf0b5666da5f`](https://github.com/ansible/ansible-ui/commit/cf0b5666da5f5d4e1406f8f104086718dbc9e835) 2026-12-09 test(framework): cover PageFormSingleSelect validation precedence (#4024)
- [`7c95d6c4f5dc`](https://github.com/ansible/ansible-ui/commit/7c95d6c4f5dc41ceb8861c823d12bdbda7a36a09) 2026-12-09 fix(platform): enable custom logo file upload (AAP-65130) (#3908)
- [`065bab6a99e0`](https://github.com/ansible/ansible-ui/commit/065bab6a99e0e04908273c227a7a17db0f6c066b) 2026-12-09 AAP-102151: Include image tag in EE Images podman pull copy (#3932)
- [`434345a0369c`](https://github.com/ansible/ansible-ui/commit/434345a0369cc2fa2e7277fc8fbea940d693f186) 2026-12-09 AAP-102847 Enlarge Variables editor on the Prompt on Launch step (#3923)
- [`6439a933976e`](https://github.com/ansible/ansible-ui/commit/6439a933976ee8fd994cc371e58743e7745b0bc4) 2026-12-10 Fix misleading "Create objects" help text on authenticator form (#3974)
- [`7a6ce04706bf`](https://github.com/ansible/ansible-ui/commit/7a6ce04706bfa935fb95acf473b6a3380718065f) 2026-12-11 AAP-93673: show error toast when duplicate template fails (#3902)
- [`91b1e4f17f1a`](https://github.com/ansible/ansible-ui/commit/91b1e4f17f1a9ae2a204e33164c8c89e26153c5d) 2026-12-11 test: fix shared E2E create actions and fixture setup (#4033)
- [`62d509d3b5f5`](https://github.com/ansible/ansible-ui/commit/62d509d3b5f51da503a950f690d0e354f58ba28b) 2026-12-11 ci: read packaging repository from an Actions variable (#4036)
- [`a90543f712e2`](https://github.com/ansible/ansible-ui/commit/a90543f712e20f496c47b520f356b9d6b4d0473f) 2026-12-11 AAP-85721: Warn before deleting job templates in use by workflows (#3827)
- [`b181a80bfd0b`](https://github.com/ansible/ansible-ui/commit/b181a80bfd0baf8074bdb84ec2e3ef397d71da68) 2026-12-14 chore(deps): bump PatternFly to 6.7 (#4014)
- [`0febc78e5fea`](https://github.com/ansible/ansible-ui/commit/0febc78e5feab23426d8a6e9048a1cea48121b3b) 2026-12-14 test(framework): use accessible queries in form input tests (#3901)

## Public image digests

Resolved from the development tag. Stable version tags are ignored.

| Component | Previous | Proposed | Note |
|-----------|----------|----------|------|
| `awx` | `ghcr.io/ansible/awx:devel@sha256:9a3e921eb4fac041f110d153b34ffc9e35da0a698dae2abf5fd2b687cae3b6e0` | `ghcr.io/ansible/awx:devel@sha256:9ddbb491b150e33dafcd3fcd1ba31e7753743c0f9c85e545758cf728c53fda1e` | development tag; stable versions are not used |
| `jewel` | `ghcr.io/ansible/jewel:latest@sha256:02faac3b6a21fb52132de63f498d0fd7c895309212bb340754649d57d4646c36` | `ghcr.io/ansible/jewel:latest@sha256:f100a7d46815d10fd1676f06f12acd093de7a9cef6ba98d24a7796c6ca442e1a` | development tag; stable versions are not used |

## Image tracks to consider

Cut a component tag only after review. Independent trains
(prefer one component per release unless you mean to rebake).

Image versions are calver `YYYY.MM.DD` (zero-padded month and day, UTC).
Another cut the same day uses `YYYY.MM.DD-N`, and N starts at 1.

| Track | Suggested tag | Why |
|-------|---------------|-----|
| `platform-ui` | `platform-ui-v2026.12.15` | upstream moved: `ansible-ui` |
| `jewel-with-ui` | `jewel-with-ui-v2026.12.15` | upstream moved: `jewel` |
| `awx` | — | upstream moved, but `components.awx.build` is false — record the digest, do not cut an awx image |

## Agent next step

1. Read the commits above. Hold a pin whose range is empty or unsafe to ship.
2. Keep `ref` on the development branch. `commit` is that branch's tip.
   `public_image_digest` is the matching image digest — do not substitute a
   stable version tag.
3. Set `published.<component>.version` to the UTC calver only for tracks
   whose triggers moved. The first cut that day is `YYYY.MM.DD`. A later
   cut the same day is `2026.12.15-1`, `2026.12.15-2`, and so on.
4. Render that component's notes (they include this commit list) and add a
   short narrative at the bottom:

```bash
python release/render-notes.py \
  --prev pins.prev.yaml \
  --curr pins.yaml \
  --component platform-ui \
  --version 2026.12.15 \
  --out release/notes/platform-ui-v2026.12.15.md
```

5. Ask before tagging (`platform-ui-v*`, `jewel-with-ui-v*`) or publishing.

## Operator handoff

After a component image is published, `release-images` dispatches
`images-released`. The operator repo pins that tag and digest and cuts
`vYYYY.MM.DD`. Do not open a second pin pull request for the same image.
See `release/AGENTS.md` and `docs/awx-image.md`.

