# HASIORNIK LABS — Naming Convention

| Field | Value |
|---|---|
| Document ID | HL-STD-004 |
| Version | 1.0.0 |
| Stage | 4.4 — Naming Convention |
| Date | 2026-12-20 |
| Document status | APPROVED — ACCEPTED NAMING CONVENTION BASELINE |
| Owner | HASIORNIK LABS |
| Scope | Organization-wide |
| Language | English primary; Polish supplementary |

This standard consolidates decisions NC-001 through NC-013. The owner formally
accepted version 1.0.0 on 2026-12-20 as the organization's naming baseline. It does not authorize
renaming existing projects or changing platform configuration.

## 1. Purpose

Establish consistent, descriptive and portable technical names across HASIORNIK
LABS projects without overriding mandatory technology conventions or breaking
existing interfaces.

## 2. Scope

This standard covers repositories, projects, user-facing product names, Python
packages, application identifiers, namespaces, Arduino and ESP32 firmware,
files, directories, generated artifacts, and repository classification. It
applies to software, embedded systems, electronics, robotics and supporting
engineering resources. Branding remains governed by the
[Brand Identity Guidelines](../../brand/BRAND_IDENTITY_GUIDELINES.md).

## 3. Terminology

| Term | Format | Example |
|---|---|---|
| kebab-case | Lowercase words separated by hyphens | `device-manager` |
| snake_case | Lowercase words separated by underscores | `device_manager` |
| PascalCase | Joined words with capitalized initials | `DeviceManager` |
| camelCase | Joined words, starting with lowercase | `readDistance` |
| UPPER_SNAKE_CASE | Uppercase words separated by underscores | `MAX_DISTANCE_CM` |
| Reverse DNS | Dot-separated identifier based on the organization domain | `com.hasiornik.devicemanager` |
| Title Case | Readable display name, with established acronyms retained | ESP32 Device Manager |

The words MUST and MUST NOT describe mandatory rules; SHOULD describes a
recommended default that may be departed from with a documented reason; MAY
describes an optional choice. Examples illustrate the convention and are not
instructions to rename existing projects.

## 4. General naming principles

- Technical names MUST be English, descriptive and unambiguous (NC-002).
- Technical identifiers MUST avoid spaces and diacritics unless the target
  platform requires otherwise. Use the character set and case required by the
  applicable technology.
- Keep established acronyms such as ESP32, USB and UART in display names.
- Names MUST NOT contain a release version or transient development stage
  unless they identify an intentionally versioned artifact, release or
  separately managed snapshot (NC-013).
- Verify name availability, portability and case-insensitive collisions before
  adopting a new name. Avoid reserved words and platform-reserved filenames.
- Do not duplicate the organization name unnecessarily within organization-owned
  repository names.
- Technology-specific requirements take precedence over generic defaults;
  documented compatibility exceptions take precedence over renaming.

## 5. Repository naming conventions (NC-001)

Use `kebab-case` with ASCII lowercase letters and digits, separating words by
single hyphens. The normal repository pattern is
`^[a-z0-9]+(?:-[a-z0-9]+)*$`.

| Intended repository name | Purpose |
|---|---|
| `esp32-device-manager` | ESP32 device-management project |
| `arduino-pill-reminder` | Arduino-based reminder |
| `device-monitor` | Device monitoring application |
| `experiment-esp32-ble` | Independently managed experiment |

Include a platform name only when it is relevant to the project's identity.
Do not add `dev`, `final`, `production`, or a version to a normal product
repository name. Functional prefixes defined in section 11 are exceptions.
GitHub-defined special repository names such as `.github` and
`hasiornik-labs.github.io` remain unchanged.

## 6. Product and application naming (NC-003, NC-013)

Assign a readable display name and stable technical identifiers appropriate to
the technologies actually used by the product.

| Element | Illustrative value |
|---|---|
| Brand | HASIORNIK LABS |
| Product display name | ESP32 Device Manager |
| Project slug | `esp32-device-manager` |
| Repository | `esp32-device-manager` |
| Application identifier, if applicable | `com.hasiornik.esp32devicemanager` |
| Python distribution, if applicable | `esp32-device-manager` |
| Python import package, if applicable | `esp32_device_manager` |
| CLI command, if provided | `esp32-device-manager` |
| Release version, separately managed | `0.1.0` |

Display names MUST follow Title Case while retaining official technology names
and established acronyms. Keep release versions separate from permanent
identifiers using the project's applicable versioning scheme. A product does
not need to implement every identifier type in the table.

## 7. Python naming conventions (NC-004, NC-005)

| Element | Convention | Example |
|---|---|---|
| Distribution name | kebab-case | `esp32-device-manager` |
| Import package | snake_case | `esp32_device_manager` |
| Module | snake_case | `serial_transport.py` |
| Class | PascalCase | `SerialTransport` |
| Function or variable | snake_case | `read_distance` |
| Constant | UPPER_SNAKE_CASE | `DEFAULT_BAUD_RATE` |
| Test module | test_*.py | `test_serial_transport.py` |
| CLI command | kebab-case | `esp32-device-manager` |

