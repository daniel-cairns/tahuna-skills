# Tāhuna skills

Free skills for Claude from [Tāhuna Digital Group](https://tahunagroup.com/skills). MIT licensed.

| Skill | What it does | Needs |
|---|---|---|
| [song-to-ai-track](plugins/song-to-ai-track) | Turns your own lyrics into a clean lyric sheet, a style prompt for AI music tools and cover art prompts | Claude |
| [incognito-hardening](plugins/incognito-hardening) | Finds old accounts from your saved logins, helps secure the ones you keep, and drafts and tracks deletion requests for the rest | Claude Code on a Mac, Python 3.10 or newer |

## Install in Claude Code

```
/plugin marketplace add daniel-cairns/tahuna-skills
/plugin install song-to-ai-track@tahuna-skills
/plugin install incognito-hardening@tahuna-skills
```

## Before you use incognito-hardening

It reads site names, usernames and last-used dates from the browsers you choose. It never reads passwords, and it shows you every message before anything is sent. Its privacy law notes are a starting point, not legal advice.

## Licence

[MIT](LICENSE)
