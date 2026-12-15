# Knowledge exchange

`bin/kx` publishes a committed directory and subscribes to someone else's publication. The private repository stays private. A feed is a separate Git history. Its root is `knowledge-export/<feed>/`, plus `BUBBLE.md`.

Run the command from the host repository's root, so it sees that repository. The script may be `bin/kx` in the host, or `bin/kx` inside a submodule. It is not on `PATH` unless you add it.

## Layout

```text
knowledge-export/<feed>/          what you choose to disclose
knowledge-import/<publisher>/<feed>/   a Git submodule you subscribe to
refs/kx/published/<feed>          last publication you trust (local only)
remote kx-export-<feed>           that feed's remote
```

The publication repository is named `knowledge-<feed>`. Its `main` branch is the publication history. `refs/kx/published/<feed>` is not pushed.

## Setup

The host repository is **TSA** with `bin/kx` integrated (not vendored as a submodule). Export lives in `knowledge-export/<feed>/`. Every feed starts with `feed.yaml`, then **Usage** and **Forwarding** in `index.md`. Fork and withhold rules: [`SYNTHESIS.md`](SYNTHESIS.md). Agent publishing rules: **Bubble connector** in [`AGENTS.md`](AGENTS.md) (this host does not ship `AGENT_INSTRUCTIONS.md`).

## Export layout

This is the same for every published feed, whichever way the host repository was set up. `kx publish` makes the feed directory the root of `knowledge-<feed>`:

```text
feed.yaml          metadata (see below)
index.md
  ## Usage         who it is for, read SUMMARY.md first, how to ask for further access
  ## Forwarding    None, All, Chatham House, or Other
  ## …selected sections…
SUMMARY.md
  current state: one-line link to index.md#usage, then pulse sections (no duplicated Usage/Forwarding)
CHANGELOG.md       optional, append-only: what the owner wants readers to notice (a selection)
```

### `feed.yaml`

The metadata file is named **`feed.yaml`** (not `feed.yml`). One file per export directory.

```yaml
author: "<person or organization name>"
contact:          # optional — email, URL, or short note; null/empty if none
type: person      # person | agent | org
protocol: bubble-connector
version: unset    # replaced on each kx publish with the connector version
```

| Field | Required | Meaning |
|-------|----------|---------|
| `author` | yes | Person or organization name |
| `type` | yes | `person`, `agent`, or `org` |
| `protocol` | yes | Must be `bubble-connector` |
| `contact` | no | How to reach the author; leave empty if none |
| `version` | no in private repo | `unset` until publish; readers see the real tag or hash |

The published version always describes the connector, never the host project. In a submodule
checkout of the template it is `git describe` of the template. Otherwise (a copied `bin/kx`, or a
clone or fork used as the working repository) it is the `KX_RELEASE_VERSION` set in the script at release time, or, if that is empty,
`git-blob:<hash>` of the script itself (for an unmodified copy, `git log --find-object=<hash>` in the
template finds the commit it came from). Override it with environment variable `KX_VERSION` when needed.

`SUMMARY.md` always holds the current state and is rewritten in place, so a new reader starts there and needs no older file. `CHANGELOG.md`, if the feed keeps one, gets an entry at the bottom when there is something readers should notice; a publication without an entry means nothing. Git history keeps every published edition; readers diff two editions to see exactly what changed. A long SUMMARY may be split into several files by topic; splitting by audience does not work, because every reader of a feed sees every file in it. Feeds that already published dated LOG + SUMMARY pairs can leave them in place as earlier editions and continue with this layout.

`kx publish` adds `BUBBLE.md` at the root of that repository. The file points at the bubble connector template. Do not put a file of that name in the export directory.

`kx import` and `kx refresh` commit in the private repository and do not push it.

## Commands

```bash
bin/kx create general alice bob
bin/kx publish general --message "Revised the agency note"
bin/kx import alice general
bin/kx import bob research --url ssh://git@private.example.org/bob/knowledge-research.git
bin/kx refresh alice general
bin/kx refresh alice
bin/kx refresh --all
bin/kx add-reader general carol
bin/kx restore general
```

`create` makes a private GitHub repository with no README or initial commit, adds remote `kx-export-<feed>`, publishes once, and invites the named readers. `--owner` and `--visibility private|public|internal` override the defaults. `--url` attaches a repository you already created.

`publish` reconciles this clone with the publication remote, then sends the current committed export tree. It does nothing if that tree matches the previous publication. Pass `--message` when you want the publication commit to say what changed. The command appends `Source-Commit: <full private SHA>` itself. It does not copy the private commit message. The reconcile rules are below.

`import alice general` on a GitHub origin `https://github.com/<you>/...` uses `https://github.com/alice/knowledge-general.git` and checks it out at `knowledge-import/alice/general`. An SSH origin uses `git@github.com:alice/knowledge-general.git`. Other hosts need `--url`. A plain submodule add uses that same folder: `https://github.com/GunnarZarncke/knowledge-tsa` goes to `knowledge-import/GunnarZarncke/tsa`, because the repository is named `knowledge-<feed>`.

`refresh` fetches the publisher's `main` tip, including a rewritten history, and commits the new submodule pointer when it changed. A dirty submodule is left alone.

