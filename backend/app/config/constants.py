"""
Copyright (C) 2025 Alexey Cluster <cluster@cluster.wtf>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""


"""Constants and default values for the application"""

import os
import sys

# Port configuration
INTERNAL_WG_PORT = 65535  # Any
DEFAULT_CLIENT_OBFUSCATOR_PORT = 13255  # Any
API_PORT = 5000  # Flask API server port

# File paths
EXTERNAL_IP_FILE = "/etc/external_ip.txt"
WG_OBFUSCATOR_CONFIG_FILE = "/etc/wg-obfuscator.conf"

# Timeouts
HANDSHAKE_TIMEOUT = 180  # seconds

# Default credentials
DEFAULT_ADMIN_USERNAME = "admin"
DEFAULT_ADMIN_PASSWORD = "admin"

# Client name constraints. Names end up in generated config files, HTTP headers
# and metric labels, so control characters and config syntax are not allowed.
CLIENT_NAME_MAX_LENGTH = 64
CLIENT_NAME_FORBIDDEN_CHARS = '[]#"\\/'

# Enable/disable authentication for debugging
AUTH_ENABLED = os.getenv("AUTH_ENABLED", "true").lower() == "true"

# Verbosity levels
# wg-obfuscator accepts only ERROR, WARN, INFO, DEBUG, TRACE (see its config.c)
VERBOSITY_LEVELS = ["ERROR", "WARN", "INFO", "DEBUG", "TRACE"]
DEFAULT_VERBOSITY_LEVEL = "INFO"
# Legacy spellings that may still be stored in the database or sent by old API clients
VERBOSITY_ALIASES = {"WARNING": "WARN", "WARNINGS": "WARN", "ERRORS": "ERROR"}


def normalize_verbosity(level):
    """Return the wg-obfuscator spelling of a verbosity level (e.g. WARNING -> WARN)."""
    if not isinstance(level, str):
        return level
    value = level.strip().upper()
    return VERBOSITY_ALIASES.get(value, value)

# Masking types
MASKING_TYPES = ["NONE", "STUN"]  # and AUTO
DEFAULT_MASKING_TYPE = "NONE"
MASKING_TYPES_NAMES = {
    "NONE": "None",
    "STUN": "STUN",
    "AUTO": "Auto",
}

# Token expiration
TOKEN_EXPIRES_IN = 86400  # 24 hours in seconds

# Application version (with 'v' prefix)
# Add backend directory to path to import version
backend_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)
from version import VERSION
APP_VERSION = f"v{VERSION}"

# Default WireGuard configuration
DEFAULT_WG_CONFIG = {
    "subnet": "10.6.13",
    "wan_interface": "eth0",
    "wg_interface": "wg0",
    "own_ip": 1,
    "enabled": True,
    "obfuscation": True,
    "allow_clean": False,
    "verbosity_level": DEFAULT_VERBOSITY_LEVEL,
    "masking_type": DEFAULT_MASKING_TYPE,
    "masking_forced": False,
}

