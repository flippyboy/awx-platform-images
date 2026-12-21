# platform-ui 2026.12.21

Independent component release. Git tag: `platform-ui-v2026.12.21`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/platform-ui:2026.12.21`

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| ansible-ui | `0febc78e5fea via devel` | `5867ac17c4b0 via devel` | [compare](https://github.com/ansible/ansible-ui/compare/0febc78e5feab23426d8a6e9048a1cea48121b3b...5867ac17c4b046bd36e0cb3553f70f3f4eaccbab) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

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

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `platform-ui` `2026.12.21` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut follows the ansible-ui pin moving 22 commits along `devel`. Fixes include preserving numeric precision in workflow job template extra_vars (AAP-95292), allowing the schedule limit to be cleared, reordering rows with numeric keys, preserving read-only typeahead selections, handling activity and workflow path fallbacks, and clearing interaction timers on unmount. The rest is mostly refactoring (PatternFly loading tables, framework component and form control cleanup, React Hook Form computed watch values), plus CI, test and docs changes, and adopting the `@ansible/eslint-plugin` recommended config. There are no security changes, migrations or breaking changes in the commit list. The refactors touch shared framework components, so UI regressions are the main risk.

