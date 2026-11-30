# jewel-with-ui 2026.11.30

Independent component release. Git tag: `jewel-with-ui-v2026.11.30`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/jewel-with-ui:2026.11.30`

## Baked platform-ui

`ghcr.io/flippyboy/awx/platform-ui:2026.11.30`

This release does **not** rebuild platform-ui; it pulls the published UI image above.

## Jewel base image

Built from [`eec6b8a9e89c`](https://github.com/ansible/jewel/commit/eec6b8a9e89ca29e888e2d4990a9d6f079be295d) with upstream's own Containerfile generator (`scripts/prepare-jewel-context.sh`). The public `ghcr.io/ansible/jewel:latest` image can lag the source.

`docker/jewel/requirements-security.txt` then upgrades packages that upstream still pins at vulnerable versions.

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| jewel | `0438448e3787 via devel` | `eec6b8a9e89c via devel` | [compare](https://github.com/ansible/jewel/compare/0438448e3787ca26ae31a16ebd527f1b2ef152e8...eec6b8a9e89ca29e888e2d4990a9d6f079be295d) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `jewel` (`devel`)

`0438448e3787` → `eec6b8a9e89c` — 1 commits. [compare](https://github.com/ansible/jewel/compare/0438448e3787ca26ae31a16ebd527f1b2ef152e8...eec6b8a9e89ca29e888e2d4990a9d6f079be295d)

- [`eec6b8a9e89c`](https://github.com/ansible/jewel/commit/eec6b8a9e89ca29e888e2d4990a9d6f079be295d) 2026-11-25 AAP-98732: Add MS SQL Server support for AAP Gateway (#354)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `jewel-with-ui` `2026.11.30` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

Updated jewel-with-ui to bake the new platform-ui 2026.11.30 and the latest jewel devel tip (adds MS SQL Server support for AAP Gateway). Built from source since components.jewel.build is true.
