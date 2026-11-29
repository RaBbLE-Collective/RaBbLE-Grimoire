#!/usr/bin/env bash
# spells/publish-rc.sh: retired S373. Release candidates are cut by release.sh
# on the Episode branch (genesis/0.1.x), not on rc/v* branches.
echo "publish-rc.sh is retired. Use: bash spells/release.sh rc <member> <version> [--go]" >&2
exit 1
