#!/bin/sh
# Sentry CLI v4 has no standalone Linux ARMv7 or i386 binary.
# Keep the v3 sentry-cli executable and use the checksums from its release assets.
set -eu

sentry_version=3.8.3
# Use the container's package architecture even when uname reports the host CPU.
case "$(dpkg --print-architecture)" in
    amd64)
        sentry_arch=x86_64
        sentry_sha256=121b4e2464352b77a4c6883b0763a04f829c2ac721d10636b005b1f00aeedf4a
        ;;
    arm64)
        sentry_arch=aarch64
        sentry_sha256=6ee731f3234e7c0fc2b427201cb98ef3042159752adb8c7de3c669e4eef2076f
        ;;
    armhf)
        sentry_arch=armv7
        sentry_sha256=3774bf3ae859035510a10ae0457063ec41491e3388f17f58376289df639b25ae
        ;;
    i386)
        sentry_arch=i686
        sentry_sha256=4a87c14db5816d8e2405d5d7b0aa6dd78143b0460e62cad420fc12ab57e49803
        ;;
    *)
        printf '%s\n' 'No pinned Sentry CLI binary for this package architecture' >&2
        exit 1
        ;;
esac

sentry_path=/usr/local/bin/sentry-cli
curl --fail -sSL --connect-timeout 10 --retry 3 --max-time 120 --output "$sentry_path" \
    "https://github.com/getsentry/sentry-cli/releases/download/${sentry_version}/sentry-cli-Linux-${sentry_arch}"
printf '%s  %s\n' "$sentry_sha256" "$sentry_path" | sha256sum --check
chmod 0755 "$sentry_path"
"$sentry_path" --version
