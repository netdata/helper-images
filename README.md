# Netdata helper images

These images provide build and runtime inputs for the Netdata Agent's packaging pipelines. For deployment,
see the [Agent Docker guide](https://github.com/netdata/netdata/blob/master/packaging/docker/README.md).

| Images | Build workflow | Agent consumer |
|---|---|---|
| `netdata/package-builders` | [Package Builders](.github/workflows/package-builders.yml) | [Native DEB/RPM pipeline](https://github.com/netdata/netdata/blob/master/.github/workflows/packaging.yml) |
| `netdata/static-builder` | [Static Builder](.github/workflows/static-builder.yml) | [Makeself launcher](https://github.com/netdata/netdata/blob/master/packaging/makeself/build-static.sh) |
| `netdata/base`, `netdata/builder` | [Base Builder](.github/workflows/base-builder.yml) | [Agent Dockerfile](https://github.com/netdata/netdata/blob/master/packaging/docker/Dockerfile) |
| `netdata/legacy` | [Legacy Images](.github/workflows/legacy.yml) | Base environments for older distributions |

## Image builds and publication

GitHub Actions uses [the image matrix](.github/data/matrices.yaml) to generate PR builds and multi-platform
publication jobs. The upstream repository publishes to Docker Hub, GitHub Container Registry, and Quay on
pushes to `master`, scheduled runs, and manual dispatch. Use the published revision and platform that the
Agent consumer selects.

For development, validation, and cross-repository changes, see the
[helper-image maintainer skill](.agents/skills/packaging-helper-images/SKILL.md).
