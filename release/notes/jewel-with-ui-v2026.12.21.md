# jewel-with-ui 2026.12.21

Independent component release. Git tag: `jewel-with-ui-v2026.12.21`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/jewel-with-ui:2026.12.21`

## Baked platform-ui

`ghcr.io/flippyboy/awx/platform-ui:2026.12.21`

This release does **not** rebuild platform-ui; it pulls the published UI image above.

## Jewel base image

Built from [`ea22cb3083a7`](https://github.com/ansible/jewel/commit/ea22cb3083a746e825847f3d668ed3cd4b4ace6d) with upstream's own Containerfile generator (`scripts/prepare-jewel-context.sh`). The public `ghcr.io/ansible/jewel:latest` image can lag the source.

`docker/jewel/requirements-security.txt` then upgrades packages that upstream still pins at vulnerable versions.

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| jewel | `df339ca32a7d via devel` | `ea22cb3083a7 via devel` | [compare](https://github.com/ansible/jewel/compare/df339ca32a7d2e8c3ef8541c7552926243e2f8d6...ea22cb3083a746e825847f3d668ed3cd4b4ace6d) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `jewel` (`devel`)

`df339ca32a7d` → `ea22cb3083a7` — 5 commits. [compare](https://github.com/ansible/jewel/compare/df339ca32a7d2e8c3ef8541c7552926243e2f8d6...ea22cb3083a746e825847f3d668ed3cd4b4ace6d)

- [`ae2ce9d67edd`](https://github.com/ansible/jewel/commit/ae2ce9d67eddd9ddd68ed17db9c7f2172ce2aa25) 2026-12-16 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 173e728 (#379)
- [`dc9d8521a915`](https://github.com/ansible/jewel/commit/dc9d8521a9152796b14ba2312c7d3f4ba689ea7e) 2026-12-17 ci: consume ansible/actions workflows via api-contract-stable tag (#378)
- [`2353e8ed0250`](https://github.com/ansible/jewel/commit/2353e8ed0250ec45d122edc0f2d76178743268b7) 2026-12-17 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 5e62717 (#383)
- [`ebf024bf966f`](https://github.com/ansible/jewel/commit/ebf024bf966fb696172f95daf807634acbed2460) 2026-12-17 AAP-55604 Explicitly configure downstream TLS versions (#375)
- [`ea22cb3083a7`](https://github.com/ansible/jewel/commit/ea22cb3083a746e825847f3d668ed3cd4b4ace6d) 2026-12-18 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to d751645 (#385)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `jewel-with-ui` `2026.12.21` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut follows the jewel pin moving 5 commits along `devel`, and rebakes the new platform-ui 2026.12.21 so the gateway ships the updated UI. The one functional upstream change is "AAP-55604 Explicitly configure downstream TLS versions", a security-relevant hardening that could affect connections to downstream services that only support older TLS versions. The other commits are CI changes (consuming ansible/actions workflows via the `api-contract-stable` tag) and Tekton test image digest bumps. No migrations or removed settings appear in the commit list. Check gateway-to-service connectivity after rollout because of the TLS change.

