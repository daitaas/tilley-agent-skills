# Claude Code plugin distribution (sourced research dump)

Researched on: Monday, 7 December 2026.

Scope: official primary sources only (Claude Code docs at `code.claude.com`, plus the separate claude.ai directory page at `claude.com` so it is not confused with Claude Code install). This is a sourced dump of what those pages say about distributing a Claude Code plugin. It is not a playbook. It does not open the private repo, the zip, or the S3 object.

The names in the question, used below only as labels when a documented command shape is filled in: private repo `daitaas/tilley-agent-skills`, marketplace name `daitaas`, plugin `tilley-skills`, zip URL `https://files.farmtilley.com/agent-skills/claude/tilley-plugin.zip` (the question states this is `s3://datanac-public-files/agent-skills/claude/tilley-plugin.zip` and is not public-read). Those names are not claims that a file in the repo already matches.

Method: start at `https://code.claude.com/docs/llms.txt`, fetch the plugin pages named in the question, then follow the first-party links those pages cite for `--plugin-dir`, `--plugin-url`, git URL install, zip, private hosts, and auth. Cite the exact URL that owns each claim, with the heading or command. Where a page is silent, say silent. Where two pages do not say the same thing, quote both and flag it. Do not add a distribution path the pages do not describe.

---

## Fetch status

### Fetched (usable)

Markdown twins (`.md`) were fetched for the `code.claude.com` pages. Each response includes the docs index banner that points back at `llms.txt`.

| URL | Notes |
| --- | --- |
| https://code.claude.com/docs/llms.txt | Page index. Used to find the follow-on pages below. Not every link in the index was fetched. |
| https://code.claude.com/docs/en/plugins/publish.md | Choose how to distribute. Own marketplace, no marketplace, Anthropic directory. |
| https://code.claude.com/docs/en/plugins/create.md | Develop without a marketplace. `--plugin-dir`, `--plugin-url`, `~/.claude/skills/`. |
| https://code.claude.com/docs/en/plugins/create-marketplace.md | `marketplace.json`, relative `source`, add and install commands. |
| https://code.claude.com/docs/en/plugins/host-marketplace.md | Hosts, private git, archive download limits, Authenticate archive downloads. |
| https://code.claude.com/docs/en/plugins/marketplace-reference.md | Source types, `archive`, `headers`, path rules for `..`. |
| https://code.claude.com/docs/en/plugins/install.md | Add a marketplace, private marketplace, install commands. |
| https://code.claude.com/docs/en/plugins/cli-reference.md | Flags that load a plugin for one session. |
| https://code.claude.com/docs/en/plugins/loading.md | `@inline`, `@skills-dir`, zip extracted to a temp directory, paths that escape the plugin. |
| https://code.claude.com/docs/en/plugins/manifest-reference.md | Path rules. Skill paths must stay inside the plugin root. |
| https://code.claude.com/docs/en/plugins/components.md | `skills/` under the plugin root. `..` is not a skill path form on this page. |
| https://code.claude.com/docs/en/plugins/troubleshooting.md | Archive sha256 failure, URL marketplace relative paths, `disableSideloadFlags`. Silent on 401. |
| https://code.claude.com/docs/en/github-enterprise-server.md | Plugin marketplaces on GHES. Git credentials, not HTTP zip auth. |
| https://claude.com/docs/plugins/submit | claude.ai directory submission. Not a Claude Code install command. |

### Requested starting URLs that failed

None. Every URL in the question's fetch list returned a page.

### Not fetched

The rest of `llms.txt` (skills authoring, MCP, settings reference, org managed-settings page, and the rest). Claims below are limited to the pages in the table.

### Not found on the pages fetched

- The strings Cognito, S3, CloudFront, `files.farmtilley.com`, `datanac-public-files`, signed URL, presigned, private bucket, and `401`.
- A status code, `Authorization` header, `Cookie`, or login redirect on `--plugin-url`.
- A command that installs a plugin from a git URL with no marketplace and no local checkout.
- A statement that a zip URL which returns 401, or which redirects to a login page, is a supported install.

---

## 1. Direct answer

The publish page's table under **Choose how to distribute** has three rows: **No marketplace**, **Your own marketplace**, and **Anthropic's directory**. An HTTP(S) zip URL is not a row.

