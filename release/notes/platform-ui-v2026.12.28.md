# platform-ui 2026.12.28

Independent component release. Git tag: `platform-ui-v2026.12.28`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/platform-ui:2026.12.28`

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| ansible-ui | `5867ac17c4b0 via devel` | `65d8ae637f0e via devel` | [compare](https://github.com/ansible/ansible-ui/compare/5867ac17c4b046bd36e0cb3553f70f3f4eaccbab...65d8ae637f0e418451546156444161b7e283cb08) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `ansible-ui` (`devel`)

`5867ac17c4b0` → `65d8ae637f0e` — 3 commits. [compare](https://github.com/ansible/ansible-ui/compare/5867ac17c4b046bd36e0cb3553f70f3f4eaccbab...65d8ae637f0e418451546156444161b7e283cb08)

- [`2c179305df84`](https://github.com/ansible/ansible-ui/commit/2c179305df8439b68f62334d7483a6f5f068f9d6) 2026-12-22 Add e2e coverage for OAuth application PKCE Required field (#3406)
- [`cbcecf3bd79f`](https://github.com/ansible/ansible-ui/commit/cbcecf3bd79fddd93007020865dcd399af7b69b0) 2026-12-23 fix(awx): preserve empty kind filter for standard inventories (AAP-101072) (#3883)
- [`65d8ae637f0e`](https://github.com/ansible/ansible-ui/commit/65d8ae637f0e418451546156444161b7e283cb08) 2026-12-23 AAP-102729 Fix authenticator type filter reported as type instead of type__in in query (#3931)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `platform-ui` `2026.12.28` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut exists because the ansible-ui pin moved to a new devel tip (3 commits). Fixes: "fix(awx): preserve empty kind filter for standard inventories (AAP-101072)" and "AAP-102729 Fix authenticator type filter reported as type instead of type__in in query" both correct list-filter query handling. The remaining commit, "Add e2e coverage for OAuth application PKCE Required field", is test-only. There are no security items, migrations or breaking changes, and the churn is small.

