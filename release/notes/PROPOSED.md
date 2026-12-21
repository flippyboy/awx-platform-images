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
| awx | `789be8f12298 via devel` | `007e21f7c044 via devel` | [compare](https://github.com/ansible/awx/compare/789be8f122982ebfe127a665bfc144cddaba72a0...007e21f7c044206716b88dc561dda0871a604a71) |
| jewel | `df339ca32a7d via devel` | `ea22cb3083a7 via devel` | [compare](https://github.com/ansible/jewel/compare/df339ca32a7d2e8c3ef8541c7552926243e2f8d6...ea22cb3083a746e825847f3d668ed3cd4b4ace6d) |
| ansible-ui | `0febc78e5fea via devel` | `5867ac17c4b0 via devel` | [compare](https://github.com/ansible/ansible-ui/compare/0febc78e5feab23426d8a6e9048a1cea48121b3b...5867ac17c4b046bd36e0cb3553f70f3f4eaccbab) |

**3** upstream pin(s) changed.

## Upstream commits

Use this list as the release-note changelog when you cut a component.
Subjects are the upstream commit messages.

### `awx` (`devel`)

`789be8f12298` → `007e21f7c044` — 11 commits. [compare](https://github.com/ansible/awx/compare/789be8f122982ebfe127a665bfc144cddaba72a0...007e21f7c044206716b88dc561dda0871a604a71)

- [`997638799f11`](https://github.com/ansible/awx/commit/997638799f1111670c5478f582ecc206199d98ae) 2026-12-15 AAP-20982 Remove dead ANSIBLE_BASE_ROLE_SYSTEM_ACTIVATED code (code-only split of #16419) (#16866)
- [`667db33dfa88`](https://github.com/ansible/awx/commit/667db33dfa88afd0d51c0b51e64542b427ddd479) 2026-12-15 Run AWX unit tests on DAB's conflict-faithful SQLite backend (#16865)(AAP-104360)
- [`cdba7edc5d4e`](https://github.com/ansible/awx/commit/cdba7edc5d4ebf5025cb85787b2aa2eb5fa3fbd8) 2026-12-15 fix(rbac): add can_copy to CredentialAccess for org credentials (#16626)
- [`596e983eef1d`](https://github.com/ansible/awx/commit/596e983eef1da40090d06f9066a502aa54803b7e) 2026-12-16 Stream stdout downloads from an unnamed temp file; drop the stdout purge (#16875)
- [`bb73020f27eb`](https://github.com/ansible/awx/commit/bb73020f27eb278ff38ec64170855a0b28cd5471) 2026-12-16 [AAP-98734] Stream job stdout through a portable query instead of COPY (#16861)
- [`33c428a52826`](https://github.com/ansible/awx/commit/33c428a52826fe7a9197e3aa799e6ee8454ed3db) 2026-12-17 [AAP-98734] Use KeyTransform chains for scalar SmartFilter JSON paths (#16846)
- [`3c8125db0101`](https://github.com/ansible/awx/commit/3c8125db0101f1a1c3ab25f0aa72f459a67e9f84) 2026-12-17 ci: consume ansible/actions workflows via api-contract-stable tag (#16860)
- [`7a76180e30de`](https://github.com/ansible/awx/commit/7a76180e30dea9417bc0107db96274b63f1e0a11) 2026-12-17 [AAP-98734] wsrelay on the Service Broker + mssql CI job (#16854)
- [`081613a104cd`](https://github.com/ansible/awx/commit/081613a104cd3cb6b874e149e7e2055d57876164) 2026-12-18 [AAP-98734] Enable SQL Server backend deployments (#16871)
- [`b07d43ce65ea`](https://github.com/ansible/awx/commit/b07d43ce65eaa8f63bba87a34a139be70936e0eb) 2026-12-18 AAP-106090: Follow symlinks when hashing requirements files (#16869)
- [`007e21f7c044`](https://github.com/ansible/awx/commit/007e21f7c044206716b88dc561dda0871a604a71) 2026-12-19 Check credential user/team owner fields in the create serializer, not CredentialAccess (#16877)

### `jewel` (`devel`)

`df339ca32a7d` → `ea22cb3083a7` — 5 commits. [compare](https://github.com/ansible/jewel/compare/df339ca32a7d2e8c3ef8541c7552926243e2f8d6...ea22cb3083a746e825847f3d668ed3cd4b4ace6d)

- [`ae2ce9d67edd`](https://github.com/ansible/jewel/commit/ae2ce9d67eddd9ddd68ed17db9c7f2172ce2aa25) 2026-12-16 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 173e728 (#379)
- [`dc9d8521a915`](https://github.com/ansible/jewel/commit/dc9d8521a9152796b14ba2312c7d3f4ba689ea7e) 2026-12-17 ci: consume ansible/actions workflows via api-contract-stable tag (#378)
- [`2353e8ed0250`](https://github.com/ansible/jewel/commit/2353e8ed0250ec45d122edc0f2d76178743268b7) 2026-12-17 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 5e62717 (#383)
- [`ebf024bf966f`](https://github.com/ansible/jewel/commit/ebf024bf966fb696172f95daf807634acbed2460) 2026-12-17 AAP-55604 Explicitly configure downstream TLS versions (#375)
- [`ea22cb3083a7`](https://github.com/ansible/jewel/commit/ea22cb3083a746e825847f3d668ed3cd4b4ace6d) 2026-12-18 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to d751645 (#385)

### `ansible-ui` (`devel`)

`0febc78e5fea` → `5867ac17c4b0` — 22 commits. [compare](https://github.com/ansible/ansible-ui/compare/0febc78e5feab23426d8a6e9048a1cea48121b3b...5867ac17c4b046bd36e0cb3553f70f3f4eaccbab)

- [`7ebc6f4cbf61`](https://github.com/ansible/ansible-ui/commit/7ebc6f4cbf6181c11334285ed77445eba8f2fac1) 2026-12-15 refactor: use PatternFly for loading tables (#4018)
- [`54eb60377aa9`](https://github.com/ansible/ansible-ui/commit/54eb60377aa90125abfa7b81d96adc665c5c8fc0) 2026-12-15 fix: preserve WJT extra_vars numeric precision (AAP-95292) (#3687)
- [`2da09303d207`](https://github.com/ansible/ansible-ui/commit/2da09303d2074bb2cc8b9a90617407ffa358e04f) 2026-12-15 ci: pin Playwright runner and lint workflows (#3933)
- [`c103046aedd5`](https://github.com/ansible/ansible-ui/commit/c103046aedd521ae389e4562ee9e0ada04d77035) 2026-12-15 refactor(framework): consolidate component complexity fixes (#3963)
- [`cd0d6a92b1fb`](https://github.com/ansible/ansible-ui/commit/cd0d6a92b1fbc2ca2d6a1f40a1514bfd509caa4a) 2026-12-15 fix(framework): reorder rows with numeric keys (#3966)
- [`1019a9d7b673`](https://github.com/ansible/ansible-ui/commit/1019a9d7b673d242e08aa8c12a3f08fbd7d7534e) 2026-12-15 docs: scope hosted Playwright to UI feature changes (#4034)
- [`36ad74484c1f`](https://github.com/ansible/ansible-ui/commit/36ad74484c1f1a33e9d2a9ae122be220fb295607) 2026-12-16 chore: split unit and quality checks (#3991)
- [`a1cd21aef12f`](https://github.com/ansible/ansible-ui/commit/a1cd21aef12fb584ff14344e2c2685c55474f81e) 2026-12-16 test(framework): establish full typeahead coverage baseline (#3990)
- [`e99b4884833d`](https://github.com/ansible/ansible-ui/commit/e99b4884833d634a0a625cd8e8d045d411a17015) 2026-12-16 fix(playwright): correct visual inventory details route (#4051)
- [`29e9e89fc58b`](https://github.com/ansible/ansible-ui/commit/29e9e89fc58b450f0961818d09a950c9aa8d559d) 2026-12-16 fix: preserve host ownership for visual baselines (#4052)
- [`45ca60166a35`](https://github.com/ansible/ansible-ui/commit/45ca60166a352e766927793d2d18d8190382825d) 2026-12-16 Update EDA rulebook activation help text for project sync restart (#3752)
- [`0384ae745f4b`](https://github.com/ansible/ansible-ui/commit/0384ae745f4b2773f7f85cc587cfb0b515f0ac59) 2026-12-16 fix(platform): clear interaction timers on unmount (#4031)
- [`d991aedc224e`](https://github.com/ansible/ansible-ui/commit/d991aedc224e2f0afbc530dd99e2a8417b95b91f) 2026-12-16 test: wait for repository collection table view (#4041)
- [`60d73b93736f`](https://github.com/ansible/ansible-ui/commit/60d73b93736fb2b464283269abe7e4d5e315a0c6) 2026-12-16 test: wait for job events before deleting templates (#4040)
- [`3ce3a9f08f85`](https://github.com/ansible/ansible-ui/commit/3ce3a9f08f8514d4eddf3b53d51e7f77074810c1) 2026-12-16 refactor(framework): address React Doctor findings (#3992)
- [`a732dcb43391`](https://github.com/ansible/ansible-ui/commit/a732dcb43391b9700ac7be46077630e380cc1a9c) 2026-12-17 fix(awx): allow clearing schedule limit (#3770)
- [`f02ab2aa1b44`](https://github.com/ansible/ansible-ui/commit/f02ab2aa1b443f81eba610907eb97e87015d4a80) 2026-12-17 Expand agent skills: PatternFly UX, PR review, and pre-submit checklists (#4017)
- [`df3de03c2999`](https://github.com/ansible/ansible-ui/commit/df3de03c2999ad7f472714f5e7a1344bf8893ddc) 2026-12-17 fix(awx): handle activity and workflow path fallbacks (#3970)
- [`3b4a75bf5a94`](https://github.com/ansible/ansible-ui/commit/3b4a75bf5a94cd3df3f38e29255fb69529ab5604) 2026-12-17 refactor(hub): use React Hook Form computed watch value (#3778)
- [`51245f9422d5`](https://github.com/ansible/ansible-ui/commit/51245f9422d5c3c845ca195c2b461c7b3d1ee1c4) 2026-12-21 fix(framework): preserve read-only typeahead selections (#3964)
- [`d355128a266b`](https://github.com/ansible/ansible-ui/commit/d355128a266bebb576f3b768067eb64ab027ce7b) 2026-12-21 refactor(framework): consolidate form control cleanup (#3961)
- [`5867ac17c4b0`](https://github.com/ansible/ansible-ui/commit/5867ac17c4b046bd36e0cb3553f70f3f4eaccbab) 2026-12-21 Adopt @ansible/eslint-plugin recommended config (#4037)

## Public image digests

Resolved from the development tag. Stable version tags are ignored.

| Component | Previous | Proposed | Note |
|-----------|----------|----------|------|
| `awx` | `ghcr.io/ansible/awx:devel@sha256:9ddbb491b150e33dafcd3fcd1ba31e7753743c0f9c85e545758cf728c53fda1e` | `ghcr.io/ansible/awx:devel@sha256:b369509b4e3be4871b018b0e8dcf3c058d1d3f498739d005ee69cfff903fd0cb` | development tag; stable versions are not used |
| `jewel` | `ghcr.io/ansible/jewel:latest@sha256:f100a7d46815d10fd1676f06f12acd093de7a9cef6ba98d24a7796c6ca442e1a` | `ghcr.io/ansible/jewel:latest@sha256:3d5e7e08c29fc05ef09fcd2d5c6e034184562291975f5cf1a88592bb346a2c6b` | development tag; stable versions are not used |

## Image tracks to consider

Cut a component tag only after review. Independent trains
(prefer one component per release unless you mean to rebake).

Image versions are calver `YYYY.MM.DD` (zero-padded month and day, UTC).
Another cut the same day uses `YYYY.MM.DD-N`, and N starts at 1.

| Track | Suggested tag | Why |
|-------|---------------|-----|
| `platform-ui` | `platform-ui-v2026.12.21` | upstream moved: `ansible-ui` |
| `jewel-with-ui` | `jewel-with-ui-v2026.12.21` | upstream moved: `jewel` |
| `awx` | — | upstream moved, but `components.awx.build` is false — record the digest, do not cut an awx image |

## Agent next step

1. Read the commits above. Hold a pin whose range is empty or unsafe to ship.
2. Keep `ref` on the development branch. `commit` is that branch's tip.
   `public_image_digest` is the matching image digest — do not substitute a
   stable version tag.
3. Set `published.<component>.version` to the UTC calver only for tracks
   whose triggers moved. The first cut that day is `YYYY.MM.DD`. A later
   cut the same day is `2026.12.21-1`, `2026.12.21-2`, and so on.
4. Render that component's notes (they include this commit list) and add a
   short narrative at the bottom:

```bash
python release/render-notes.py \
  --prev pins.prev.yaml \
  --curr pins.yaml \
  --component platform-ui \
  --version 2026.12.21 \
  --out release/notes/platform-ui-v2026.12.21.md
```

5. Ask before tagging (`platform-ui-v*`, `jewel-with-ui-v*`) or publishing.

## Operator handoff

After a component image is published, `release-images` dispatches
`images-released`. The operator repo pins that tag and digest and cuts
`vYYYY.MM.DD`. Do not open a second pin pull request for the same image.
See `release/AGENTS.md` and `docs/awx-image.md`.

