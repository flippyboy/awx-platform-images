# platform-ui 2026.11.30

Independent component release. Git tag: `platform-ui-v2026.11.30`.

Generated from pin delta (`pins.prev.yaml` → `pins.yaml`).

## Image

`ghcr.io/flippyboy/awx/platform-ui:2026.11.30`

## Upstream pins (relevant)

| Upstream | Previous | New | Link |
|----------|----------|-----|------|
| ansible-ui | `ba68849e3337 via devel` | `66f240e63eaf via devel` | [compare](https://github.com/ansible/ansible-ui/compare/ba68849e33371727efc6099231c0644248f0efc1...66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e) |

**1** relevant upstream pin(s) changed.

## Upstream commits

Changes on the development branch since the previous pin. This is the changelog for the release.

### `ansible-ui` (`devel`)

`ba68849e3337` → `66f240e63eaf` — 8 commits. [compare](https://github.com/ansible/ansible-ui/compare/ba68849e33371727efc6099231c0644248f0efc1...66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e)

- [`028247b0134d`](https://github.com/ansible/ansible-ui/commit/028247b0134df8f363fa50515f168ffb1f9c15b5) 2026-11-25 Update node-forge to 1.4.1 for CVE-2026-118779 (#3910)
- [`c968363ce1bc`](https://github.com/ansible/ansible-ui/commit/c968363ce1bc9e401576d5c12c62b61e237318fd) 2026-11-25 fix: show credential on ad hoc job details (AAP-95407) (#3699)
- [`f520d78adcff`](https://github.com/ansible/ansible-ui/commit/f520d78adcffb6ff1e62f29551e3e99839655537) 2026-11-25 test(platform): drop i18n suppression from org team columns test (#3868)
- [`7b069ca0acd7`](https://github.com/ansible/ansible-ui/commit/7b069ca0acd72a0ca483044bd3f569c163bc3e4d) 2026-11-25 fix: use exact name filter for Hub task management (AAP-99022) (#3874)
- [`2f8b48a4bfcd`](https://github.com/ansible/ansible-ui/commit/2f8b48a4bfcdb03406da9546cf9a232d6bcf95ed) 2026-11-25 fix(awx): show host checkboxes for constructed inventories (AAP-93628) (#3911)
- [`434f6718dd25`](https://github.com/ansible/ansible-ui/commit/434f6718dd25717f571da9a5d0ce79a731502a7e) 2026-11-25 chore(deps-dev): update node-forge in Hub Insights (#3900)
- [`5baa0ae3810d`](https://github.com/ansible/ansible-ui/commit/5baa0ae3810db5b73992b79003e790b235722f65) 2026-11-26 test(awx): add Playwright smoke tests for automation dashboard leaderboards (AAP-91527) (#3887)
- [`66f240e63eaf`](https://github.com/ansible/ansible-ui/commit/66f240e63eaf21a3bc63d5d26dc81b38ceb1ec3e) 2026-11-26 AAP-103514 XLAB Use a generic success message when applying template defaults (#3951)

## Operator handoff

Publishing this image dispatches `images-released` on `awx-platform-operator`.
That workflow pins `platform-ui` `2026.11.30` (tag + digest) and cuts the
next operator calendar release. Other component pins stay put.

## Notes

Updated platform-ui to the latest ansible-ui devel tip. Includes security update for node-forge (CVE-2026-118779), several UI fixes for credentials, filters, inventories, and new smoke tests.
