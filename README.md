# ha-fibre-france

<!-- ha-marketplace:exclude-start -->
[![Marketplace](https://img.shields.io/badge/Marketplace-Custom-41BDF5.svg)](https://www.home-assistant.io/integrations/marketplace/)
[![HACS Validation](https://github.com/juju35/ha-fibre-france/actions/workflows/hacs.yml/badge.svg)](https://github.com/juju35/ha-fibre-france/actions/workflows/hacs.yml)
[![Validate](https://github.com/juju35/ha-fibre-france/actions/workflows/validate.yml/badge.svg)](https://github.com/juju35/ha-fibre-france/actions/workflows/validate.yml)
[![Lint](https://github.com/juju35/ha-fibre-france/actions/workflows/lint.yml/badge.svg)](https://github.com/juju35/ha-fibre-france/actions/workflows/lint.yml)
[![Release](https://img.shields.io/github/v/release/juju35/ha-fibre-france)](https://github.com/juju35/ha-fibre-france/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/juju35/ha-fibre-france/blob/main/LICENSE)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/julienstep9)
<!-- ha-marketplace:exclude-end -->

<p align="center"><img src="https://raw.githubusercontent.com/juju35/ha-fibre-france/main/custom_components/fibre_france/brand/icon.png" alt="Fibre France" width="120"></p>

<p align="center">💛 <b>Free and open source.</b> Support my work with a coffee or a <a href="https://github.com/juju35/ha-fibre-france">star on GitHub ⭐</a><br>
<a href="https://buymeacoffee.com/julienstep9"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="36"></a></p>

Fibre coverage of a town in France, from the open data of the Arcep: share of the premises that can be connected, and their number.

[![Open your Home Assistant instance and open a repository inside the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=juju35&repository=ha-fibre-france&category=integration)

## Features

- **The figures of the Arcep** for your town, not for your building: no open service tells it address by address
- **The date of the data**, to know how old the figures are
- **Several towns**: one device per town
- Update every 24 hours; the Arcep publishes every quarter
- 22 languages, diagnostics without personal data

## Prerequisites

- Home Assistant 2025.8.0 or newer
- Outbound access to `comparateurinternet.fr`, which republishes the data of the Arcep
- The INSEE code of the town (not its postcode), such as `75056` or `2A004`

<!-- ha-marketplace:exclude-start -->
## Installation

### Via the Marketplace (recommended)

Click the button below to add the repository directly:

[![Open your Home Assistant instance and open a repository inside the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=juju35&repository=ha-fibre-france&category=integration)

Then click **Install** and restart Home Assistant.

Or manually:

1. Go to **Settings → Marketplace → Add from link**
2. Paste `https://github.com/juju35/ha-fibre-france`
3. Select **Integration** and click **Add**
4. Click **Install** and restart Home Assistant

### Manual

1. Download `fibre_france.zip` from the [latest release](https://github.com/juju35/ha-fibre-france/releases/latest)
2. Extract it into `/config/custom_components/fibre_france/`
3. Restart Home Assistant
<!-- ha-marketplace:exclude-end -->

## Configuration

Go to **Settings → Devices & services → Add integration** and search for **Fibre France**.

Type the INSEE code of the town: 5 characters, different from the postcode. Add the integration again for another town.

### Sensors

| Sensor | Description |
|---|---|
| Fibre coverage | Share of the premises that can be connected, in % |
| Premises with fibre | Their number |
| Premises | Number of homes and businesses of the town |
| Date of the data | End of the quarter of the figures |

## How it works

To be told when the coverage moves, use the sensor in an automation:

```yaml
triggers:
  - trigger: state
    entity_id: sensor.my_town_fibre_coverage
    not_from: [unknown, unavailable]
    not_to: [unknown, unavailable]
actions:
  - action: notify.notify
    data:
      message: "Fibre coverage: {{ trigger.to_state.state }} %"
```

Only the code of the town is sent; the diagnostics do not hold it.

To debug:

```yaml
logger:
  default: warning
  logs:
    custom_components.fibre_france: debug
```

## Development

```bash
pip install -r requirements_test.txt
uvx ruff check .
uvx ruff format --check .
pytest
```

The CI runs the tests on the latest Home Assistant and on 2025.8.0, the oldest supported.

### Releasing

1. Bump `version` in `custom_components/fibre_france/manifest.json` and `VERSION` in `custom_components/fibre_france/const.py`
2. Add a `## <version> - <date>` section at the top of [CHANGELOG.md](https://github.com/juju35/ha-fibre-france/blob/main/CHANGELOG.md)
3. Merge to `main`, then run the **Release** workflow by hand (`gh workflow run release.yml`)

## Translations

The integration follows the language of Home Assistant. Currently supported:

| Language | Code |
|---|---|
| Français | `fr` |
| English | `en` |
| Deutsch | `de` |
| Español | `es` |
| Српски (Serbian, Cyrillic) | `sr` |
| Srpski (Serbian, Latin) | `sr-Latn` |
| Italiano | `it` |
| Nederlands | `nl` |
| Português (Portugal) | `pt` |
| Polski | `pl` |
| Română | `ro` |
| Dansk | `da` |
| Svenska | `sv` |
| Български | `bg` |
| Русский | `ru` |
| Українська | `uk` |
| Magyar | `hu` |
| Slovenčina | `sk` |
| Čeština | `cs` |
| Slovenščina | `sl` |
| Latviešu | `lv` |
| Ελληνικά | `el` |

Contributions for additional languages are welcome!

## License

[MIT](https://github.com/juju35/ha-fibre-france/blob/main/LICENSE)

## Support

If you find this project useful, you can support its development:

<a href="https://buymeacoffee.com/julienstep9"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="50"></a>
