#!/usr/bin/env bash
# Install only against a verified accepted manifest on this host.
set -euo pipefail
if [[ $# != 2 || $EUID != 0 || ! $2 =~ ^[[:xdigit:]]{64}$ ]]; then
    echo 'Usage (root): install-checker.sh ACCEPTED_RELEASE_JSON SHA256' >&2
    exit 2
fi
here=$(dirname "$(realpath "$0")")
base=/var/lib/ntp-fleet
install -d -o root -g root -m 0755 "$base"
if [[ -e $base/active ]]; then
    echo 'An upgrade is active' >&2
    exit 1
fi
credential=/etc/ntp-release-check/apprise-password
if [[ -L ${credential%/*} || $(stat -c '%u:%g:%a' "${credential%/*}") != 0:0:700 ||
! -f $credential || -L $credential || $(stat -c '%u:%g:%a' "$credential") != 0:0:600 ]]; then
    echo 'Stage the host-specific root-only sender credential before installation' >&2
    exit 1
fi
CREDENTIALS_DIRECTORY=/etc/ntp-release-check python3 -IB "$here/release_check.py" --verify-sender
candidate=$(mktemp "$base/.accepted.XXXXXXXX")
trap 'rm -f -- "$candidate"' EXIT
install -o root -g root -m 0644 "$1" "$candidate"
python3 -IB "$here/release_check.py" --verify-inputs "$candidate" "$2"
if [[ -e $base/accepted.json ]] && ! cmp -s "$candidate" "$base/accepted.json"; then
    echo 'Accepted release differs; reconcile before checker installation' >&2
    exit 1
fi
mv -T "$candidate" "$base/accepted.json"
install -o root -g root -m 0755 "$here/release_check.py" /usr/local/libexec/ntp-release-check.py
for unit in ntp-release-check.service ntp-release-check.timer; do
    install -o root -g root -m 0644 "$here/$unit" "/etc/systemd/system/$unit"
done
systemctl daemon-reload
systemctl enable --now ntp-release-check.timer
