# jewel-with-ui 2026.12.15

Independent component release. Git tag: `jewel-with-ui-v2026.12.15`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/jewel-with-ui:2026.12.15`

## Baked platform-ui

`ghcr.io/flippyboy/awx/platform-ui:2026.12.15`

This release does **not** rebuild platform-ui; it pulls the published UI image above.

## Jewel base image

Built from [`df339ca32a7d`](https://github.com/ansible/jewel/commit/df339ca32a7d2e8c3ef8541c7552926243e2f8d6) with upstream's own Containerfile generator (`scripts/prepare-jewel-context.sh`). The public `ghcr.io/ansible/jewel:latest` image can lag the source.

`docker/jewel/requirements-security.txt` then upgrades packages that upstream still pins at vulnerable versions.

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| jewel | `09ee2b8ef33d via devel` | `df339ca32a7d via devel` | [compare](https://github.com/ansible/jewel/compare/09ee2b8ef33daa579d208d6546e9c52bd137c61c...df339ca32a7d2e8c3ef8541c7552926243e2f8d6) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `jewel` (`devel`)

`09ee2b8ef33d` → `df339ca32a7d` — 7 commits. [compare](https://github.com/ansible/jewel/compare/09ee2b8ef33daa579d208d6546e9c52bd137c61c...df339ca32a7d2e8c3ef8541c7552926243e2f8d6)

- [`d062abeba209`](https://github.com/ansible/jewel/commit/d062abeba20972a96ff69f8b157df5a07a54979f) 2026-12-08 [AAP-105013] Rename changelogs/ to api_changelog/ (#372)
- [`26b30930fca4`](https://github.com/ansible/jewel/commit/26b30930fca416b8ccb1e7fbcf3c9c9d80d1646c) 2026-12-09 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 4262ef8 (#364)
- [`67ac554ec12e`](https://github.com/ansible/jewel/commit/67ac554ec12ecb65ee4027053b917b8059949396) 2026-12-09 Revert "AAP-105004 Run ATF only for runtime path changes (#366)" (#369)
- [`5078a5d83502`](https://github.com/ansible/jewel/commit/5078a5d83502d652fb468ef98e4645545cff02b4) 2026-12-09 AAP-84488 Add configurable CORS policy to gateway API (#373)
- [`e6d91c8a6fdd`](https://github.com/ansible/jewel/commit/e6d91c8a6fdd6913fc7f45bf39458b37c7564e4b) 2026-12-10 NO_JIRA: Update quay.io/aap-ci/tekton-catalog/pipeline/test/aap-api-tests:0.1 Docker digest to 4dc9228 (#377)
- [`df256118d4ed`](https://github.com/ansible/jewel/commit/df256118d4ed5eb4f6cccd7797283a14b508da6d) 2026-12-10 [AAP-103936] Added new fragment for new deprecation headers (#361)
- [`df339ca32a7d`](https://github.com/ansible/jewel/commit/df339ca32a7d2e8c3ef8541c7552926243e2f8d6) 2026-12-14 AAP-105741: Stabilize flaky tests (#376)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `jewel-with-ui` `2026.12.15` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut ships because the jewel pin moved 7 commits along `devel`, and it rebakes the newly published platform-ui 2026.12.15 so the gateway carries the new UI. The notable feature is "AAP-84488 Add configurable CORS policy to gateway API". It is configurable, so check the defaults before relying on it. Other changes are the rename of `changelogs/` to `api_changelog/`, a new changelog fragment for deprecation headers, and CI and test maintenance (tekton digest bumps, flaky test stabilization, and a revert of the ATF runtime-path change). No security fixes, migrations or breaking API changes are listed.