Of the three routes in the question:

1. **Your own marketplace is supported.** The catalog is `.claude-plugin/marketplace.json` in a git repository or other host. The repository can be private. Anyone who can clone it can install. For a plugin at that repository's root, the documented entry source is `"./"`. Updates are on request. Auto-update is off until a user or an admin turns it on. ([Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish.md), headings **Choose how to distribute**, **Publish through your own marketplace**, **Ship updates to users**)

2. **No marketplace is supported.** Send the plugin directory or a `.zip`. For one session, `claude --plugin-dir` takes the clone, the unzipped folder, or the `.zip` itself. For every session, move that directory under `~/.claude/skills/`. There are no automatic updates. ([Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish.md), heading **Share a plugin without a marketplace**)

3. **An HTTP(S) zip URL is documented only as a fetch of a zip, not as a login-gated URL.** `--plugin-url` loads a `.zip` URL for one session. The pages do not say that flag sends `Authorization`, a cookie, or any other credential, and they do not mention 401, a 302 to a login page, a signed URL, or a private bucket. If the fetch fails or the archive is invalid, Claude Code starts without the plugin. ([Create a Claude Code plugin](https://code.claude.com/docs/en/plugins/create.md), heading **Load a plugin from a URL**)

   A different mechanism, a marketplace plugin source of type `archive`, downloads an `https://` zip and can attach HTTP headers, including `Authorization`. It drops `Cookie`. A redirect to a different origin carries none of those headers. That section never names 401, a login page, Cognito, S3, or CloudFront. ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), headings **Serve users who have no git-host account** and **Authenticate archive downloads**; [Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md), heading **archive plugin source**)

An authenticated S3 or CloudFront URL is not one of the documented routes. No fetched page says a URL that returns 401, or that redirects to a login, is a zip Claude Code will install.

Anthropic's directory is a separate row on the same publish table, and a separate site. Submitting there is a GitHub repository plus the developer portal at `claude.ai/directory/manage`, not an install of this zip. ([Submit your plugin](https://claude.com/docs/plugins/submit), opening paragraphs)

### Two framings of the same flag

These pages both document `--plugin-url`. They do not describe the same job for it.

Publish, **Share a plugin without a marketplace**:

> If the plugin is in a git repository, people can clone it and load the checkout, or start Claude Code from their shell with `--plugin-url` pointed at a `.zip` you attach to a release.

CLI reference, **Flags that load a plugin for one session**:

> Plugin authors use them to test a plugin before publishing.

Create, **Develop without a marketplace**, introduces the same flags with "You don't need a marketplace to run a plugin you're writing." The publish page uses them to hand a release zip to other people. Both pages still say the load is for one session, and the publish page says the next version is another download ("To get your next version they pull or download again.").

### Two example lists for a marketplace that is only a JSON URL

Host, **Avoid relative-path entries in a URL-hosted marketplace**, says to give every entry a source that can be fetched on its own, "such as a `github` repository or an `archive` URL, or host the marketplace in a git repository."

Troubleshooting, **Plugins with relative paths fail in URL-based marketplaces**, says to give each entry a source Claude Code can fetch on its own, "such as a GitHub repository," and alternatively to host the marketplace in a git repository. That paragraph does not mention `archive`. It does not say an `archive` source is invalid. The host page is the one that names it.

---

## 2. Own marketplace

### File and where it lives

