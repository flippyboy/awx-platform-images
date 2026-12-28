# jewel-with-ui 2026.12.28

Independent component release. Git tag: `jewel-with-ui-v2026.12.28`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/jewel-with-ui:2026.12.28`

## Baked platform-ui

`ghcr.io/flippyboy/awx/platform-ui:2026.12.28`

This release does **not** rebuild platform-ui; it pulls the published UI image above.

## Jewel base image

Built from [`e37d349f8dea`](https://github.com/ansible/jewel/commit/e37d349f8dea7795781b4f56cc193efd2c0485fd) with upstream's own Containerfile generator (`scripts/prepare-jewel-context.sh`). The public `ghcr.io/ansible/jewel:latest` image can lag the source.

`docker/jewel/requirements-security.txt` then upgrades packages that upstream still pins at vulnerable versions.

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| jewel | `ea22cb3083a7 via devel` | `e37d349f8dea via devel` | [compare](https://github.com/ansible/jewel/compare/ea22cb3083a746e825847f3d668ed3cd4b4ace6d...e37d349f8dea7795781b4f56cc193efd2c0485fd) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `jewel` (`devel`)

`ea22cb3083a7` → `e37d349f8dea` — 2 commits. [compare](https://github.com/ansible/jewel/compare/ea22cb3083a746e825847f3d668ed3cd4b4ace6d...e37d349f8dea7795781b4f56cc193efd2c0485fd)

- [`9ab39f677006`](https://github.com/ansible/jewel/commit/9ab39f677006eb6d03360aa413ccdbe8a66c7c3d) 2026-12-21 [AAP-105609] Import role assignments through the DAB pipeline (#386)
- [`e37d349f8dea`](https://github.com/ansible/jewel/commit/e37d349f8dea7795781b4f56cc193efd2c0485fd) 2026-12-22 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 0251eb5 (#387)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `jewel-with-ui` `2026.12.28` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut follows the jewel pin moving to a new devel tip (2 commits) and rebakes the newly released platform-ui 2026.12.28 so the gateway ships the updated UI. The one functional upstream change is "[AAP-105609] Import role assignments through the DAB pipeline", a feature that changes how role assignments are imported and is worth watching in gateway behavior. The other commit only updates a Tekton test pipeline image digest and does not affect the image. The commit list shows no removed settings or manual migration steps, and the churn is small.

