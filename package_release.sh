#!/usr/bin/env bash
set -euo pipefail

# Package the repository into a deployable tarball including Docker artifacts.
OUT=it-assist-bot-release-$(date +%Y%m%d%H%M%S).tar.gz
echo "Creating release archive: ${OUT}"
tar --exclude='.git' --exclude='node_modules' -czf ${OUT} .
echo "Release package created: ${OUT}"
