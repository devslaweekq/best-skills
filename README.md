# best-skills

A shared library of Claude Code skills and commands by devslaweekq, distributed as a plugin marketplace.

## What's included

| Type    | Name              | Purpose                                                                                   |
| ------- | ----------------- | ----------------------------------------------------------------------------------------- |
| Skill   | `frontend-design` | Guidance for distinctive, intentional visual design when building or reshaping UI         |
| Skill   | `human-comments`  | Rules for writing short, human-sounding comments and replies for colleagues               |
| Command | `/create-pr`      | Create a GitHub PR for the current branch, filling the repository's PR template concisely |
| Command | `/pre-pr`         | Self-review the current branch against the repository's own rules before opening a PR     |
| Command | `/review-replies` | Triage unresolved PR review threads, draft replies and optionally apply the fixes         |
| Command | `/human`          | Rewrite a draft or write a reply following the `human-comments` rules                     |
| Command | `/parallel`       | Split a task into independent parts and run them with parallel agents                     |

### Design & animation (imported from [emilkowalski/skills](https://github.com/emilkowalski/skills), see `THIRD_PARTY_NOTICES.md`)

| Type  | Name                           | Purpose                                                                                                        |
| ----- | ------------------------------ | -------------------------------------------------------------------------------------------------------------- |
| Skill | `emil-design-eng`              | Core UI polish/taste philosophy: component design, states, the invisible details that add up                   |
| Skill | `break-ui`                     | Stress-test a UI with realistic worst-case data (long names, huge counts, empty states) and report what breaks |
| Skill | `animate`                      | Build a single animation from scratch with the right curve, duration and properties                            |
| Skill | `animate-expo`                 | The same bar for React Native/Expo: gestures, sheets, haptics, screen transitions, off-JS-thread motion        |
| Skill | `review-animations`            | Strict review of existing animations against a fixed rule set                                                  |
| Skill | `improve-animations`           | Audit all animations in a codebase and produce a prioritized, executable fix plan                              |
| Skill | `find-animation-opportunities` | Find where motion would genuinely help a UI — and what not to animate                                          |
| Skill | `animation-performance`        | Diagnose and fix animations that drop frames, including subtle causes                                          |
| Skill | `animation-vocabulary`         | Precise vocabulary for describing the motion you want to an AI                                                 |
| Skill | `apple-design`                 | Apple's interface-design and fluid-motion principles (WWDC design talks), translated for the web               |
| Skill | `write-swift`                  | Modern Swift: value types, Swift 6 concurrency, generics, performance, Swift Testing                           |
| Skill | `pick-ui-library`              | Pick a trusted UI/component library for a task instead of hand-rolling or installing an abandoned package      |
| Skill | `prototype`                    | Build and compare multiple variants of a UI piece through a switcher                                           |
| Skill | `mobile-native`                | Make a web app feel native on a phone: safe areas, tap highlights, input zoom, the 100vh bug, etc.             |
| Skill | `ask-sonner`                   | Setup, styling and recipes for the Sonner toast library                                                        |
| Skill | `ask-emil`                     | Router: asks about your situation and points to the right skill from this set                                  |
| Skill | `choreograph`                  | Coordinate several elements that animate together: order, overlap, stagger, what stays still                   |
| Skill | `fix-layout-shift`             | Find and fix every layout shift: fonts, images, data arriving, width changes, shifts after interaction         |
| Skill | `gestures`                     | Drag, swipe and sheet interactions that track the finger 1:1 and stay interruptible                            |
| Skill | `interrupt-ui`                 | Make animations interruptible: find the ones that jump, restart or block, and fix the cause                    |
| Skill | `learn-taste`                  | Turn a session's design corrections into rules with their why (DESIGN.md, project skill, lint check)           |
| Skill | `remove-animations`            | Find and remove animations an interface does not need, then clean up what they leave behind                    |

### Infographics & video (imported, see `THIRD_PARTY_NOTICES.md`)

| Type  | Name               | Purpose                                                                                  |
| ----- | ------------------ | ---------------------------------------------------------------------------------------- |
| Skill | `canvas-design`    | Posters and static art: write a design philosophy first, then the canvas (bundles fonts) |
| Skill | `antv-infographic` | Infographics from text through the AntV Infographic DSL and its templates                |
| Skill | `hyperframes`      | Video from HTML with a deterministic render                                              |
| Skill | `hyperframes-cli`  | The `hyperframes` CLI: scaffold, check, preview and render compositions                  |

### Study documents

| Type  | Name               | Purpose                                                                                                               |
| ----- | ------------------ | --------------------------------------------------------------------------------------------------------------------- |
| Skill | `source-integrity` | Real sources only: facts from documents actually read, no invented quotes, pages, bibliography or personal data       |
| Skill | `study-docx`       | Build and check a study work as .docx per GOST 7.32-2017 in the document's language, with real metadata (has scripts) |

