# Native Package Builders

- The [helper matrix](../../../.github/data/matrices.yaml) and
  [generator](../../../.github/scripts/gen-matrix-pkgs.py) own image revisions and platforms.
  The Dockerfile suffix follows the generated `<distro><version>-<revision>` tag, with a dot before the revision
  in the filename.
- The [Agent distro matrix](https://github.com/netdata/netdata/blob/master/.github/data/distros.yml) owns active
  distro lanes, architectures, package formats, builder revisions, and repository destinations.
  The [Agent packaging workflow](https://github.com/netdata/netdata/blob/master/.github/workflows/packaging.yml)
  derives the helper tag from these fields and pulls it from Docker Hub.
- Read the selected [entrypoint](../../../package-builders/entrypoint.sh) and the
  [DEB](../../../package-builders/cpack-deb.sh) or [RPM](../../../package-builders/cpack-rpm.sh) wrapper for
  build behavior. The wrappers take an Agent checkout mounted at `/netdata`, invoke its
  [native build script](https://github.com/netdata/netdata/blob/master/packaging/build-package.sh), and return
  packages under `artifacts/` in that checkout. Omit a TTY in automation so a failed build returns an error
  instead of opening the interactive debugging shell.
- For a Go toolchain change, trace the [shared Go bootstrap](static-and-docker.md#shared-go-bootstrap).

## Add or change a builder

1. Compare the nearest supported release and image family. Check the upstream distro image and package names
   for each requested architecture. Follow repository and dependency selection through the real package
   manager transaction, including conflicts with preinstalled packages and architecture-specific dependencies.
   Preserve the first failure status in chained commands.
2. Update the Dockerfile and image matrix together. Compare the intended platforms and tag with the Agent
   package lanes. For distro additions, check the separate
   [repo-config workflow](https://github.com/netdata/netdata/blob/master/.github/workflows/repoconfig-packages.yml),
   which runs on the distro base image.
3. Build the candidate and run the relevant Agent native package build on each affected platform when feasible.
   Inspect the emitted package metadata, then install and smoke-test representative packages in a disposable
   environment matching the distro. A builder has development dependencies that can hide missing runtime packages.
4. Verify the published tag and platform entries in the registry the Agent actually pulls before enabling
   a new Agent lane. Attach the exact image and Agent revisions and the package build and install evidence
   to the two changes.

## Retire a builder

Check active and retained Agent platform entries and consumers on supported branches before retiring an image.
Coordinate the active matrix and support changes with the Agent
[platform policy](https://github.com/netdata/netdata/blob/master/packaging/PLATFORM_SUPPORT.md) and
[EOL workflow](https://github.com/netdata/netdata/blob/master/.github/workflows/platform-eol-check.yml).
Check for remaining references before removing a Dockerfile, matrix row, or shared support file.