The distribution name identifies an installable distribution; the import name
is a valid Python identifier. They are distinct and need not be identical.
Python distribution lookup normalizes case and the common separators, so check
availability using the normalized name before public publication [1, 2].
A public distribution MAY use a `hasiornik-` prefix to reduce name conflicts.
Do not apply such a prefix retroactively without migration approval.

Example configuration:

```toml
[project]
name = "esp32-device-manager"
version = "0.1.0"

[project.scripts]
esp32-device-manager = "esp32_device_manager.cli:main"
```

```python
from esp32_device_manager import SerialTransport
```

The example is illustrative, not a requirement to add a CLI or a new Python
namespace package. Follow established Python project conventions and PEP 8 [3]
where applicable.

## 8. Application identifiers and namespaces (NC-006, NC-007)

The organization root namespace MUST remain `com.hasiornik`. For new
applications supporting reverse-DNS identifiers, use
`com.hasiornik.<product>`, with lowercase alphanumeric segments starting with
a letter. Use concise, unique product segments; do not insert hyphens or
spaces. The organization convention is deliberately stricter than some
platforms' allowable characters.

| Use | Example |
|---|---|
| Android or compatible desktop application | `com.hasiornik.esp32devicemanager` |
| Reminder application | `com.hasiornik.pillreminder` |
| Development variant, when required | `com.hasiornik.esp32devicemanager.dev` |
| Debug variant, when required | `com.hasiornik.esp32devicemanager.debug` |

Development and debug suffixes are optional and used only when independently
identifiable installations are needed and the platform supports them.
Published application identifiers MUST remain stable; review any exception
for installation and upgrade compatibility. In Android projects, normally
keep the application ID and source namespace aligned and explicitly define
the application ID [4].

Languages with native namespace syntax MUST use that syntax. For C++,
`hasiornik::device_manager` is an appropriate nested namespace; do not use
dots in a C++ namespace. Example (C++17 syntax):

```cpp
namespace hasiornik::device_manager {
    // Implementation.
}
```

Use equivalent nested namespace declarations when targeting an older C++
standard. A reverse-DNS identifier does not require renaming a Python import
package or adding a namespace feature to firmware.

## 9. Firmware naming conventions (NC-008)

For Arduino and ESP32 projects, use the repository convention in section 5
and the native Arduino/C++ conventions below.

| Element | Convention | Example |
|---|---|---|
| Firmware root in a monorepo | Fixed architecture directory | `firmware/` |
| PlatformIO configuration | Tool-required filename | `platformio.ini` |
| PlatformIO environment | snake_case | `arduino_nano`, `esp32_dev` |
| Main implementation | Conventional filename | `main.cpp` |
| Source and header files | snake_case | `distance_sensor.cpp`, `distance_sensor.h` |
| C++ class | PascalCase | `DistanceSensor` |
| C++ function or variable | camelCase | `readDistance` |
| Named C++ constant | UPPER_SNAKE_CASE | `TRIGGER_DISTANCE_CM` |

PlatformIO environment names MUST be unique within the project and reflect
the intended board or build variant. Keep tool-provided board IDs unchanged
and select the real hardware configuration independently of the environment
name. PlatformIO permits the selected naming format [5]. Keep its `src/`,
`include/` and `test/` conventions when the project's configuration uses them.

Example monorepo structure:

```text
arduino-pill-reminder/
├── firmware/
│   ├── platformio.ini
│   ├── include/
│   │   └── distance_sensor.h
│   ├── src/
│   │   ├── main.cpp
│   │   └── distance_sensor.cpp
│   └── test/
├── docs/
├── hardware/
└── README.md
```

For Arduino IDE sketches, the primary `.ino` file MUST have the same stem as
its sketch directory [6]. The organization default for new sketch stems is
`snake_case`, for example `pill_reminder/pill_reminder.ino`.
Respect Arduino's reserved names and sketch filename restrictions.

These examples do not replace the approved project architecture, board
selection, build configuration or existing firmware structure.

## 10. File and directory naming (NC-009, NC-013)

Use `snake_case` for newly created generic technical filenames and
directories, with conventional lowercase file extensions. Use established
directory conventions such as `src/`, `docs/`, `config/`, `tools/`,
`tests/`, and tool-required alternatives such as `test/`.

| File or directory | Example |
|---|---|
| Documentation | `system_architecture.md` |
| Configuration | `hardware_config.json` |
| Python script | `build_windows.py` |
| Technical directory | `device_manager/` |
| PowerShell command-style script | `Initialize-Arduino.ps1` |
| Environment variable | `SERIAL_PORT_ARDUINO_NANO_01` |

Retain established community and tool-required names, including
`README.md`, `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`,
`CODE_OF_CONDUCT.md`, `SECURITY.md`, `AGENTS.md`, `VERSION`,
`CMakeLists.txt`, `platformio.ini`, `pyproject.toml`, and `.gitignore`.
PowerShell command-style scripts SHOULD follow the Verb-Noun convention
consistent with PowerShell command naming [7].

