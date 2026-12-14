# Changelog

Written by [release-please](https://github.com/googleapis/release-please) from [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) when its release PR is merged; versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html). A skill renamed or removed, or a change to a script's JSON-lines output, is breaking (`feat!:` or a `BREAKING CHANGE:` footer; a minor bump while 0.x). A new skill or check is `feat:` (minor). A change to what a skill tells the agent, or a script fix, is `fix:` (patch). `docs:`, `test:`, `build:`, `ci:` and `chore:` do not cut a release.

## [0.2.0](https://github.com/dmenezesgabriel/engineering-kit/compare/v0.1.0...v0.2.0) (2026-12-14)


### ⚠ BREAKING CHANGES

* Package and repository renamed from agent-harness to engineering-kit; integrations now invoke usage: ekit <command> [args...]

### Features

* add init-doc-framework scaffolder, link/code drift checks, and CI hooks ([b400f25](https://github.com/dmenezesgabriel/engineering-kit/commit/b400f25596efb90a1b76c6734d4e6310de32df99))
* add slice-session and find-doc-drift skills with evals ([360b510](https://github.com/dmenezesgabriel/engineering-kit/commit/360b510cc36161c93fb4ccc3342aba9fa15cd82a))
* **autopilot:** move doc-drift-check to pre-finish finish.checks ([3080f84](https://github.com/dmenezesgabriel/engineering-kit/commit/3080f844ea409d5ebf8b5a75fc9371f349713347))
* **find-doc-drift:** add --rev snapshot audit, --summary footer, and autopilot overlays ([3948e12](https://github.com/dmenezesgabriel/engineering-kit/commit/3948e128a95a9e4ebeeb5d4dedb58c619f1e7435))
* package engineering-kit wheel and ekit CLI ([34c7e16](https://github.com/dmenezesgabriel/engineering-kit/commit/34c7e16b9a68a6e0fc8863117a541b16c0e69a14))


### Bug Fixes

* **doc-framework:** recognize Slice backlog table header ([7d8a63f](https://github.com/dmenezesgabriel/engineering-kit/commit/7d8a63fc017a4f4a4faf1524b8239c1e9b1ce20f))

## v0.1.0 (2026-11-13)

### Features

- 28 skills following the Agent Skills spec. `engineering-mode` routes a feature, bug fix, refactor, or review to the principles and checks; it loads `principle-open-closed` before code adds a case to an existing if/elif chain, switch, or dispatch.
- 20 `principle-*` skills grounded in the books they cite, and `tdd`.
- 6 `find-*` checks (pass-through functions, nested branches, train wrecks, feature envy, swallowed errors, tautological assertions) for Python, TypeScript/JavaScript, Java, and Kotlin.
- Trigger and outcome evals (`evals/triggers/`), with A/B results on devin `swe-2-flash-medium` recorded in the README.