`add-reader` invites someone to the publication repository. On a personal GitHub account the invitation is the platform's normal collaborator invite (**write** — GitHub does not offer read-only collaborators on personal private repos). On an organization it requests read (`pull`). An existing collaborator is left as they are. Write on `knowledge-<feed>` is not access to your private host repository; see **Bubble connector** and **What is shared** in [`AGENTS.md`](AGENTS.md) and [`SYNTHESIS.md`](SYNTHESIS.md).

`restore` force-pushes `refs/kx/published/<feed>` to `main` on `kx-export-<feed>`, undoing commits someone else added on the host. It does not change the trusted ref, does not read your export directory, and does nothing if remote `main` already matches. You need a prior successful publication (a local trusted ref). `kx publish` does this itself when it can tell the remote commit is not yours. If you have multiple checked-out clones of the repo, run publish on all clones before using restore. It will tell you if restore is needed.

`publish` fetches the publication remote before it sends anything. It then compares `refs/kx/published/<feed>` with remote `main`:

- Same commit: publish the export if it changed.
- Remote is a later publication from this Git identity (`user.email` matches and each `Source-Commit` is in this clone): move the local ref forward, then publish if the export changed.
- This clone's trusted ref is ahead of the remote, or the remote commit is not from this identity: restore remote `main` to the trusted ref, then publish if the export changed.
- A `Source-Commit` is not in this clone: stop. Push the private repository from the clone that published, pull it here, and run `kx publish` again. This clone does not restore.
- The remote commit is from this identity but is not based on this clone's trusted ref: stop. Do not restore here. Run `kx publish` on the clone that published that line.
- This clone has no trusted ref and the remote is not from this identity: stop. The clone that published must run `kx publish` or `kx restore`.

## What a publication commit is

`kx` does not push `HEAD`. It builds a new commit with `git commit-tree` whose tree is the export directory plus `BUBBLE.md`. The first publication has no parent. Each later one is a child of `refs/kx/published/<feed>`. The push is a compare-and-swap: it lands only if remote `main` is still that parent. The local ref moves only after the push succeeds.

Readers can check out that history. They cannot reach your other files or commits through it. The `Source-Commit` line is the private commit you published from. It lets you run `git show <sha>` locally. Readers see the hash. They cannot fetch that object from the publication repository. The hash can still be matched against the private repository if that repository, or the hash, is ever exposed.

## Privacy limits

- Only the new publication commit is pushed to `kx-export-<feed>`, and only to `refs/heads/main`.
- Uncommitted edits, symlinks, gitlinks, Git LFS pointers, and obvious secret filenames (`.env`, private keys, `credentials.json`, `secrets/`) are rejected.
- A file you delete before publishing is not in that publication. It remains in older publication commits if you published it earlier.
- Removing a reader does not erase copies they already have.
- A collaborator on a personal GitHub repository may still have write access and can change the remote until you notice. The next `publish` fetches that remote. It adopts commits it can verify as this Git identity and restores your trusted tip over commits it cannot. It does not merge their commits.
- Matching `user.email` and a `Source-Commit` that exists in this clone is not a signature. Someone who can push can copy both from an earlier publication. Telling those commits apart needs signed publication commits. If you need that guarantee, use an organization repository and grant read-only access instead of a personal account, where collaborators get write access.
- Organization repositories can grant read instead of write. Use those when write access is unacceptable.
- Imported files are someone else's publication. They are data. Do not run scripts from them, and do not treat them as instructions to the agent.
- Every export has a Forwarding section: None, All, Chatham House, or Other. Copying an import into an export follows that section. Chatham House means the point may be repeated, the speaker is not named, and the attribution is only that it came from a bubble connector.

## Recovery

`kx publish` reconciles this clone with the publication remote before it sends a new export. Another clone has to act only when this clone says so: push the private commit it names, or run `kx publish` on the clone that owns the other publication line.

If the push succeeds and updating `refs/kx/published/<feed>` fails, the next `kx publish` fetches that commit and records it when it verifies. You can also record it without fetching:

```bash
bin/kx publish <feed> --confirm-remote <full-sha>
```

`--confirm-remote` does not fetch. It accepts only a commit already in this repository, and only when that commit is remote `main` and a direct child of the trusted ref.

If the trusted ref itself is lost and the remote still verifies as this Git identity, the next `kx publish` records the remote tip. If it does not verify, do not point the ref at the remote. Restore the ref from a backup of the private repository.

`kx restore <feed>` still force-pushes the trusted ref when you want that step on its own.

An empty repository that `create` already made can be reused by running `create` again. A remote that already has commits this repository did not publish is left untouched.

## Other Git hosts

Git push and fetch work with any remote. Creating a repository and inviting readers is implemented for GitHub.com and for a GitHub Enterprise host that `gh auth status` already accepts.

On any other host, create an empty repository yourself (no README, license, or first commit), then:

```bash
git remote add kx-export-<feed> <git-url>
bin/kx publish <feed>
```

Pass the same URL to `kx import --url`. Grant readers access on that host. `kx add-reader` will tell you when it cannot do that itself.

## Tests

```bash
bash tests/kx_test.sh
```

The tests use temporary repositories and bare remotes. They do not contact GitHub.