Generated report filenames SHOULD use
`<report_type>_<identifier>_<YYYYMMDD_HHMMSS>.<extension>`, for example
`report_0.9.2.2.5_20261220_083000.md`. A project MUST document its timestamp
timezone and handle potential same-second collisions when relevant. Existing
accepted report schemas and externally required release-artifact naming take
precedence. Versioned release artifacts MAY include the released version;
permanent repository and product identifiers MUST NOT.

## 11. Repository classification (NC-010, NC-011)

| Repository type | Naming pattern | Example |
|---|---|---|
| Production or normal product | `<project>` | `esp32-device-manager` |
| Dedicated experiment | `experiment-<name>` | `experiment-esp32-ble` |
| Proof of concept | `poc-<name>` | `poc-device-discovery` |
| Template | `template-<name>` | `template-python-desktop` |
| Library | `lib-<name>` | `lib-device-protocol` |
| Archived original | Existing name | `arduino-pill-reminder` |
| Separate archival copy | `archive-<name>` | `archive-serial-tool` |

Use these prefix patterns for repositories intentionally created for the
corresponding purpose. Do not change names merely because a normal project
moves between lifecycle stages. A standalone experiment or proof of concept
becoming a product requires an explicit migration decision.

Use GitHub Topics to describe technology and purpose, for example
`arduino`, `esp32`, `python`, `firmware`, `robotics`, `platformio`,
`production`, `experimental` and `proof-of-concept`. Apply only relevant
topics and maintain lifecycle topics when the repository's status changes.

Retire an existing repository using GitHub's archive feature rather than
automatically renaming it [8]. Before archiving, review outstanding work and
record its maintenance status and successor, if any. An archive prefix is
reserved for a separately created archival copy.

## 12. Exceptions

Platform-required names, official technology identifiers and inherited public
interfaces take precedence over generic defaults.

The accepted brand asset naming baseline, including
`hasiornik-labs-primary-dark.svg`, remains governed by the Brand Identity
Guidelines. Existing uppercase document names, versioned brand release
artifacts and filenames required by external systems are not renamed by this
standard.

Record additional exceptions in the relevant project documentation with the
affected name, reason, scope and owner approval.

## 13. Legacy project migration policy (NC-012)

This standard is mandatory for new applicable names after formal acceptance.
Existing repository names, package names, application IDs, namespaces,
paths and externally consumed interfaces are retained until a separate,
approved migration is undertaken.

Before any migration:

1. Inventory affected identifiers and dependencies.
2. Assess clone URLs, remotes, CI/CD, GitHub Pages and domain integrations,
   imports, package and application consumers, release artifacts, links,
   scripts and documentation.
3. Propose a compatibility and communication plan, validation steps and
   rollback strategy.
4. Obtain owner approval.
5. Perform the migration under the relevant project's branch and PR process.

No existing repository or identifier is renamed by Stage 4.4.

## 14. Compliance and acceptance criteria

Use this review checklist for new projects and applicable new names.

| Decision | Verification criterion |
|---|---|
| NC-001 | New ordinary repository names follow kebab-case. |
| NC-002 | Technical names are clear, English and portable. |
| NC-003 | Product display names use Title Case and retained acronyms. |
| NC-004 | Python distribution names follow kebab-case. |
| NC-005 | Python import names and modules follow snake_case. |
| NC-006 | The root namespace remains com.hasiornik. |
| NC-007 | Supported application IDs use reverse DNS. |
| NC-008 | Firmware names follow the Arduino/C++/PlatformIO rules. |
| NC-009 | Generic new technical paths follow snake_case or a documented exception. |
| NC-010 | Functional prefixes and topics reflect repository purpose. |
| NC-011 | Archival preserves the original name unless separately approved. |
| NC-012 | Legacy identifier migrations require explicit approval. |
| NC-013 | Permanent identifiers remain independent of releases. |

Check the applicable requirements during project creation and PR review.
Record any exceptions in the relevant documentation. The organization
branch model remains `devel` for work and integration to `main` via Pull
Request. Stage 4.4 defines the naming standard only; automated enforcement,
branch protection and legacy migration are separate work items.

## 15. References

- [1] [Python Packaging User Guide — Distribution package vs. import package](https://packaging.python.org/en/latest/discussions/distribution-package-vs-import-package/)
- [2] [Python Packaging User Guide — Names and normalization](https://packaging.python.org/en/latest/specifications/name-normalization/)
- [3] [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [4] [Android Developers — Configure the app module](https://developer.android.com/build/configure-app-module)
- [5] [PlatformIO — Configuration environment sections](https://docs.platformio.org/en/stable/projectconf/sections/env/index.html)
- [6] [Arduino CLI — Sketch specification](https://docs.arduino.cc/arduino-cli/sketch-specification/)
- [7] [Microsoft Learn — Approved verbs for PowerShell commands](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands)
- [8] [GitHub Docs — Archiving repositories](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories)

## 16. Revision history

| Version | Date | Status | Description |
|---|---|---|---|
| 1.0.0 | 2026-12-20 | APPROVED — ACCEPTED NAMING CONVENTION BASELINE | Initial organization-wide naming standard for Stage 4.4, formally accepted by the owner. |
