# Helper Images

- Use the [packaging-helper-images skill](.agents/skills/packaging-helper-images/SKILL.md) for image changes,
  CI failures, and work that spans this repository and the Netdata Agent.
- Use [the image matrix](.github/data/matrices.yaml) to identify active Dockerfiles, platforms, and registries.
  Trace changes through the matching generator and workflow to the Agent consumer.
- Verify the affected target platform and downstream artifact when changing a base image, build dependency,
  or toolchain. Record the image revision or digest and Agent source revision used.
- Treat publishing, workflow dispatch that publishes, and registry tag changes as release operations. Load
  the relevant workflow to determine its effects before running it.
