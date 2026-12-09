#!/usr/bin/env python3
# Copyright (C) 2026 dhrruvsharma
#
# This file is distributed under the GNU General Public License, version 3
# or (at your option) any later version.
#
# Modified by deadduck-09 for the Noctalia plugin:
# - Removed QuickShell-era code and storage layer
# - Moved data paths into the plugin directory
# - Added plugin-specific endpoints and caching support
#
# Copyright (C) 2026 dhrruvsharma
#
# This file is distributed under the GNU General Public License, version 3
# or (at your option) any later version.
#
# Modified by deadduck-09 for the Noctalia plugin:
# - Removed QuickShell-era code and storage layer
# - Moved data paths into the plugin directory
# - Added plugin-specific endpoints and caching support
#
# Copyright (C) 2026 dhrruvsharma
#
# This file is distributed under the GNU General Public License, version 3
# or (at your option) any later version.
#
# Modified by deadduck-09 for the Noctalia plugin:
# - Removed QuickShell-era code and storage layer
# - Moved data paths into the plugin directory
# - Added plugin-specific endpoints and caching support
#
#!/usr/bin/env python3
import os, sys

import os, sys

# Taken from dhrruvsharma/shell:
#   https://github.com/dhrruvsharma/shell/blob/main/quickshell/scripts/novel_server/main.py
#
# Unmodified from upstream except for this header.
#
# This file is distributed under the GNU General Public License, version 3
# or (at your option) any later version. See the LICENSE file.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from server import run
run()