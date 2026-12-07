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
| awx | `b082892ec0c4 via devel` | `18e0be1ab2cf via devel` | [compare](https://github.com/ansible/awx/compare/b082892ec0c4c215f05d75fb29e1f86426f116f0...18e0be1ab2cf026ed06fb39c052074865a7d0e99) |
| jewel | `eec6b8a9e89c via devel` | `09ee2b8ef33d via devel` | [compare](https://github.com/ansible/jewel/compare/eec6b8a9e89ca29e888e2d4990a9d6f079be295d...09ee2b8ef33daa579d208d6546e9c52bd137c61c) |
| ansible-ui | `7bc3665345d3 via devel` | `0fb1b822914e via devel` | [compare](https://github.com/ansible/ansible-ui/compare/7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8...0fb1b822914e535e8f034ff028ce7fd6dac0ac8c) |

**3** upstream pin(s) changed.

## Upstream commits

Use this list as the release-note changelog when you cut a component.
Subjects are the upstream commit messages.

### `awx` (`devel`)

`b082892ec0c4` → `18e0be1ab2cf` — 10 commits. [compare](https://github.com/ansible/awx/compare/b082892ec0c4c215f05d75fb29e1f86426f116f0...18e0be1ab2cf026ed06fb39c052074865a7d0e99)

- [`417577a3ab25`](https://github.com/ansible/awx/commit/417577a3ab252a4932e236b08633ce7e89fa958c) 2026-12-02 [AAP-98734] Adopt DAB BoundedTextField for SQL Server indexable text columns (#16785)
- [`4c79c7eadf4b`](https://github.com/ansible/awx/commit/4c79c7eadf4bf16d6f8f6cbf1bbb1dffd401de7b) 2026-12-03 [AAP-98734] Add local SQL Server test enablement slice (#16821)
- [`3cfbeb88853d`](https://github.com/ansible/awx/commit/3cfbeb88853d0ae0f7eb122982ed116a128d8ac1) 2026-12-03 [AAP-98734] Replace DISTINCT ON in HostManager with portable window function (#16823)
- [`ebe234b4ddbe`](https://github.com/ansible/awx/commit/ebe234b4ddbef24850913b68452dc0757e1ec433) 2026-12-03 Mask SSH keys in CI logs to prevent secret scanning alerts (#16838)
- [`32de6427c9e8`](https://github.com/ansible/awx/commit/32de6427c9e8b2568c05392231d4f9cb24dc4510) 2026-12-03 [AAP-98734] Replace row-value IN subquery in filter_visible_roles with Exists (#16824)
- [`5cf7fd88eaf5`](https://github.com/ansible/awx/commit/5cf7fd88eaf5837e4d5d8575285fcdece7c61c2e) 2026-12-03 [AAP-98734] Use DAB MSSQLSafeManager for HostMetric and SmartInventoryMembership (#16825)
- [`a4ef58953d74`](https://github.com/ansible/awx/commit/a4ef58953d74e6dd93633cfe329b060a06c4fea2) 2026-12-03 [AAP-98734] SQL Server portability fixes for cleanup, stdout sizing, and analytics (#16826)
- [`ce5a3d1f03e8`](https://github.com/ansible/awx/commit/ce5a3d1f03e8434e08c46a04eca935e0cdbeeda6) 2026-12-04 fix: clear the signal flag before receptor cancel cleanup (AAP-100028) (#16832)
- [`9ebaf14fc133`](https://github.com/ansible/awx/commit/9ebaf14fc13388034e96040c46d1ce34f9708cf6) 2026-12-04 [AAP-98734] Make the migration chain run on SQL Server (#16839)
- [`18e0be1ab2cf`](https://github.com/ansible/awx/commit/18e0be1ab2cf026ed06fb39c052074865a7d0e99) 2026-12-07 Rename changelogs/ to api_changelog/ (#16847)

### `jewel` (`devel`)

`eec6b8a9e89c` → `09ee2b8ef33d` — 4 commits. [compare](https://github.com/ansible/jewel/compare/eec6b8a9e89ca29e888e2d4990a9d6f079be295d...09ee2b8ef33daa579d208d6546e9c52bd137c61c)

- [`5912413ba832`](https://github.com/ansible/jewel/commit/5912413ba83252ff19fd5c2df9000346bbe6cdfb) 2026-12-04 AAP-98732: provision dispatcherd Service Broker objects during migrations (#365)
- [`407f27f724ea`](https://github.com/ansible/jewel/commit/407f27f724ea63e950b8bfa7b24b2a7a252334b3) 2026-12-04 Fix autoreload on shared development filesystems (#259)
- [`60e35c3ca2f6`](https://github.com/ansible/jewel/commit/60e35c3ca2f6d6c8160ba8b0dda181f7e7680b93) 2026-12-04 AAP-105004 Run ATF only for runtime path changes (#366)
- [`09ee2b8ef33d`](https://github.com/ansible/jewel/commit/09ee2b8ef33daa579d208d6546e9c52bd137c61c) 2026-12-07 [AAP-104985] Fix flaky single-service migration test (#367)

### `ansible-ui` (`devel`)

`7bc3665345d3` → `0fb1b822914e` — 24 commits. [compare](https://github.com/ansible/ansible-ui/compare/7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8...0fb1b822914e535e8f034ff028ce7fd6dac0ac8c)

- [`096a6aec774e`](https://github.com/ansible/ansible-ui/commit/096a6aec774eef60a153bfa01da43e045e5ca88c) 2026-12-01 ci: raise Node heap for ESLint checks (#3981)
- [`2f73f33fc9a8`](https://github.com/ansible/ansible-ui/commit/2f73f33fc9a83fb937b0fda51f183013d837de8a) 2026-12-02 chore(deps): update konflux references (#3871)
- [`c0ee303bea8f`](https://github.com/ansible/ansible-ui/commit/c0ee303bea8fca39689bdd504d5b97ec03710313) 2026-12-02 refactor(framework): share date range offsets (#3967)
- [`9f6eafbf49c1`](https://github.com/ansible/ansible-ui/commit/9f6eafbf49c1d663cf41708fe1557dd7609fbc07) 2026-12-03 chore(eslint): promote no-reset-all-state-on-prop-change (#3979)
- [`e5e2bb0a5b69`](https://github.com/ansible/ansible-ui/commit/e5e2bb0a5b69a8a0f91b96a302acc7c7962da495) 2026-12-03 AAP-91509 XLAB Update host chart help text to host-touches (#4001)
- [`8967bddc4b0d`](https://github.com/ansible/ansible-ui/commit/8967bddc4b0dee17767791b8587d8c93f0da1a5d) 2026-12-03 fix(awx): create workflow visualization after commit (#3998)
- [`2acd951b0a87`](https://github.com/ansible/ansible-ui/commit/2acd951b0a87025bc7106abcbaf0c2bf58ce5517) 2026-12-03 fix(awx): harden template notification tab access (#3808)
- [`11540cdbbd6f`](https://github.com/ansible/ansible-ui/commit/11540cdbbd6f95ece2f0efd7ebd930bb63fc2a60) 2026-12-03 AAP-103548: clear job template cache after save (#3977)
- [`b0ff22df7b82`](https://github.com/ansible/ansible-ui/commit/b0ff22df7b823f792b64838bfd778a1c345b9a37) 2026-12-04 chore(eslint): promote no-external-store-subscription (#3980)
- [`db9add362ee5`](https://github.com/ansible/ansible-ui/commit/db9add362ee53fd018b93e5d13476b3fcd8b771f) 2026-12-04 [AAP-64496]fix(awx): reduce workflow visualizer node spacing (#3842)
- [`17d63a3e6073`](https://github.com/ansible/ansible-ui/commit/17d63a3e6073f82fc168d7cac4355c8cb2bc0009) 2026-12-04 chore(ci): bump aap-ui-tests bundle after vite preview pipeline (#4721) (#3837)
- [`3938abf3550c`](https://github.com/ansible/ansible-ui/commit/3938abf3550c098e1969474a706f0d65b7cecdc7) 2026-12-04 fix(deps): override fast-uri to 3.1.4 (#3988)
- [`dd2e19cca89c`](https://github.com/ansible/ansible-ui/commit/dd2e19cca89c6d8c8cbfb563080a4d2396a01aa2) 2026-12-04 fix(deps): bump react-router and react-router-dom to 7.18.7 (#4003)
- [`187a3a1d891b`](https://github.com/ansible/ansible-ui/commit/187a3a1d891bf62bbbf434f08bb95c79507db709) 2026-12-04 test(playwright): stabilize live launch and workflow save waits (#3798)
- [`f9dcb6a102aa`](https://github.com/ansible/ansible-ui/commit/f9dcb6a102aac3d84c5f89dac372f16d37e98d45) 2026-12-04 test: Sonar sub-80% coverage — top 100 + large files (2% goal) AAP-101605 (#3919)
- [`8fae7fd70042`](https://github.com/ansible/ansible-ui/commit/8fae7fd70042ba2938517b8d8f2425b063cceed1) 2026-12-04 fix(deps): bump vite to 6.4.6 (#4004)
- [`449a2f9f02f8`](https://github.com/ansible/ansible-ui/commit/449a2f9f02f88abdbe22df594ca1a60315af7838) 2026-12-07 fix(awx): harden credential input source handling (#3968)
- [`7ca326a9027e`](https://github.com/ansible/ansible-ui/commit/7ca326a9027e80826a423d6bfaa29adfff6fd6a9) 2026-12-07 fix(awx): guard optional resource URLs and IDs (#3969)
- [`e83497efef5d`](https://github.com/ansible/ansible-ui/commit/e83497efef5d9fbaf575d53f6e49fc15cf87ffc0) 2026-12-07 XLAB Add bulk selection to async filter selects (#3822)
- [`85a4deb8f472`](https://github.com/ansible/ansible-ui/commit/85a4deb8f472acbc119fdeed4b216fa17ed82422) 2026-12-07 AAP-85026 XLAB Fix cost cards flashing before the grid settles (#4000)
- [`f9e4aa073baf`](https://github.com/ansible/ansible-ui/commit/f9e4aa073bafbe6dab22656ac42e211e1f6e276d) 2026-12-07 AAP-85051 XLAB Explain admin-only cost settings to non-admins (#3971)
- [`97e1545cb98a`](https://github.com/ansible/ansible-ui/commit/97e1545cb98ae9bf66319184269c4f4b2c1864ab) 2026-12-07 test(awx): cover dashboard table empty-state wiring (#3745)
- [`5202d355200a`](https://github.com/ansible/ansible-ui/commit/5202d355200a6cfc353f2124fc10b08dea9f8c03) 2026-12-07 fix: keep Automation Dashboard Export mounted on refresh (AAP-85022) (#3976)
- [`0fb1b822914e`](https://github.com/ansible/ansible-ui/commit/0fb1b822914e535e8f034ff028ce7fd6dac0ac8c) 2026-12-07 test(playwright): stabilize rulebook activation and Controller flows (#4002)

## Public image digests

Resolved from the development tag. Stable version tags are ignored.

| Component | Previous | Proposed | Note |
|-----------|----------|----------|------|
| `awx` | `ghcr.io/ansible/awx:devel@sha256:16400094a8ae2f3293959df876cf3034d969bef0bfd18e4d30b9678f36eb5ea6` | `ghcr.io/ansible/awx:devel@sha256:9a3e921eb4fac041f110d153b34ffc9e35da0a698dae2abf5fd2b687cae3b6e0` | development tag; stable versions are not used |
| `jewel` | `ghcr.io/ansible/jewel:latest@sha256:add2bddb44e2f84d456304a29af4fe0c405676b977ce271040f89895f4f9643d` | `ghcr.io/ansible/jewel:latest@sha256:02faac3b6a21fb52132de63f498d0fd7c895309212bb340754649d57d4646c36` | development tag; stable versions are not used |

## Image tracks to consider

Cut a component tag only after review. Independent trains
(prefer one component per release unless you mean to rebake).

Image versions are calver `YYYY.MM.DD` (zero-padded month and day, UTC).
Another cut the same day uses `YYYY.MM.DD-N`, and N starts at 1.

| Track | Suggested tag | Why |
|-------|---------------|-----|
| `platform-ui` | `platform-ui-v2026.12.07` | upstream moved: `ansible-ui` |
| `jewel-with-ui` | `jewel-with-ui-v2026.12.07` | upstream moved: `jewel` |
| `awx` | — | upstream moved, but `components.awx.build` is false — record the digest, do not cut an awx image |

## Agent next step

1. Read the commits above. Hold a pin whose range is empty or unsafe to ship.
2. Keep `ref` on the development branch. `commit` is that branch's tip.
   `public_image_digest` is the matching image digest — do not substitute a
   stable version tag.
3. Set `published.<component>.version` to the UTC calver only for tracks
   whose triggers moved. The first cut that day is `YYYY.MM.DD`. A later
   cut the same day is `2026.12.07-1`, `2026.12.07-2`, and so on.
4. Render that component's notes (they include this commit list) and add a
   short narrative at the bottom:

```bash
python release/render-notes.py \
  --prev pins.prev.yaml \
  --curr pins.yaml \
  --component platform-ui \
  --version 2026.12.07 \
  --out release/notes/platform-ui-v2026.12.07.md
```

5. Ask before tagging (`platform-ui-v*`, `jewel-with-ui-v*`) or publishing.

## Operator handoff

After a component image is published, `release-images` dispatches
`images-released`. The operator repo pins that tag and digest and cuts
`vYYYY.MM.DD`. Do not open a second pin pull request for the same image.
See `release/AGENTS.md` and `docs/awx-image.md`.

