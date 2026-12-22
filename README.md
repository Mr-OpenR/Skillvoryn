# Skillvoryn

**Turn local documents into reusable AI skills with traceable sources.**

[Download the preview](https://github.com/Mr-OpenR/Skillvoryn/releases) · [Quick start](#start-here) · [AI setup](#ai-tools-and-speech) · [MCP search](#mcp-search) · [Contribute](CONTRIBUTING.md)

Skillvoryn imports PDFs, scans, Office files and source code. Compare revisions, edit the instructions, then export a skill with a reference folder, a source manifest and searchable JSONL. The local workflow runs offline without an account or a model server.

![Skillvoryn Studio showing the source library and editable skill side by side](studio.png)

## Choose a download

Open [Releases](https://github.com/Mr-OpenR/Skillvoryn/releases) and select the ZIP matching your device. The desktop editions include a local server, optional installation scripts and a read-only MCP tool.

| Platform | Package suffix | Verification |
| --- | --- | --- |
| Windows on Intel or AMD | Windows-x64 | Cross-compiled |
| Windows on Arm | Windows-ARM64 | Cross-compiled |
| Mac with Apple silicon | macOS-ARM64 | Cross-compiled |
| Mac with Intel | macOS-x64 | Cross-compiled |
| Linux on Intel or AMD | Linux-x64 | Tested on Linux x64 |
| Linux on Arm | Linux-ARM64 | Cross-compiled |
| Standalone HTML | Browser | Tested in Chromium on Linux |

**Preview 0.1.0** · The desktop packages are unsigned. Save your export before closing the tab. Native HarmonyOS installation is unavailable.

## What you can do

- **Check revisions.** Group duplicate content, compare conflicting filenames and preserve aliases alongside SHA-256 hashes of extracted text.
- **Read scans.** Run English, Arabic or Urdu OCR locally. Verify important numbers and stamps against the originals.
- **Write instructions.** Start with document control, software reference, training or a general workflow. Edit the template or request an optional AI draft.
- **Keep evidence attached.** Give an assistant the full skill ZIP or point an MCP client at a reviewed JSONL export.

## Start here

1. Extract the whole ZIP. Use a current browser with WebAssembly, Web Workers, Web Crypto and JavaScript enabled. Chrome or Edge is recommended based on Chromium testing.
2. On Windows launch Skillvoryn.exe or double-click Install.cmd for a per-user installation and Start menu shortcut. On macOS or Linux run Start.command or use the terminal command `sh Install.command` for per-user installation. If your archive tool removed permissions, run `chmod +x Skillvoryn Start.command Install.command` first. These preview builds have no publisher signature or Apple notarization. Follow your organization's software policy. If blocked, use the browser edition or build from reviewed source.
3. If the browser does not open, use the loopback URL printed in the console. Press Ctrl+C to stop the desktop server. The portable browser edition opens as Skillvoryn.html with no server. It has no provider proxy or MCP process.
4. Click **Load example**. Compare the two sample register revisions. Edit the draft, review flagged versions, then select **Skill ZIP**. Clear the example before adding real data.
5. Select a workflow and enter a short English slug and an accurate trigger description. Choose Settings before importing scanned pages. Select English, Arabic, Urdu or a mixed pair. Blank text layers trigger OCR. Force OCR for mixed images and text where needed.
6. Add local files, a folder, pasted text, or a GitHub repository's downloaded source ZIP. GitHub file imports contact raw.githubusercontent.com on demand. Use only public file URLs. No token is needed. Use saved HTML for other websites.
7. Click source names to verify extracted text. Search across all references. Generate the draft and customize the task steps. Changing the source set or workflow requires regeneration, which replaces your edits after confirmation.
8. Export before closing or refreshing. No project history is saved. Browser download history, model cache and downloaded exports can persist. Removing an entry removes all duplicates with identical normalized content.

## What gets exported

- Skill ZIP holds a slug folder with SKILL.md, references/*.txt, manifest.json and chunks.jsonl. Imported text is included. Do not share it without permission.
- Markdown and Copy give only the instructions. Reference links require the matching folder.
- JSONL contains source, SHA-256 of normalized text, chunk ID and text. Use a compatible importer or adapt your own retrieval pipeline. This is not a fine-tuning dataset.
- Local drafting uses four templates and heading extraction. It does not infer complex procedures or fact-check source statements.

## AI tools and speech

For an OpenAI-compatible service set SKILLVORYN_API to its API base **including** /v1 before launching the executable. Use SKILLVORYN_KEY for a required bearer credential. Keep credentials out of source control and screenshots. The proxy accepts HTTPS or loopback HTTP only. Use the exact model identifier reported by your server in Settings. Only configure an endpoint you trust.

Windows PowerShell for an already running local LM Studio server using the example port:

```powershell
$env:SKILLVORYN_API = "http://127.0.0.1:1234/v1"
.\Skillvoryn.exe
```

macOS / Linux example with an existing local service:

```sh
SKILLVORYN_API=http://127.0.0.1:11434/v1 ./Skillvoryn
```

Generate locally first. AI draft offers a review dialog before applying a suggestion. The optional request includes the task and up to 2,400 characters per reference, capped at 20,000 combined. Later sources may be omitted. Never send sensitive content to an unapproved endpoint. Use Markdown and ZIP for file-based assistants, including compatible Claude or Codex workflows. Review each target's skill format and size limits before installing.

Read aloud selects browser-reported local voices. Install an offline system voice if none is available. For a compatible text-to-speech server select Configured speech provider and set its model and voice IDs. It must accept POST /audio/speech with model, voice, input and response_format and return MP3. Speech and chat share one base URL. The first 3,000 draft characters are read. Provider requests require confirmation. No neural TTS weights are included. MIT models with different runtimes require adapters and individual license checks.

Voice commands load the bundled Vosk English model on demand. Grant microphone access, speak one phrase and pause. Try “generate skill”, “search”, “settings”, “read aloud”, “stop reading” or “stop listening”. Listening ends after 60 seconds. No voice command directly exports files. Recognition accuracy varies. Restart without voice if browser storage, WebAssembly or microphone access is unavailable.

## MCP search

Extract an approved export. Run the executable with the arguments below using your MCP client's stdio configuration. Replace both example paths with absolute paths. Only this JSONL is exposed. Any connected client can retrieve its contents.

```json
{"mcpServers":{"skillvoryn":{"command":"/path/to/Skillvoryn","args":["mcp","/path/to/chunks.jsonl"]}}}
```

The minimal server supports protocol 2025-06-18, initialization, ping, tools/list and tools/call. search_sources takes a nonempty query and returns the first five case-insensitive literal matches, including metadata. Restart to load a new file. Use generated JSONL below 64 MiB. This tool does not embed, rank, write or run documents.

## Compatibility and removal

Desktop downloads cover x64 and ARM64 on Windows, Linux and macOS. Install scripts are optional. Windows installation uses %LOCALAPPDATA%\\Skillvoryn-0.1.0. macOS uses ~/Applications/Skillvoryn 0.1.0. Linux uses ~/.local/share/skillvoryn-0.1.0. Close the server and delete the installed folder and matching shortcut to uninstall. Portable builds can be removed by deleting the extracted directory.

HarmonyOS is a browser compatibility target only. Extract the Browser ZIP, open Skillvoryn.html in a full browser, and test Load example and export. File viewers may block JavaScript, downloads, microphone access or workers. The large inline edition can be memory intensive. If local HTML is restricted, an administrator can serve the web directory on a dedicated trusted HTTPS origin. It includes a service worker for caching after first load. Use correct JavaScript MIME types and serve .gz model files as binary without automatic decompression. No native HAP, signing credentials or verified device support is included.

## Development and GitHub

The source ZIP includes all web assets. Run `python3 prepare_model.py` once before compiling from source to assemble the offline speech model from the included parts. Desktop downloads need no assembly. Use Go 1.27, Node 24 for tests and Python 3.11+ for packaging. No npm install is needed for builds. The npm lock records upstream asset inputs. Local changes to Vosk are described in NOTICES.md.

```sh
python3 prepare_model.py
go test ./...
node --test tests/*.test.cjs
go run .
# after stopping the server
python3 release.py
```

The release script writes six desktop ZIPs, the standalone browser edition and SHA-256 hashes to `dist/`. The build workflow checks source integrity and tests before packaging.

## Project information

- [Release history](CHANGELOG.md) and [test scope and known limits](REVIEW.md)
- [Security and data handling](SECURITY.md)
- [MIT license](LICENSE) for original code and [third-party notices](NOTICES.md) for included software and models

Inspired by [Skill Seekers](https://github.com/yusufkaraaslan/Skill_Seekers). Skillvoryn is an independent project.
