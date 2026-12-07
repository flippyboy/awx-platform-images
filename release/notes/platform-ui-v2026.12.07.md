# platform-ui 2026.12.07

Independent component release. Git tag: `platform-ui-v2026.12.07`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/platform-ui:2026.12.07`

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| ansible-ui | `7bc3665345d3 via devel` | `0fb1b822914e via devel` | [compare](https://github.com/ansible/ansible-ui/compare/7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8...0fb1b822914e535e8f034ff028ce7fd6dac0ac8c) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `ansible-ui` (`devel`)

`7bc3665345d3` → `0fb1b822914e` — 24 commits. [compare](https://github.com/ansible/ansible-ui/compare/7bc3665345d3ac0cba0bcfb9d1113347c8c0a6e8...0fb1b822914e535e8f034ff028ce7fd6dac0ac8c)

- [`096a6aec774e`](https://github.com/ansible/ansible-ui/commit/096a6aec774eef60a153bfa01da43e045e5ca88c) 2026-12-01 ci: raise Node heap for ESLint checks (#3981)
- [`2f73f33fc9a8`](https://github.com/ansible/ansible-ui/commit/2f73f33fc9a83fb937b0fda51f183013d837de8a) 2026-12-02 chore(deps): update konflux references (#3871)
- [`c0ee303bea8f`](https://github.com/ansible/ansible-ui/commit/c0ee303bea8fca39689bdd504d5b97ec03710313) 2026-12-02 refactor(framework): share date range offsets (#3967)
- [`9f6eafbf49c1`](https://github.com/ansible/ansible-ui/commit/9f6eafbf49c1d663cf41708fe1557dd7609fbc07) 2026-12-03 chore(eslint): promote no-reset-all-state-on-prop-change (#3979)
- [`e5e2bb0a5b69`](https://github.com/ansible/ansible-ui/commit/e5e2bb0a5b69a8a0f91b96a302acc7c7962da495) 2026-12-03 AAP-91509 XLAB Update host chart help text to host-touches (#4001)
- [`8967bddc4b0d`](https://github.com/ansible/ansible-ui/commit/8967bddc4b0dee17767791b8587d8c93f0da1a5d) 2026-12-03 fix(awx): create workflow visualization after commit (#3998)
- [`2acd951b0a87`](https://github.com/ansible/ansible-ui/commit/2acd951b0a87025bc7106abcbaf0c2bf58ce5517) 2026-12-03 fix(awx): harden template notification tab access (#3808)
- [`11540cdbbd6f`](https://github.com/ansible/ansible-ui/commit/11540cdbbd6f95ece2f0efd7ebd930bb63fc2a60) 2026-12-03 AAP-103548: clear job template cache after save (#3977)
- [`b0ff22df7b82`](https://github.com/ansible/ansible-ui/commit/b0ff22df7b823f792b64838bfd778a1c345b9a37) 2026-12-04 chore(eslint): promote no-external-store-subscription (#3980)
- [`db9add362ee5`](https://github.com/ansible/ansible-ui/commit/db9add362ee53fd018b93e5d13476b3fcd8b771f) 2026-12-04 [AAP-64496]fix(awx): reduce workflow visualizer node spacing (#3842)
- [`17d63a3e6073`](https://github.com/ansible/ansible-ui/commit/17d63a3e6073f82fc168d7cac4355c8cb2bc0009) 2026-12-04 chore(ci): bump aap-ui-tests bundle after vite preview pipeline (#4721) (#3837)
- [`3938abf3550c`](https://github.com/ansible/ansible-ui/commit/3938abf3550c098e1969474a706f0d65b7cecdc7) 2026-12-04 fix(deps): override fast-uri to 3.1.4 (#3988)
- [`dd2e19cca89c`](https://github.com/ansible/ansible-ui/commit/dd2e19cca89c6d8c8cbfb563080a4d2396a01aa2) 2026-12-04 fix(deps): bump react-router and react-router-dom to 7.18.7 (#4003)
- [`187a3a1d891b`](https://github.com/ansible/ansible-ui/commit/187a3a1d891bf62bbbf434f08bb95c79507db709) 2026-12-04 test(playwright): stabilize live launch and workflow save waits (#3798)
- [`f9dcb6a102aa`](https://github.com/ansible/ansible-ui/commit/f9dcb6a102aac3d84c5f89dac372f16d37e98d45) 2026-12-04 test: Sonar sub-80% coverage — top 100 + large files (2% goal) AAP-101605 (#3919)
- [`8fae7fd70042`](https://github.com/ansible/ansible-ui/commit/8fae7fd70042ba2938517b8d8f2425b063cceed1) 2026-12-04 fix(deps): bump vite to 6.4.6 (#4004)
- [`449a2f9f02f8`](https://github.com/ansible/ansible-ui/commit/449a2f9f02f88abdbe22df594ca1a60315af7838) 2026-12-07 fix(awx): harden credential input source handling (#3968)
- [`7ca326a9027e`](https://github.com/ansible/ansible-ui/commit/7ca326a9027e80826a423d6bfaa29adfff6fd6a9) 2026-12-07 fix(awx): guard optional resource URLs and IDs (#3969)
- [`e83497efef5d`](https://github.com/ansible/ansible-ui/commit/e83497efef5d9fbaf575d53f6e49fc15cf87ffc0) 2026-12-07 XLAB Add bulk selection to async filter selects (#3822)
- [`85a4deb8f472`](https://github.com/ansible/ansible-ui/commit/85a4deb8f472acbc119fdeed4b216fa17ed82422) 2026-12-07 AAP-85026 XLAB Fix cost cards flashing before the grid settles (#4000)
- [`f9e4aa073baf`](https://github.com/ansible/ansible-ui/commit/f9e4aa073bafbe6dab22656ac42e211e1f6e276d) 2026-12-07 AAP-85051 XLAB Explain admin-only cost settings to non-admins (#3971)
- [`97e1545cb98a`](https://github.com/ansible/ansible-ui/commit/97e1545cb98ae9bf66319184269c4f4b2c1864ab) 2026-12-07 test(awx): cover dashboard table empty-state wiring (#3745)
- [`5202d355200a`](https://github.com/ansible/ansible-ui/commit/5202d355200a6cfc353f2124fc10b08dea9f8c03) 2026-12-07 fix: keep Automation Dashboard Export mounted on refresh (AAP-85022) (#3976)
- [`0fb1b822914e`](https://github.com/ansible/ansible-ui/commit/0fb1b822914e535e8f034ff028ce7fd6dac0ac8c) 2026-12-07 test(playwright): stabilize rulebook activation and Controller flows (#4002)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `platform-ui` `2026.12.07` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

This cut follows the `ansible-ui` pin moving 24 commits along `devel`. Security-related dependency updates include "fix(deps): override fast-uri to 3.1.4", "bump react-router and react-router-dom to 7.18.7" and "bump vite to 6.4.6". Fixes include "create workflow visualization after commit", "harden template notification tab access", "harden credential input source handling", "guard optional resource URLs and IDs", "clear job template cache after save" and "keep Automation Dashboard Export mounted on refresh". Features are small: bulk selection in async filter selects and clearer admin-only cost settings messaging for non-admins. The rest is CI, lint and test churn. Nothing in the list suggests a breaking change. The router and vite bumps are the likeliest source of UI regressions, so check navigation and the build after this ships.