`frontend-design` is the upstream version from [anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0).

`plugins/devslaweekq/performance-cheatsheet.md` is a supporting reference for the animation-performance skills, also imported from the same
source.

The commands are repository-agnostic: they read the conventions (PR template, contributing docs, CODEOWNERS, lint and test commands) from
the repository they are run in.

## Repository structure

```
best-skills/
├── .claude-plugin/
│   └── marketplace.json        # marketplace catalog (don't change its name or location)
├── plugins/
│   └── devslaweekq/
│       ├── .claude-plugin/
│       │   └── plugin.json     # plugin metadata and version
│       ├── skills/
│       │   └── <skill-name>/
│       │       └── SKILL.md    # auto skill: Claude loads it by its description
│       └── commands/
│           └── <command-name>.md  # manual command: invoked as /command-name
├── CONTRIBUTING.md             # contribution guidelines
├── THIRD_PARTY_NOTICES.md      # licenses of imported third-party skills
└── scripts/
    └── release.sh              # version bump, commit, tag and push
```

**Skills vs commands: don't mix them up.**

- `skills/<name>/SKILL.md`: Claude decides on its own whether to load a skill, based on the `description` field in the frontmatter. Required
  fields: `name` (kebab-case) and `description` (third person, starts with "Use when...", describes only the trigger conditions). Arguments
  are not supported, so `$ARGUMENTS` doesn't work here.
- `commands/<name>.md`: invoked manually as `/<name> arguments`. Frontmatter: `description`, optionally `argument-hint`. The body can use
  `$ARGUMENTS`, which is replaced with whatever follows the command name.

## Adding a new skill

Create `plugins/devslaweekq/skills/<skill-name>/SKILL.md`:

```markdown
---
name: skill-name
description: Use when ... (third person, trigger conditions only)
---

# Skill Name

Skill content.
```

If a skill needs helper files (templates, references, scripts), put them next to it in the same skill folder (for example `references/` or
`scripts/`).

## Adding a new command

Create `plugins/devslaweekq/commands/<command-name>.md`:

```markdown
---
description: What the command does
argument-hint: [param]
---

Command body. $ARGUMENTS
```

Keep skills and commands free of project-specific details (ticket prefixes, team member names, internal repository names, PR numbers).
Anything specific to one codebase should be discovered at run time from that codebase's own docs and configuration.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full checklist before opening an issue or a pull request.

## Installation

Anyone using Claude Code runs the following (interactive slash commands):

1. Add the marketplace once:

```
/plugin marketplace add devslaweekq/best-skills
```

2. Install the plugin:

```
/plugin install devslaweekq@devslaweekq-skills
```

3. Update after changes land in the repository:

```
/plugin marketplace update devslaweekq-skills
```

This adds the `devslaweekq-skills` marketplace and installs the `devslaweekq` plugin: the original skills (`frontend-design`,
`human-comments`) and commands (`/create-pr`, `/parallel`, `/pre-pr`, `/review-replies`, `/human`), plus the imported design/animation
skills listed above.

Check what is installed:

```
/plugin list
```

To have the marketplace connect automatically for everyone who clones a project (without a manual `/plugin marketplace add`), add this once
to `.claude/settings.json` of the target project (not this repository, but the repository where the team works):

```json
{
  "extraKnownMarketplaces": {
    "devslaweekq-skills": {
      "source": { "source": "github", "repo": "devslaweekq/best-skills" },
      "autoUpdate": true
    }
  }
}
```

Once the project folder is trusted (trust prompt), the marketplace is fetched automatically. Each person still runs the install, or you can
pin the plugin through `enabledPlugins` in the same `settings.json`.

## Versioning and release

Claude Code shows in `/plugin list` the version from the explicit `"version"` field of `plugins/devslaweekq/.claude-plugin/plugin.json`. If
that field doesn't change, the short hash of the current commit on the `main` branch is shown instead; a git tag has no effect on that. That
is why the version must be bumped in that field on every release, not just tagged.

`scripts/release.sh` does this: it bumps the version in `plugin.json`, commits, tags, and pushes the commit and the tag to `origin`:

```bash
scripts/release.sh "commit message"              # patch release: 1.0.1 -> 1.0.2
scripts/release.sh "commit message" minor        # 1.0.1 -> 1.1.0
scripts/release.sh "commit message" major        # 1.0.1 -> 2.0.0
```

Before running it, make sure every change that should go into the release is in the working directory (the script runs `git add -A`). The
script needs `node` and a configured `origin` remote. After the push, users pick up the new version with:

```
/plugin marketplace update devslaweekq-skills
/reload-plugins
/plugin list
```
