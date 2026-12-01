# jewel-with-ui 2026.12.01

Independent component release. Git tag: `jewel-with-ui-v2026.12.01`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/jewel-with-ui:2026.12.01`

## Baked platform-ui

`ghcr.io/flippyboy/awx/platform-ui:2026.12.01`

This release does **not** rebuild platform-ui; it pulls the published UI image above.

## Jewel base image

Built from [`eec6b8a9e89c`](https://github.com/ansible/jewel/commit/eec6b8a9e89ca29e888e2d4990a9d6f079be295d) with upstream's own Containerfile generator (`scripts/prepare-jewel-context.sh`). The public `ghcr.io/ansible/jewel:latest` image can lag the source.

`docker/jewel/requirements-security.txt` then upgrades packages that upstream still pins at vulnerable versions.

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| jewel | `eec6b8a9e89c via devel` | `eec6b8a9e89c via devel` | (unchanged) |

**0** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `jewel` (`devel`)

Unchanged at `eec6b8a9e89c`.

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `jewel-with-ui` `2026.12.01` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut rebakes the gateway so it ships the new `platform-ui` 2026.12.01 image, as the weekly automation does after every `platform-ui` cut. The jewel pin is unchanged at `eec6b8a9e89c`, so there are no upstream gateway changes. The only difference from 2026.11.30 is the baked UI, which brings the DataEditor `minHeight` prop, the local-date default for custom end dates, and the edit-user organization fix. Nothing in this release is risky.