A marketplace is a directory or repository with `.claude-plugin/marketplace.json`. The file requires `name`, `owner`, and `plugins`. Each plugin entry needs `name` and `source`. ([Create a marketplace](https://code.claude.com/docs/en/plugins/create-marketplace.md), headings **Create a marketplace** and **Create the marketplace file**)

Publishing from the plugin's own repository: save the marketplace file beside `plugin.json` in `.claude-plugin/`, with one entry whose `source` is `"./"`, the repository root. The entry `name` matches `plugin.json`. ([Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish.md), heading **Add the marketplace file to your repository**)

```json
{
  "name": "your-marketplace",
  "owner": { "name": "Your Name" },
  "plugins": [
    { "name": "deploy-helper", "source": "./" }
  ]
}
```

The marketplace reference says a relative path must start with `./`, and that `"."` on its own means the root itself. The publish example uses `"./"`. ([Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md), heading **Relative path plugin source**)

A marketplace that lists several plugins uses a path from the marketplace root, such as `"./plugins/my-first-plugin"`. The root is the directory that contains `.claude-plugin/`, not a path inside `.claude-plugin/`. ([Create a marketplace](https://code.claude.com/docs/en/plugins/create-marketplace.md), heading **Write relative paths from the marketplace root**)

Filled with the names in the question, the documented shape is a marketplace `name` of `daitaas`, an entry `name` of `tilley-skills`, and `"source": "./"` if the plugin root is the repository root. This dump did not read the repo, so it does not say the file on disk already says that. A user cannot have two marketplaces with the same `name`. ([Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish.md), same heading)

`claude plugin validate .` in the repository is the check the publish page names before the push.

### Install commands

Publish, **Tell users how to install**, quotes these. The argument to `marketplace add` is a GitHub `owner/repo` shorthand, a URL, or a path.

```bash
claude plugin marketplace add your-org/your-marketplace
claude plugin install deploy-helper@your-marketplace
```

One command from inside a session (Claude Code v2.1.275 or later). The source cannot contain spaces:

```text
/plugin install deploy-helper --marketplace your-org/your-marketplace
```

One command from the shell (Claude Code v2.1.292 or later):

```bash
claude plugin install deploy-helper --marketplace your-org/your-marketplace
```

Create a marketplace, **Add the marketplace and install the plugin**, for a directory on disk:

```bash
claude plugin marketplace add ./my-marketplace
claude plugin install my-first-plugin@my-marketplace
```

The install id is the entry `name`, `@`, and the marketplace `name`. With the names in the question that id is `tilley-skills@daitaas`, and the GitHub shorthand for the repo in the question is `daitaas/tilley-agent-skills`. `owner/repo` always means github.com. ([Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md), heading **Add a marketplace**; [Claude Code with GitHub Enterprise Server](https://code.claude.com/docs/en/github-enterprise-server.md), heading **Add a GHES marketplace**)

Other add forms from install, **Add a marketplace**:

| Source | Example |
| --- | --- |
| GitHub `owner/repo`, optional `#ref` | `/plugin marketplace add your-org/plugins#v1.2.0` |
| Git URL on any host, optional `#ref` | `/plugin marketplace add https://gitlab.example.com/your-group/your-marketplace.git#v1.0.0` |
| Local directory or the JSON file | `/plugin marketplace add ./my-marketplace` |
| Hosted `marketplace.json` | `/plugin marketplace add https://example.com/marketplace.json` |

A bare host with no `https://` and no `git@host:path` is read as GitHub `owner/repo` and rejected. SSH form is `git@host:path`.

There is no documented `claude plugin install <git-url>` that skips the marketplace. A git URL is a marketplace source, or a plugin entry source of type `url` inside a marketplace (that `url` is a git clone, not a zip). See section 4.

### Who can install

Publish, **Control who can install**:

> Anyone who can clone the repository can install from it, so if the repository is private, the marketplace is private too.

Install, **Add a private marketplace**: add it with the same command as a public one. Claude Code clones with the git credentials already on the machine and never prompts.

- HTTPS: git credential helpers apply (`gh auth login`, macOS Keychain, `git-credential-store`). Prompts and askpass programs are off, including `GIT_ASKPASS`. If git would have to ask, the clone fails.
- SSH: the host is already in `known_hosts`, and the key works without a passphrase prompt.
- GitHub `owner/repo`: Claude Code checks whether an SSH key authenticates to `github.com`, then clones over SSH if it does and over HTTPS if it does not. `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` skips that check and always uses HTTPS.

The same credentials apply to `/plugin install`, `/plugin marketplace update`, and `claude plugin update`. Troubleshooting, **`SSH authentication failed` or `HTTPS authentication failed`**, repeats that a private repository you cannot see fails the same way, and that only credentials git can get without a prompt succeed.

Host, **Grant access to a private marketplace**: "Claude Code has no git token of its own, and `marketplace.json` has no field for one." `GITHUB_TOKEN` in the environment does not by itself authenticate a background check. A token takes effect through a credential helper.

GHES is the same marketplace file, added with a full git URL, not `owner/repo`. CLI and desktop clone with the machine's existing git credentials. ([Claude Code with GitHub Enterprise Server](https://code.claude.com/docs/en/github-enterprise-server.md), heading **Plugin marketplaces on GHES**)

A hosted `marketplace.json` URL does not use git for the catalog file. Relative plugin paths then fail. See section 4.

### Updates

Publish, **Ship updates to users**:

- On request: `claude plugin update deploy-helper@your-marketplace` refreshes the marketplace and installs the new copy when the plugin's version has changed.
- Auto-update: off by default for your marketplace. A user turns it on under Marketplaces in `/plugin`, or an admin sets `"autoUpdate": true` on the `extraKnownMarketplaces` entry. `marketplace.json` has no field to turn it on. ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), heading **Turn on auto-update**)

The distribution table's cell for your own marketplace under "Do users get your updates automatically?" is **Off**. The same page then says auto-update is off by default and can be turned on. Those sentences match. They are not a second policy.

If `plugin.json` sets `version` and later commits do not change it, `claude plugin update` tells the user they are already at that version. Either increment `version` on every release, or omit it in a git-hosted marketplace so Claude Code uses the commit SHA. ([Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish.md), heading **Decide how you'll version**)

Background auto-update of a private git marketplace uses stored credentials and never prompts. If the helper would have to prompt, the update fails quietly and the existing checkout stays. ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), heading **What background auto-update does with credentials**)

---

## 3. No marketplace

Publish, **Share a plugin without a marketplace**, is the distribution heading. Create, **Develop without a marketplace**, is where the flags are spelled out. The CLI reference repeats the flags and says authors use them to test. See the framing note in section 1.

### Directory

Create, **Load a plugin from a directory or `.zip`**:

```bash
claude --plugin-dir ./my-first-plugin --plugin-dir ./other-plugin.zip
```

Publish, same share section, for one session:

```bash
claude --plugin-dir ./deploy-helper
```

The publish sentence says the path is the clone, the unzipped folder, or the `.zip` itself.

`--plugin-dir` takes the plugin root: the directory that contains `.claude-plugin/plugin.json` and component directories such as `skills/`. Pointing it at a marketplace root does not read `marketplace.json`, so a plugin under `plugins/` does not load, and there is no error. ([Create a Claude Code plugin](https://code.claude.com/docs/en/plugins/create.md), heading **`--plugin-dir` at a marketplace root doesn't load the plugins under `plugins/`**)

A folder of plugins (`--plugin-dir ./plugins`) is a different form, Claude Code v2.1.265 or later. That is not the single-plugin root.

### Local zip

The same `--plugin-dir` flag takes the `.zip` itself. The command quoted above includes `./other-plugin.zip`. Publish says the path may be "the `.zip` itself." Loading, **In-place and copied plugins**: a `--plugin-dir` `.zip` is extracted into a session temp directory first. A plain directory loads in place.

The pages do not print an `unzip` command. They say the flag accepts the zip.

### Git checkout

Publish, **Share a plugin without a marketplace**:

> If the plugin is in a git repository, people can clone it and load the checkout, or start Claude Code from their shell with `--plugin-url` pointed at a `.zip` you attach to a release.

The load command that page prints for the checkout is `claude --plugin-dir ./deploy-helper`, "where the path is the clone." The page does not print a `git clone` line. This dump does not add one.

There is no fetched command that installs a plugin by passing a git URL to `claude plugin install` without a marketplace. Git URL forms that do exist are marketplace add, and a plugin entry source of type `url`, both in section 4.

### `~/.claude/skills/`

Publish, **Share a plugin without a marketplace**, for every session:

> they move the plugin directory, with its `.claude-plugin/plugin.json`, under `~/.claude/skills/`. From then on Claude Code loads it at startup, unless their administrator has blocked skills-directory plugins.

The page does not print `mv` or `cp`. It says they move the directory.

Create, **Make a plugin load in every session** and **Scaffold the plugin with `claude plugin init`**:

```bash
claude plugin init my-tool
```

That writes `~/.claude/skills/my-tool/` with `.claude-plugin/plugin.json` and a root `SKILL.md`. The command prints that it will auto-load next session as `my-tool@skills-dir`.

Loading, the origin table: `@skills-dir` is a plugin directory that has `.claude-plugin/plugin.json` under `~/.claude/skills/` or the project's `.claude/skills/`.

Create, **Share the plugin through a repository**: `claude plugin init` writes the personal skills directory. To load for everyone in one repository, create the same layout under the project's `.claude/skills/`, including `.claude-plugin/plugin.json`. The fetched markdown dropped the angle-bracket placeholders in that path. The loading page is the one that names both directories without placeholders.

Skills-directory plugins can be blocked. Troubleshooting, **`Plugins from ~/.claude/skills/ are blocked by your organization's managed settings`**: `strictKnownMarketplaces` without `{"source":"skills-dir"}`, or `blockedMarketplaces` with that source.

### What "one session" means, and what can turn the flags off

CLI reference, **Flags that load a plugin for one session**: a plugin from either flag is session-only. `claude plugin list` shows it only when the flag precedes the subcommand, as in `claude --plugin-dir ./my-plugin plugin list`. It appears as `@inline`. `--json` reports `scope` as `session`.

Troubleshooting, **`--plugin-dir is disabled by your organization's managed settings (disableSideloadFlags)`**: starting `claude` with `--plugin-dir` or `--plugin-url` exits with that message and "Plugins, custom agents, and MCP servers can only be loaded from sources your administrator has approved." Exit behavior is also on the CLI reference: the flag is disabled and Claude Code exits `1` without starting.

Publish, the distribution table: no marketplace, automatic updates, **None**. "They load the copy you sent."

---

## 4. `--plugin-url` and any other URL install

### `--plugin-url`: what the docs say the URL must return

Create, **Load a plugin from a URL**:

> When you start `claude` from your shell, pass `--plugin-url` with the address of a `.zip` archive, such as a build artifact your CI publishes:

```bash
claude --plugin-url https://example.com/my-first-plugin.zip
```

> Claude Code downloads the archive at startup. To load several, repeat the flag or pass the URLs space-separated in one quoted argument.
>
> Point the flag only at archives you control or trust.
>
> If Claude Code can't fetch the archive, or the archive is invalid, it starts without the plugin and records a plugin load error that you can review in the `/plugin` manager's Errors tab.

CLI reference, the flags table:

```bash
claude --plugin-url "https://example.com/a.zip https://example.com/b.zip"
```

The flag text is "Fetch a plugin `.zip` archive from a URL."

Loading, **In-place and copied plugins**: "A `--plugin-url` archive or a `--plugin-dir` `.zip` is extracted into a session temp directory first."

That is the whole requirement those pages state: a URL of a `.zip` archive that Claude Code can fetch, and that is a valid archive. The examples are `https://`. The pages do not say `http://` is refused. Silent on scheme beyond the examples.

Silent on this flag for all of the following: `Authorization`, any other HTTP header, cookies, status `401`, status `302`, a redirect to a login page, a signed URL, a query-string credential, a private bucket, Cognito, S3, CloudFront, `Content-Type`, and a sha256 pin. The create page's failure sentence is the documented outcome when the fetch does not yield a valid archive. It does not name a status code.

Troubleshooting mentions `--plugin-url` in the `disableSideloadFlags` entry and does not describe a fetch error, a 401, or a redirect for that flag. Silent there too.

### Marketplace `archive` source: an HTTPS zip, with optional headers

This is a marketplace install, not `--plugin-url`. It is the only fetched place that says Claude Code sends HTTP headers when it downloads a plugin zip.

Marketplace reference, **archive plugin source**:

> `url` must use `https://` and can't point at a loopback, link-local, or cloud-metadata host.

> The plugin root may be at the top of the zip or one directory down.

`sha256` is 64 hex characters. When set, Claude Code refuses a download that does not match. Troubleshooting, **`Plugin archive integrity check failed`**: the archive was not installed. The message includes "that the URL serves the intended file."

Example from the reference:

```json
{
  "name": "formatter",
  "source": {
    "source": "archive",
    "url": "https://artifacts.example.com/formatter-2.0.0.zip",
    "sha256": "6bfa50e3d2e00c052b46abe51fff89346ac803e45771f76dcf6df1ab74cca5e1"
  }
}
```

Host, **Stay within the download limits for hosted files**, zip from an `archive` plugin source: largest download 256 MiB, 120 seconds for the server to respond, at most five redirects. Every redirect target must use `https://` and cannot point at a loopback, link-local, or cloud-metadata host. "A request that a redirect sends to a different origin carries none of the headers you configured on the marketplace source or the plugin entry."

Extraction limits after download: 100,000 entries, 512 MiB for any one uncompressed file, 1 GiB uncompressed total, compression ratio 50 times the zip.

Host, **Serve users who have no git-host account**, on `archive`:

> a zip downloaded over HTTPS. Users need neither `git` nor an account, only network access to the URL. Pin each archive with `sha256` so Claude Code refuses a changed download. To send credentials with the download, see Authenticate archive downloads.

That bullet and the next heading are the same page. The first is the no-credential case. The next sentence points at headers. They are not two policies.

Host, **Authenticate archive downloads**:

> To authenticate an `archive` download, such as a download from a private registry, set the HTTP headers Claude Code sends with it.

Headers can be set on the marketplace `url` source (the source you registered the marketplace from, such as an `extraKnownMarketplaces` entry) or, on Claude Code v2.1.238 or later, on the plugin entry beside `source`. Use `headersHelper` instead of `headers` when the value is short-lived. A `marketplace.json` entry that sets `headersHelper` must also set `"strict": false`.

The command prints one JSON object. The page's bearer example is:

```json
{"Authorization": "Bearer eyJhbGciOiJSUzI1NiJ9"}
```

Host, **When Claude Code skips a headersHelper command or drops its output**:

> Entry sets a routing or identity header: Claude Code drops request-routing and client-identity names such as `Host`, `Cookie`, and `X-Forwarded-*` from an entry's `headers` and command output, and keeps authentication names such as `Authorization`.

Also from that heading: if the marketplace URL does not start with `https://`, that source's `headersHelper` does not run, and requests carry only the headers listed in `headers`. A redirect off the archive URL's origin drops `headers` and command output from both the marketplace `url` source and the plugin entry. If the command exits non-zero, runs past 10 seconds, or prints anything other than a JSON object of string values, the download does not happen.

Where the headers go, same page:

| Place | Downloads that get the headers |
| --- | --- |
| Marketplace `url` source | Archive downloads on the marketplace URL's origin (same scheme, host, and port). Also before each fetch of that marketplace's `marketplace.json`. |
| Plugin entry | That entry's download only. |

An entry's `headersHelper` runs only when a user installs or updates that one plugin by itself and accepts the command. On bulk install, a suggestion, a dependency install, background auto-update, or session start for a plugin whose archive was never downloaded, Claude Code does not run the entry command and does not download that archive. A marketplace `url` source's `headersHelper` is declared in settings, not in the published catalog. In user settings, a `--settings` file, or managed settings, it runs without asking, including during a background marketplace refresh.

Marketplace reference, validation: `headers` and `headersHelper` on an entry whose source is not `archive` produce the warning `Plugin "x" sets headers/headersHelper, which only apply to "archive" sources; they have no effect on this entry.`

Silent, on the archive section and on Authenticate archive downloads, for: status `401`, status `302`, a redirect whose body is a login page, a signed URL, a query string used as a credential, a private bucket, Cognito, S3, and CloudFront. The query string is mentioned once, in **How users accept a headersHelper command**: "A change in the query string alone doesn't count, except in the VS Code extension or with `--accept-command`." That sentence is about whether a changed URL still matches the command the user accepted. It does not say a signed query string authenticates the download.

The "one directory down" sentence is under **archive plugin source** only. Create and the CLI reference do not repeat it for `--plugin-url` or for a `--plugin-dir` zip. Silent on wrapper depth for those flags.

### Hosted `marketplace.json` URL

This URL returns a catalog file, not a plugin zip.

Install, **Add a marketplace**: `/plugin marketplace add https://example.com/marketplace.json`. Users need HTTPS access to the URL. They do not need `git` for the catalog itself. ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), heading **Host your marketplace**)

Marketplace reference, marketplace source type `url`: an `http://` or `https://` URL that does not match a git form. Fields are `url`, `headers`, `headersHelper`. "`headers`: Map of HTTP headers Claude Code sends with the fetch, for authenticated hosts." Claude Code downloads only that file, so plugins cannot use relative-path sources.

Host, download limits for that file: 5 MiB, 10 seconds. A redirect to a different origin must use `https://` and cannot point at a loopback, link-local, or cloud-metadata host, so a redirect from `https://` to `http://` fails.

Silent on 401 and on a redirect to a login page for this file too. `headers` is the documented auth field, described as "for authenticated hosts," with the header rules in **Authenticate archive downloads**.

### Git URL

Not a zip.

- Marketplace add: full clone URL, optional `#ref`. Install, **Add a marketplace**. Private clone rules are in section 2.
- Plugin entry source type `url`: "Any git repository by URL." `url` is `https://`, `http://`, `file://`, or `git@`. A `.git` suffix is not required. This type does not take `owner/repo`. ([Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md), heading **url plugin source**)
- The same word `url` on a marketplace source means a link to `marketplace.json`, not a git clone. The reference table **Marketplace sources** states that split.

A public `url` or `git-subdir` source with an `https://` URL is cloned over HTTPS without credentials. A private git fetch uses the same non-interactive git as a git-hosted marketplace. ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), heading **Serve users who have no git-host account**)

Silent on using HTTP `Authorization` or a cookie to clone a git URL. Auth for git is the credential helper or SSH, section 2. GHES does not add an HTTP zip path.

### npm

A plugin source type `npm` can be an `https` link to a package tarball, fetched with the npm client. The reference refuses a tarball link over `http` unless it is the installing user's own default npm registry, and refuses a tarball link on github.com and several other forges. ([Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md), heading **npm plugin source**)

That is not the zip archive path. Silent on 401, cookies, and login redirects for npm.

---

## 5. Zip layout: plugin root vs marketplace root

### Plugin root

Create, the component table and the warning under it: the plugin root is the directory you pass to `--plugin-dir`. `.claude-plugin/plugin.json` is the manifest. Skills, commands, hooks, and `.mcp.json` go at the plugin root, not inside `.claude-plugin/`. "Only `plugin.json` goes inside `.claude-plugin/`. Components saved there don't load."

Manifest reference, opening of the page: "Save the manifest at `.claude-plugin/plugin.json` under the plugin root. Put every other plugin file at the plugin root, not inside `.claude-plugin/`."

Default skill location is `skills/` at the plugin root, one `<skill>/SKILL.md` per skill. A `SKILL.md` at the plugin root loads as a single skill when there is no `skills/` directory and no `skills` key. ([Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference.md), heading **Component locations**; [Add components to a plugin](https://code.claude.com/docs/en/plugins/components.md), the skills section)

### Marketplace root

The marketplace root is the directory that contains `.claude-plugin/marketplace.json`. A relative entry path is written from that root. `"./"` in the publish example is the repository root, which is the plugin root only when the plugin lives at the root of that same repository. `"./plugins/my-first-plugin"` is a plugin directory inside the marketplace, and that inner directory is the plugin root. ([Create a marketplace](https://code.claude.com/docs/en/plugins/create-marketplace.md), heading **Write relative paths from the marketplace root**)

`--plugin-dir` on the marketplace root does not load the plugins under `plugins/`. Quote in section 3.

A relative `source` that contains `..` fails `claude plugin validate`. The message begins `Path contains "..": ./../plugins/my-first-plugin`. ([Create a marketplace](https://code.claude.com/docs/en/plugins/create-marketplace.md), same heading)

### What a zip may contain

Archive source only: "The plugin root may be at the top of the zip or one directory down." ([Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md), heading **archive plugin source**)

`--plugin-url` and `--plugin-dir` say the zip is an archive of the plugin. They do not say a marketplace root, a zip of several plugins, or a wrapper deeper than what the archive sentence allows. Silent on those layouts for the session flags. Do not copy the archive sentence onto `--plugin-url`. The pages did not.

### Skill paths stay inside the plugin root

Manifest reference, **Path rules** and **Containment and existence**:

> Every component path in a manifest is relative to the plugin root and must start with `./`.

`skills` also accepts `"."`. Both `"."` and `"./"` denote the plugin root.

> Every component path must resolve inside the plugin root and must exist.

> A path containing `..` is the usual case, and `claude plugin validate` reports the error `Path contains ".." which could be a path traversal attempt`.

A path that resolves outside the plugin root does not load. The `/plugin` Errors tab shows `path escapes plugin directory:`.

Loading, **Paths that escape the plugin directory**, says the same for a path in `plugin.json` or in a marketplace entry, including a path written as `../shared-utils`. The plugin loads without that component. For a copied marketplace plugin, "Files outside the plugin directory aren't copied, so when a script inside a copied plugin reads a path above the plugin root, such as `../shared`, it doesn't find them."

Components, **Reference plugin paths and store data**: refer to files with `${CLAUDE_PLUGIN_ROOT}`, not a fixed path. That page does not discuss `..`.

Host, **Share files within a marketplace with symlinks**: a symlink outside the marketplace is skipped. A symlink elsewhere in the same marketplace is dereferenced when the plugin is copied into the cache. That is symlink handling, not a `..` path in a skill manifest. The manifest rule above still rejects `..`.

---

## 6. The Cognito-gated `files.farmtilley.com` zip

The question names `https://files.farmtilley.com/agent-skills/claude/tilley-plugin.zip` as a Cognito-gated URL for `s3://datanac-public-files/agent-skills/claude/tilley-plugin.zip`, not public-read, and asks what the docs support when that URL returns 401 or redirects to a login.

No fetched page mentions that host, that bucket, Cognito, S3, or CloudFront. This section does not add a host, a header file, or a different URL.

What the pages actually document for a zip URL is in section 4:

- `--plugin-url` takes the address of a `.zip` and downloads it at startup. It has no header field, no cookie field, and no sentence about 401 or a login redirect. If Claude Code cannot fetch the archive, or the archive is invalid, it starts without the plugin. ([Create a Claude Code plugin](https://code.claude.com/docs/en/plugins/create.md), heading **Load a plugin from a URL**)
- An `archive` entry takes an `https://` zip URL. It can send `Authorization`. It drops `Cookie`. A redirect to a different origin sends the next request with none of the configured headers. Every archive redirect target must be `https://`, at most five. The pages do not say a 401 body, or an HTML login page at the end of a redirect, counts as the zip. ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), headings **Stay within the download limits for hosted files** and **Authenticate archive downloads**)

The pages are silent on whether this URL's response is a zip, a 401, or a redirect to a login. They are silent on whether a Cognito session cookie would be sent. They say `Cookie` is dropped when it is set as an archive entry header. They do not say Claude Code stores a browser login.

Pointing `--plugin-url` or an `archive` `url` at this address is not described as a successful install when the response is 401 or a login redirect. The documented success condition for those two inputs is a zip the client can fetch (and, for `archive`, an `https://` URL that is not a forbidden host, within the size and redirect limits, matching `sha256` when a pin is set).

The routes the publish page does describe for a private audience are the ones in sections 2 and 3: a git marketplace the person can already clone, or a directory or local zip they already have. The fetched pages do not describe this URL as either of those.

---

## 7. Sources

### Index

- https://code.claude.com/docs/llms.txt

### Claude Code plugin pages

- https://code.claude.com/docs/en/plugins/publish.md
- https://code.claude.com/docs/en/plugins/create.md
- https://code.claude.com/docs/en/plugins/create-marketplace.md
- https://code.claude.com/docs/en/plugins/host-marketplace.md
- https://code.claude.com/docs/en/plugins/marketplace-reference.md
- https://code.claude.com/docs/en/plugins/install.md
- https://code.claude.com/docs/en/plugins/cli-reference.md
- https://code.claude.com/docs/en/plugins/loading.md
- https://code.claude.com/docs/en/plugins/manifest-reference.md
- https://code.claude.com/docs/en/plugins/components.md
- https://code.claude.com/docs/en/plugins/troubleshooting.md

### Private git host (not zip auth)

- https://code.claude.com/docs/en/github-enterprise-server.md

### claude.ai directory (not Claude Code install of this zip)

- https://claude.com/docs/plugins/submit
