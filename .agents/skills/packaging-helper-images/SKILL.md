---
name: packaging-helper-images
description: Change, review, or troubleshoot Netdata helper images. Use for distro builder additions or retirements, DEB/RPM build failures, Alpine or toolchain updates, Agent Docker base and builder images, cross-architecture CI, and missing published tags.
---

# Netdata Helper Images

| Task | Read |
|---|---|
| Add or retire a distro, change native build dependencies, or diagnose a DEB/RPM builder | [Native package builders](native-package-builders.md) |
| Change static builder, toolchain, Docker compilation dependencies, or runtime base packages | [Static and Docker images](static-and-docker.md) |
| Diagnose a PR architecture, compare image platforms, or verify a published tag | [CI and publication](image-ci-and-publication.md) |

Use the [image matrix](../../../.github/data/matrices.yaml) to identify active image definitions. Inspect the
Agent consumer at the revision under test. Record the helper revision, image tag or digest, target platform,
and Agent revision for any result that depends on both repositories.

For changes to Agent package metadata, makeself orchestration, or final image assembly, use the packaging
entries in the [Agent skill index](https://github.com/netdata/netdata/blob/master/AGENTS.md#project-skills).
