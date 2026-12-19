"""Build the ZIP for OpenAI's plugin portal.

OpenAI needs two files that the Claude directory refuses inside the plugin
folder: the Codex manifest, which names the MCP settings file, and the MCP
server's OAuth block (extensions.com.openai.auth). They live in codex/, and
this puts them in the ZIP. Codex installs from this repository without them,
because it also reads .claude-plugin/plugin.json.

Run from the repository root: python3 codex/build-zip.py
"""
import json, pathlib, subprocess, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "goalwrighte-codex.zip"
files = subprocess.run(["git", "ls-files", "plugins/goalwrighte"], cwd=root,
                       capture_output=True, text=True, check=True).stdout.split()
contents = {str(pathlib.Path(f).relative_to("plugins/goalwrighte")): root / f for f in files}
contents[".mcp.json"] = root / "codex/mcp.json"
contents[".codex-plugin/plugin.json"] = root / "codex/plugin.json"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for name, src in sorted(contents.items()):
        z.write(src, name)

with zipfile.ZipFile(out) as z:
    assert '"com.openai"' in z.read(".mcp.json").decode(), "OAuth block missing"
    versions = {d: json.loads(z.read(f"{d}/plugin.json"))["version"]
                for d in (".claude-plugin", ".codex-plugin", ".antigravity-plugin")}
    assert len(set(versions.values())) == 1, f"manifest versions differ: {versions}"
print(out)
