# Image CI and Publication

Use the [workflow table](../../../README.md#netdata-helper-images) to select the image family.
From the helper-images root, with Python 3.10 or later and `ruamel.yaml` available, generate the matrices
and check that the affected workflows consume them. This example uses native package builders.

```bash
python3 .github/scripts/gen-matrix-pkgs.py build
python3 .github/scripts/gen-matrix-pkgs.py pr
python3 .github/scripts/gen-matrix-pkgs.py publish
python3 .github/scripts/test-image-matrices.py
```

- Match the generated PR platform to the actual Buildx `--platform` input. Read per-lane outcomes and skipped
  steps when reporting coverage. The publication jobs take a platform list and publish the generated tags.
- Use the [review workflow](../../../.github/workflows/review.yml) to choose the relevant linters. A local
  Buildx build can exercise one affected platform. For example, from the repository root with a builder that
  supports arm64, build the Leap recipe and load it into the local Docker image store.

```bash
docker buildx build --platform linux/arm64/v8 --load \
  --tag helper-images-local:opensuse16.1-v2 \
  --file package-builders/Dockerfile.opensuse16.1.v2 .
```

- The [publication workflow](../../../.github/workflows/package-builders.yml) shows how pushes to `master`,
  schedules, and `workflow_dispatch` reach publishing in the upstream repository. A manual dispatch in that
  repository can publish images from the selected ref, so confirm the intended ref before dispatching.
- Read the result for the exact tag and platform. A different matrix lane may fail in the same run.
  Inspect the manifest in the registry the Agent workflow or Dockerfile actually uses. Record the digest
  and required platforms as handoff evidence.

```bash
docker buildx imagetools inspect netdata/package-builders:opensuse16.1-v2
```
