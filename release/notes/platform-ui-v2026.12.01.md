# platform-ui 2026.12.01

Independent component release. Git tag: `platform-ui-v2026.12.01`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/platform-ui:2026.12.01`

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| ansible-ui | `66f240e63eaf via devel` | `7bc3665345d3 via devel` | [compare](https://github.com/ansible/ansible-ui/compare/66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e...7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `ansible-ui` (`devel`)

`66f240e63eaf` → `7bc3665345d3` — 5 commits. [compare](https://github.com/ansible/ansible-ui/compare/66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e...7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8)

- [`5ecb0fe1abaf`](https://github.com/ansible/ansible-ui/commit/5ecb0fe1abaf77e5b2c76c749d6f42e6d0f11a30) 2026-11-30 AAP-102995 Add minHeight prop to DataEditor and PageFormDataEditor (#3929)
- [`c6e57258e108`](https://github.com/ansible/ansible-ui/commit/c6e57258e108c5dcaef1d4efef8d9e837df25680) 2026-12-01 test(e2e): restore overview hosts Ready/Failed redirect coverage (#3926)
- [`0be952f9d116`](https://github.com/ansible/ansible-ui/commit/0be952f9d11684f3cdb3273ad410fdbe5a316d0f) 2026-12-01 AAP-94326 XLAB Use the local date as the default custom end date (#3972)
- [`aefc61cadb48`](https://github.com/ansible/ansible-ui/commit/aefc61cadb480ac8bb27ffb05d0cd7dcc91f65dc) 2026-12-01 fix(platform): remove correct org on edit user save (AAP-89675) (#3912)
- [`7bc3665345d3`](https://github.com/ansible/ansible-ui/commit/7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8) 2026-12-01 ci: migrate PR automation off pull_request_target (#3934)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `platform-ui` `2026.12.01` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut ships because the ansible-ui pin moved from `66f240e63eaf` to `7bc3665345d3` on `devel` (5 commits). Features: "Add minHeight prop to DataEditor and PageFormDataEditor" (AAP-102995) and "Use the local date as the default custom end date" (AAP-94326). Fixes: "remove correct org on edit user save" (AAP-89675). The rest is test and CI housekeeping (restored overview hosts e2e coverage, migrating PR automation off `pull_request_target`). There are no security fixes, migrations or breaking changes in this range, and the churn is small.

