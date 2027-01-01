# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog] and this project adheres to [Semantic Versioning].

<!--
GitHub MD Syntax:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

Highlighting:
https://docs.github.com/assets/cb-41128/mw-1440/images/help/writing/alerts-rendered.webp

> [!NOTE]
> Highlights information that users should take into account, even when skimming.

> [!IMPORTANT]
> Crucial information necessary for users to succeed.

> [!WARNING]
> Critical content demanding immediate user attention due to potential risks.
-->

## [In Development] - Unreleased

<!--
Section Order:

### Added
### Fixed
### Changed
### Deprecated
### Removed
### Security
### Miscellaneous
-->

<!-- Your changes go here -->

### Changed

- Use AA template tag for Django SRI compatibility

## [3.2.0] - 2026-12-07

### Removed

- Support for Python 3.11

## [3.1.3] - 2026-11-03

### Changed

- Type hinting improved
  - Move type hinting imports into an `if TYPE_CHECKING` block and into
    `__lazy_modules__` for Python 3.15 later on
- Translations updated

## [3.1.2] - 2026-10-06

### Changed

- Translations updated

## [3.1.1] - 2026-08-03

### Changed

- Translations updated

## [3.1.0] - 2026-07-09

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5.2.0 or newer!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version; otherwise, an update to Alliance Auth will be pulled in unsupervised.

### Changed

- Migrated to Alliance Auth proxy models for `Permission`, `User` and `Group`

## [3.0.1] - 2026-07-06

### Added

- Support for Python 3.14

### Changed

- Translations updated

## [3.0.0] - 2026-06-07

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version, otherwise an update to Alliance Auth will be pulled in unsupervised.

### Removed

- Support for Alliance Auth v4

## [2.8.0] - 2026-06-02

### Fixed

- Grammar - no space before ellipsis

### Changed

- Providers are now modular
- Translations updated

## [2.7.3] - 2026-05-05

### Changed

- Translations updated

### Miscellaneous

- Ready for Alliance Auth v5

## [2.7.2] - 2026-02-03

### Changed

- Translations updated

## [2.7.1] - 2026-01-05

### Changed

- Translations updated

## [2.7.0] - 2025-12-02

### Changed

- Translations updated

### Removed

- `allianceauth-app-utils` as dependency

## [2.6.2] - 2025-11-04

### Fixed

- Django `makemessages` doesn't seem to recognize f-strings anymore

### Changed

- Translations updated

## [2.6.1] - 2025-09-02

### Changed

- Switch to Terser for JavaScript compression
- Translations updated

## [2.6.0] - 2025-08-14

### Changed

- Use AA framework JS functions
- Minimum requirements
  - Alliance Auth >= 4.9.0
- Translations updated

## [2.5.3] - 2025-08-08

### Changed

- JS translation handling improved
- Fetch API usage refactored

### Removed

- App CSS in favor of Bootstrap 5 classes

## [2.5.2] - 2025-08-04

### Changed

- Translations updated

## [2.5.1] - 2025-07-08

### Changed

- Translations updated

### Removed

- Unused constants

## [2.5.0] - 2025-06-03

### Changed

- Translations updated

### Removed

- Cache breaker for static files. Doesn't work as expected with `django-sri`.

## [2.4.3] - 2025-05-05

### Changed

- Translations updated

## [2.4.2] - 2025-04-23

### Added

