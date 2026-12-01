# Static and Docker Images

| Image change | Trace the Agent consumer |
|---|---|
| Static builder revision, packages, libc, or toolchain | [Makeself launcher](https://github.com/netdata/netdata/blob/master/packaging/makeself/build-static.sh), [CI cache key](https://github.com/netdata/netdata/blob/master/.github/scripts/get-static-cache-key.sh), and [makeself jobs](https://github.com/netdata/netdata/tree/master/packaging/makeself/jobs) |
| Docker build-stage dependencies | The builder stage in the [Agent Dockerfile](https://github.com/netdata/netdata/blob/master/packaging/docker/Dockerfile) |
| Docker runtime libraries and utilities | The base and final stages in the [Agent Dockerfile](https://github.com/netdata/netdata/blob/master/packaging/docker/Dockerfile) and the [Docker workflow](https://github.com/netdata/netdata/blob/master/.github/workflows/docker.yml) |

- Match the version in the consumer to [the helper matrix](../../../.github/data/matrices.yaml) and the selected
  recipe under [static-builder](../../../static-builder/), [builder](../../../builder/), or
  [base](../../../base/). The matrix identifies the recipes that are built and published.
- For a static change, run the real Agent makeself build using the candidate image on affected platforms.
  Check the image the launcher actually selected, and use a cold cache when investigating toolchain or library
  compatibility. Verify the resulting archive with the Agent's artifact checks and a representative runtime
  smoke test.
- For a Docker helper change, build the relevant final Agent image with the candidate input and run its smoke
  checks. Verify Linux variants that select different dependencies. Check build-stage headers separately from
  the shared libraries and utilities used in the runtime image.

## Shared Go bootstrap

The native, static, and Docker builder recipes fetch the
[Go bootstrap script](https://github.com/netdata/netdata/blob/master/packaging/check-for-go-toolchain.sh)
from Agent `master` during builds. Record the script revision used to reproduce a failure along with
the helper image identity.
