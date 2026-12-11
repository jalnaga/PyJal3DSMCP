# PyJal3DSMCP

[한국어](README.ko.md) · [Releases](https://github.com/jalnaga/PyJal3DSMCP/releases) · [Changelog](CHANGELOG.md)

PyJal3DSMCP provides command discovery, viewport capture and managed Python libraries for 3ds Max. The Windows x64 release bundle includes the PyJal bridge and the matching Python 3.10 binding for 3ds Max 2024. The external MCP server uses Python 3.13 and MCP SDK 1.x.

## Install a Windows release

Download `PyJal3DSMCP-3.0.0-windows-x64-python3.13.zip` from the [v3.0.0 release](https://github.com/jalnaga/PyJal3DSMCP/releases/tag/v3.0.0). Compare its SHA-256 with the value in the release notes, then extract it to a new directory. The extracted `SHA256SUMS` lists checksums for the files inside the bundle.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\PyJal3DSMCP-3.0.0-windows-x64-python3.13.zip
```

Save your work and close 3ds Max before installing. Open PowerShell in the extracted directory.

```powershell
$wheel = (Get-Item .\pyjal3dsmcp-*-py3-none-any.whl).FullName
uv tool install --python 3.13 --offline --no-index --find-links . $wheel
pyjal3dsmcp-install --client codex --dry-run --json
pyjal3dsmcp-install --client codex --yes
```

Use `pyjal3dsmcp-install --status --json` to inspect the installation, `pyjal3dsmcp-update --wheel <path>` to update, and `pyjal3dsmcp-uninstall --dry-run --json` to preview removal. Use `pyjal3dsmcp-team set <path>` for team configuration.

## Find commands and inspect scenes

Use `list_max_instances` and `select_max_instance` to choose the target, then pass `expected_pid` for scene writes. The default tool list has `run_python`, four instance routing tools, and twelve direct `library_*` calls. Run older scene calls such as `query_scene` through `mx.tools.query_scene(action="overview")` inside `run_python`. Find commands with `mx.find_tools` and `mx.help`. Use `mx.params` and `mx.tools.find_max_reference` to check plugin settings and versioned documentation.

For visual review, run `mx.tools.agent_viewport(action="open")`, capture with `mx.tools.capture_multi_view` and attach the result using `mx.show`. Start with a 768 px long edge. Use the caption to identify the subject, frame and view. A text-only reply or a missing image leaves the visual question open. The first release defers screen-coordinate edits on deforming modifier stacks.

Pass whole frame numbers such as `frames=[0, 18]` for a time strip. Max can temporarily extend the animation range for explicit frames and restores the original range and time after capture. The result includes `frame_ticks` for the labeled tiles. If Max cannot reach a requested time, the strip returns an error without an image.

For color, capture stills in the agent viewport with `shading="smooth"` or `"flat"`. Max processes viewport updates and re-captures the same view. Report displayed color only with an attached image and `caption.color_readiness.status == "ready"` in its `image_evidence`. If color is unverified, check viewport texture display and asset availability before retrying the same view. Texture readiness can remain unverified if the viewport gives no evidence that loading completed.

See the [team library guide](docs/pyjal/DLEL-AGENT-GUIDE.md). The `THIRD_PARTY_NOTICES` file records the imported source and licenses.