- Docker install instructions to [README.md](https://github.com/ppfeufer/aa-discord-announcements#docker-installation)

### Changed

- Switch to Fetch API instead of XMLHttpRequest to get the dropdown information

## [2.4.1] - 2025-04-09

### Fixed

- Spelling (It's EVE time, not Eve time)

## [2.4.0] - 2025-03-14

### Changed

- Test coverage improved
- Use native fetch API instead of outdated AJAX
- CSS cleanup
- Python code refactored and simplified/optimized

## [2.3.1] - 2025-03-06

### Changed

- Templatetag code improved
- Translations updated

## [2.3.0] - 2025-02-06

### Changed

- Use `django-sri` for Subresource Integrity hashes
- Minimum requirements
  - Alliance Auth >= 4.6.0
- Make ajax call URLs an internal URLs
- Set own user agent for dhooks-lite

## [2.2.2] - 2024-12-14

### Added

- Python 3.13 to the test matrix

### Changed

- Translations updated

## [2.2.1] - 2024-11-01

### Changed

- Italian translation improved
- Ukrainian translation improved

## [2.2.0] - 2024-09-16

### Changed

- Dependencies updated
  - `allianceauth`>=4.3.1
- Japanese translation improved
- Lingua codes updated to match Alliance Auth v4.3.1

## [2.1.0] - 2024-07-27

### Added

- Prepared Czech translation for when Alliance Auth supports it

### Changed

- Chinese translation improved
- French translation improved
- Japanese translation improved

### Removed

- Support for Python 3.8 and Python 3.9

## [2.0.2] - 2024-06-03

### Changed

- Chinese translations updated

## [2.0.1] - 2024-05-16

### Changed

- Translations updated

## [2.0.0] - 2024-03-16

> [!NOTE]
>
> **This version needs at least Alliance Auth v4.0.0!**
>
> Please make sure to update your Alliance Auth instance **before**
> you install this version, otherwise an update to Alliance Auth will
> be pulled in unsupervised.

### Added

- Compatibility to Alliance Auth v4
  - Bootstrap 5
  - Django 4.2

### Fixed

- Grammar in some translatable strings

### Removed

- Compatibility to Alliance Auth v3

## [2.0.0-beta.1] - 2024-02-18

> [!NOTE]
>
> **This version needs at least Alliance Auth v4.0.0b1!**
>
> Please make sure to update your Alliance Auth instance **before**
> you install this version, otherwise an update to Alliance Auth will
> be pulled in unsupervised.

### Added

- Compatibility to Alliance Auth v4
  - Bootstrap 5
  - Django 4.2

### Fixed

- Grammar in some translatable strings

### Removed

- Compatibility to Alliance Auth v3

## [1.4.2] - 2023-09-26

> [!NOTE]
>
> **This is the last version compatible with Alliance Auth v3.**

### Fixed

- Capitalization of translatable strings

### Changed

- Translations improved and updated
- Test suite updated

## [1.4.1] - 2023-09-02

### Changed

- Korean translation improved

## [1.4.0] - 2023-08-29

### Added

- Korean translation

## [1.3.0] - 2023-08-15

### Added

- Spanish translation

## [1.2.4] - 2023-08-13

### Fixed

- Bootstrap CSS fix

### Changed

- Translations updated

## [1.2.3] - 2023-07-30

### Added

- Bootstrap CSS fix
- Footer to promote help with the app translation

### Changed

- Ukrainian translation improved

## [1.2.2] - 2023-07-16

### Added

- Hint for Discord Markdown formatting in announcement text field re-added, this
  time it is translatable

### Removed

- Pseudo plural from help texts in the models

## [1.2.1] - 2023-06-19

### Added

- Translations to Django Admin Backend

### Changed

- English grammar improved
- Translations improved

### Removed

- Non-translatable string from the announcement form

## [1.2.0] - 2023-04-24

### Changed

- Russian translation updated
- Moved the build process to PEP 621 / pyproject.toml

## [1.1.0] - 2023-04-16

### Added

- Russian translation

## [1.0.0] - 2023-04-13

### Added

- German translation

## [0.0.2] - 2022-09-18

### Added

- Hint text to the "Announcement Text" field with a link to Discord Markdown

### Removed

- Deprecated attributes from `style` and `script` tags

## [0.0.1] - 2022-08-08

### Added

- First public version

<!-- Links -->

[0.0.1]: https://github.com/ppfeufer/aa-discord-announcements/commits/v0.0.1 "v0.0.1"
[0.0.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v0.0.1...v0.0.2 "v0.0.2"
[1.0.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v0.0.2...v1.0.0 "v1.0.0"
[1.1.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.0.0...v1.1.0 "v1.1.0"
[1.2.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.1.0...v1.2.0 "v1.2.0"
[1.2.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.2.0...v1.2.1 "v1.2.1"
[1.2.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.2.1...v1.2.2 "v1.2.2"
[1.2.3]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.2.2...v1.2.3 "v1.2.3"
[1.2.4]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.2.3...v1.2.4 "v1.2.4"
[1.3.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.2.4...v1.3.0 "v1.3.0"
[1.4.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.3.0...v1.4.0 "v1.4.0"
[1.4.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.4.0...v1.4.1 "v1.4.1"
[1.4.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.4.1...v1.4.2 "v1.4.2"
[2.0.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.4.2...v2.0.0 "v2.0.0"
[2.0.0-beta.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v1.4.2...v2.0.0-beta.1 "v2.0.0-beta.1"
[2.0.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.0.0...v2.0.1 "v2.0.1"
[2.0.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.0.1...v2.0.2 "v2.0.2"
[2.1.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.0.2...v2.1.0 "v2.1.0"
[2.2.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.1.0...v2.2.0 "v2.2.0"
[2.2.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.2.0...v2.2.1 "v2.2.1"
[2.2.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.2.1...v2.2.2 "v2.2.2"
[2.3.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.2.2...v2.3.0 "v2.3.0"
[2.3.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.3.0...v2.3.1 "v2.3.1"
[2.4.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.3.1...v2.4.0 "v2.4.0"
[2.4.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.4.0...v2.4.1 "v2.4.1"
[2.4.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.4.1...v2.4.2 "v2.4.2"
[2.4.3]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.4.2...v2.4.3 "v2.4.3"
[2.5.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.4.3...v2.5.0 "v2.5.0"
[2.5.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.5.0...v2.5.1 "v2.5.1"
[2.5.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.5.1...v2.5.2 "v2.5.2"
[2.5.3]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.5.2...v2.5.3 "v2.5.3"
[2.6.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.5.3...v2.6.0 "v2.6.0"
[2.6.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.6.0...v2.6.1 "v2.6.1"
[2.6.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.6.1...v2.6.2 "v2.6.2"
[2.7.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.6.2...v2.7.0 "v2.7.0"
[2.7.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.7.0...v2.7.1 "v2.7.1"
[2.7.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.7.1...v2.7.2 "v2.7.2"
[2.7.3]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.7.2...v2.7.3 "v2.7.3"
[2.8.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.7.3...v2.8.0 "v2.8.0"
[3.0.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v2.8.0...v3.0.0 "v3.0.0"
[3.0.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.0.0...v3.0.1 "v3.0.1"
[3.1.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.0.1...v3.1.0 "v3.1.0"
[3.1.1]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.1.0...v3.1.1 "v3.1.1"
[3.1.2]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.1.1...v3.1.2 "v3.1.2"
[3.1.3]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.1.2...v3.1.3 "v3.1.3"
[3.2.0]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.1.3...v3.2.0 "v3.2.0"
[in development]: https://github.com/ppfeufer/aa-discord-announcements/compare/v3.2.0...HEAD "In Development"
[keep a changelog]: http://keepachangelog.com/ "Keep a Changelog"
[semantic versioning]: http://semver.org/ "Semantic Versioning"
