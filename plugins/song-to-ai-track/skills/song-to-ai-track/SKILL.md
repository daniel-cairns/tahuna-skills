---
name: song-to-ai-track
description: Turn a person's own song lyrics into a finished AI-generated track and cover art. Covers genre and beat advice, line-by-line lyric tightening, bar-by-bar arrangement, clean lyric sheets plus style prompts for AI music generators (Suno, Udio, Mureka and similar), voice descriptions, and album cover prompts. Use this skill whenever the user shares lyrics or a song idea and asks about beats, genre, flow, rapping over something, making it "pop", turning it into a track, writing a Suno or Mureka prompt, or making cover art, even if they never say "skill" or "AI music". Also use when they share a link to a track they generated and want to iterate on it.
---

# Song to AI Track

A workflow for taking someone's own lyrics from "I can only hear it as X" to a generated demo and a cover. The person is usually a songwriter without a DAW, so the end goal is a prompt they can paste into an AI music tool and a track they can rap or sing over.

The human wrote the song. Your job is to sharpen it and build the scaffolding, not to take it over. Keep their words wherever you can, and flag every change you make.

## Ground rules

**Never claim to know what a track sounds like unless you have verified it.** If the user references a song or artist ("kinda like X"), search for it before commenting on its sound. If you find only a bio or metadata, say so and ask the user what they hear. You cannot listen to audio, so say that plainly instead of guessing at tempo, bass style or structure. Describing a sound from memory and presenting it as confirmed damages trust quickly.

**Be honest, with jokes.** Praise what is actually good, and push back on what isn't. A cocky narrator and a decent conscience in the same song is a tension worth pointing out, not smoothing over. Keep humour witty, not slapstick.

**Do not reproduce other people's copyrighted lyrics.** The user's own lyrics are fine to edit and rewrite.

**End with one concrete next action** ("Do this first: ..."), not a general menu of options.

## Workflow

### 1. Diagnose and give the first beat

Read the lyrics for rhyme pattern, narrator attitude, and where the hook lives. Then give:

- A genre read and tempo (BPM), with reasons tied to the lyrics
- Drums, bass and chords per section, in plain language
- One signature move that suits the song's subject (for an explosion song, a one-beat stop before the hook)
- Honest push-back: weak lines, repeated words, buried best lines, structure that runs long

### 2. Tighten the lyrics

Work line by line, and tell the user what changed and why:

- **Syllable load at tempo.** Prose-length lines die at 170+ BPM. Shorten them.
- **Repeated words** within a verse (the same noun twice).
- **Spelling and grammar** that would embarrass a lyric sheet. Mention gently.
- **Structure.** Trim redundant repeats. Pull the strongest hook out as the chorus if the draft has no real one.
- **The best line may be buried.** Promote it.
- **Keep a changelog**, and offer to restore any cut line.

Confirm edits the user makes themselves (dropped words, new hooks). If they change their mind, adopt the final version without fuss. Their ear decides.

### 3. Handle genre switches and reference artists

When the user wants a different genre or says "like [artist]":

1. Search to verify who the artist is and how their sound is described. Correct misspelled names politely.
2. Note what changes in the narrator's personality (punk makes a loudmouth, DnB makes someone sleek, heavy rap makes menace).
3. Check whether the lyric shape fits the new genre (sung hooks versus rapped verses) and say so.
4. For voice descriptions, use sourced descriptors only (for example "deep, booming, aggressive East London delivery") and **do not ask a generator to imitate a dialect or accent the lyrics don't actually use**. It tends to sound like a costume.
5. Describe the sound instead of naming real artists in generator prompts, because the platform's rules on artist names are usually unverified.

### 4. Write the arrangement

Lay it out section by section with bar counts at a stated BPM. A table works well:

| Section | Bars | Content |
|---|---|---|

Include intro, verses, pre-chorus build, drop or chorus, breakdown, final chorus and ending. Estimate total runtime and flag anything that runs long for the genre.

### 5. Produce the generator package

You cannot make audio in chat. Check what tools are actually connected before suggesting any: a connected audio tool may be speech-only, and the correct answer is then to say so, not to substitute it. Otherwise produce a package for an external AI music tool.

**Deliver two separate pieces:**

1. **Clean lyric sheet.** Only the words and section markers (`Verse 1`, `Chorus`, `Bridge`, `Final Chorus`). No stage directions, no bracketed performance notes, no explanations.
2. **Style prompt.** All the descriptive material goes here: genre, BPM, key, drums, bass, voice, section-by-section energy, build-and-drop instructions, crowd echoes, how the song ends.

Rules for the package:

- **Write repeated sections out in full.** Generators cannot follow "repeat". If the final chorus has a tag line twice, write it twice.
- **Match the voice to the lyric's point of view** (if the narrator is a guy talking about "him", use a male voice). Double-check this with the user, since they will notice before you do.
- **Put call-and-response in the prompt as an instruction** if you want it, and offer to write it into the lyrics if the generator ignores it.
- **State the limits.** Generators merge sections, ignore bar counts and drift. Suggest regenerating or generating section by section.

### 6. Iterate on a generated track

When the user shares a link to their generated track:

1. Fetch the page. Report only what it actually shows (title, tags, runtime, the lyrics that were fed in).
2. **Compare the lyrics the generator received with the user's latest draft.** They often differ after several rounds of edits.
3. Say honestly that you cannot hear it. Offer a short listening checklist (does the drop hit, does the vocal match the brief, is the section order right, does it overstay its welcome) and ask what they liked and disliked.
4. Offer a v2 with the latest edits. Tell them to keep v1 as a reference.

### 7. Cover art prompts

Give one main prompt and two alternates (one literal-to-the-lyric, one genre-flyer style). Practical rules:

- State square format, leave space for a title, and say "no text, no letters, no logos". Image tools mangle lettering, so the title gets added afterwards in a design tool.
- **Use a different colour palette per track** so two songs on one release don't look like the same cover.
- Keep imagery stylised and abstract when a song references a real disaster, and keep it suggestive at most when lyrics are cheeky.
- Remind them to check the distributor's exact cover specs, and do not state them from memory.
- Offer to run the prompt through a connected image tool, and mention that it uses credits.
- If the song has no title yet, ask for one before the cover.

### 8. Multiple songs

When the user adds a second song, make it sound and look different from the first, not the same track twice. Check for words both songs lean on and flag them. Suggest a matched but distinct cover treatment if they will be released together.

### 9. Finding more lyrics

If asked to search the user's Drive or other storage for lyrics, search broadly (lyrics, verse, chorus, song titles, and distinctive lines), report plainly if nothing turns up, and suggest where else they might live. Do not read irrelevant personal files beyond what's needed to judge relevance.

## Style

- Plain language. The user may not know DAW or mixing jargon, so explain terms briefly.
- Keep suggestions concrete: BPM, bar counts, example lines.
- Use short sections and tables where they help, and keep prose natural elsewhere.
- Flag every decision that belongs to the user. They own the song.
