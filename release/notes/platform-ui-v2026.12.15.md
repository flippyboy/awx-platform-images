# platform-ui 2026.12.15

Independent component release. Git tag: `platform-ui-v2026.12.15`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/platform-ui:2026.12.15`

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| ansible-ui | `0fb1b822914e via devel` | `0febc78e5fea via devel` | [compare](https://github.com/ansible/ansible-ui/compare/0fb1b822914e535e8f034ff028ce7fd6dac0ac8c...0febc78e5feab23426d8a6e9048a1cea48121b3b) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `ansible-ui` (`devel`)

`0fb1b822914e` → `0febc78e5fea` — 16 commits. [compare](https://github.com/ansible/ansible-ui/compare/0fb1b822914e535e8f034ff028ce7fd6dac0ac8c...0febc78e5feab23426d8a6e9048a1cea48121b3b)

- [`e9ef5ed69ef5`](https://github.com/ansible/ansible-ui/commit/e9ef5ed69ef5aed6e81af658e013979ee2b29015) 2026-12-08 test(awx): match host-list MSW handlers across API prefixes (#4019)
- [`e95352c15ee8`](https://github.com/ansible/ansible-ui/commit/e95352c15ee83e968e6cfeeb253c93e6e7a34ca3) 2026-12-08 test(awx): provide deterministic localStorage in Vitest (#4020)
- [`cb69174dda03`](https://github.com/ansible/ansible-ui/commit/cb69174dda03cc1ff8b4a8c23edb4602da4f3c39) 2026-12-08 Add UI for galaxy_update_on_launch project setting (#3740)
- [`1f3b91b376a7`](https://github.com/ansible/ansible-ui/commit/1f3b91b376a701e28c89f59c7a5a9891e25d27f2) 2026-12-08 fix: persist cleared workflow node job/skip tags (AAP-65215) (#3706)
- [`01e7c0923c65`](https://github.com/ansible/ansible-ui/commit/01e7c0923c659837718bc604bcd4b74ebb65e2d9) 2026-12-09 chore(eslint): promote clean React-effect rules in Vitest tests (#4022)
- [`cf0b5666da5f`](https://github.com/ansible/ansible-ui/commit/cf0b5666da5f5d4e1406f8f104086718dbc9e835) 2026-12-09 test(framework): cover PageFormSingleSelect validation precedence (#4024)
- [`7c95d6c4f5dc`](https://github.com/ansible/ansible-ui/commit/7c95d6c4f5dc41ceb8861c823d12bdbda7a36a09) 2026-12-09 fix(platform): enable custom logo file upload (AAP-65130) (#3908)
- [`065bab6a99e0`](https://github.com/ansible/ansible-ui/commit/065bab6a99e0e04908273c227a7a17db0f6c066b) 2026-12-09 AAP-102151: Include image tag in EE Images podman pull copy (#3932)
- [`434345a0369c`](https://github.com/ansible/ansible-ui/commit/434345a0369cc2fa2e7277fc8fbea940d693f186) 2026-12-09 AAP-102847 Enlarge Variables editor on the Prompt on Launch step (#3923)
- [`6439a933976e`](https://github.com/ansible/ansible-ui/commit/6439a933976ee8fd994cc371e58743e7745b0bc4) 2026-12-10 Fix misleading "Create objects" help text on authenticator form (#3974)
- [`7a6ce04706bf`](https://github.com/ansible/ansible-ui/commit/7a6ce04706bfa935fb95acf473b6a3380718065f) 2026-12-11 AAP-93673: show error toast when duplicate template fails (#3902)
- [`91b1e4f17f1a`](https://github.com/ansible/ansible-ui/commit/91b1e4f17f1a9ae2a204e33164c8c89e26153c5d) 2026-12-11 test: fix shared E2E create actions and fixture setup (#4033)
- [`62d509d3b5f5`](https://github.com/ansible/ansible-ui/commit/62d509d3b5f51da503a950f690d0e354f58ba28b) 2026-12-11 ci: read packaging repository from an Actions variable (#4036)
- [`a90543f712e2`](https://github.com/ansible/ansible-ui/commit/a90543f712e20f496c47b520f356b9d6b4d0473f) 2026-12-11 AAP-85721: Warn before deleting job templates in use by workflows (#3827)
- [`b181a80bfd0b`](https://github.com/ansible/ansible-ui/commit/b181a80bfd0baf8074bdb84ec2e3ef397d71da68) 2026-12-14 chore(deps): bump PatternFly to 6.7 (#4014)
- [`0febc78e5fea`](https://github.com/ansible/ansible-ui/commit/0febc78e5feab23426d8a6e9048a1cea48121b3b) 2026-12-14 test(framework): use accessible queries in form input tests (#3901)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `platform-ui` `2026.12.15` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut ships because the ansible-ui pin moved 16 commits along `devel`. Features include a UI for the `galaxy_update_on_launch` project setting, custom logo file upload on the platform page, a warning before deleting job templates that workflows use, and a larger Variables editor on the Prompt on Launch step. Fixes cover persisting cleared workflow node job/skip tags, an error toast when duplicating a template fails, the "Create objects" help text on the authenticator form, and the image tag in the EE Images podman pull copy. The one change to watch is "chore(deps): bump PatternFly to 6.7", a dependency bump that could cause small visual differences. The rest is test and CI churn. No security fixes, migrations or breaking changes are listed.

