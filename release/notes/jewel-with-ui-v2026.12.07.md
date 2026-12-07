# jewel-with-ui 2026.12.07

Independent component release. Git tag: `jewel-with-ui-v2026.12.07`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/jewel-with-ui:2026.12.07`

## Baked platform-ui

`ghcr.io/flippyboy/awx/platform-ui:2026.12.07`

This release does **not** rebuild platform-ui; it pulls the published UI image above.

## Jewel base image

Built from [`09ee2b8ef33d`](https://github.com/ansible/jewel/commit/09ee2b8ef33daa579d208d6546e9c52bd137c61c) with upstream's own Containerfile generator (`scripts/prepare-jewel-context.sh`). The public `ghcr.io/ansible/jewel:latest` image can lag the source.

`docker/jewel/requirements-security.txt` then upgrades packages that upstream still pins at vulnerable versions.

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| jewel | `eec6b8a9e89c via devel` | `09ee2b8ef33d via devel` | [compare](https://github.com/ansible/jewel/compare/eec6b8a9e89ca29e888e2d4990a9d6f079be295d...09ee2b8ef33daa579d208d6546e9c52bd137c61c) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `jewel` (`devel`)

`eec6b8a9e89c` → `09ee2b8ef33d` — 4 commits. [compare](https://github.com/ansible/jewel/compare/eec6b8a9e89ca29e888e2d4990a9d6f079be295d...09ee2b8ef33daa579d208d6546e9c52bd137c61c)

- [`5912413ba832`](https://github.com/ansible/jewel/commit/5912413ba83252ff19fd5c2df9000346bbe6cdfb) 2026-12-04 AAP-98732: provision dispatcherd Service Broker objects during migrations (#365)
- [`407f27f724ea`](https://github.com/ansible/jewel/commit/407f27f724ea63e950b8bfa7b24b2a7a252334b3) 2026-12-04 Fix autoreload on shared development filesystems (#259)
- [`60e35c3ca2f6`](https://github.com/ansible/jewel/commit/60e35c3ca2f6d6c8160ba8b0dda181f7e7680b93) 2026-12-04 AAP-105004 Run ATF only for runtime path changes (#366)
- [`09ee2b8ef33d`](https://github.com/ansible/jewel/commit/09ee2b8ef33daa579d208d6546e9c52bd137c61c) 2026-12-07 [AAP-104985] Fix flaky single-service migration test (#367)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `jewel-with-ui` `2026.12.07` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut has three triggers: the `jewel` pin moved 4 commits, `docker/jewel/requirements-security.txt` changed (the security group bump, which includes Django 5.2.19 and certifi 2026.11.20), and the gateway rebakes the new `platform-ui` 2026.12.07. The notable upstream change is "AAP-98732: provision dispatcherd Service Broker objects during migrations". It runs as part of the normal migrations, and the commit list shows no manual step. Other commits are "Fix autoreload on shared development filesystems", a CI-only change ("Run ATF only for runtime path changes") and a flaky migration test fix. The baked UI brings the `platform-ui` changes listed in its own notes, including the react-router and vite bumps. The main thing to watch is the new migration on first start.

