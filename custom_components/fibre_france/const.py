"""Constants of the Fibre France integration."""

from typing import Final

DOMAIN: Final = "fibre_france"
VERSION: Final = "1.0.2"
CONF_COMMUNE: Final = "commune_code"

API_URL: Final = "https://comparateurinternet.fr/api/v1/communes/"
ATTRIBUTION: Final = "Arcep, « Ma connexion internet », through Comparateur Internet"
MAX_BYTES: Final = 1024 * 1024
TIMEOUT: Final = 30
