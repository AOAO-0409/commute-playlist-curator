---
name: commute-playlist-curator
description: Curate and maintain Apple Music commute playlists, with date-and-style naming, track verification, collection deduplication, and authorized cleanup of expired assistant-created playlists.
---

# Commute Playlist Curator

## Check before creating

- Confirm the user's time zone, target dates, naming preferences, and authority to write or remove. Inspect accessible playlists and recent deliveries. Do not duplicate an existing same-date edition; verify or fill it instead. Batch-plan a week if requested, but deliver one edition at a time if the user wants daily delivery.
- Check for expired daily-discovery playlists the assistant actually created. Expired means strictly before the user's local date. A title or owner account alone is not proof of creation. Keep same-day, future, pinned, user-created, undated, and uncertain lists. Use the optional [cleanup preview](cleanup-preview.md). If the user authorized cleanup, verify each named candidate live, remove only the playlist, never delete underlying tracks, and verify it disappeared. If the library is inaccessible, report the unverified step and do not guess.

## Curate and merge

- Read accessible favorites and self-curated collections, plus previous recommendations; avoid known recordings and recent repeats. Treat recognition history as curiosity, not proof the user liked or played a track. State any sources you could not check.
- Use public Spotify selections if requested and distinguish discoveries from independent picks. Verify exact Apple Music title, artist, recording, and catalog link. Default to roughly 12–15 songs and 40–50 minutes total, divided into two listening segments; name the first track of the second segment. Keep date and listening style visible, with a concrete phrase in the listener's voice.
- When merging, preserve the source unless asked otherwise. Honor the user's meaning for each destination; language is not the same as mood or genre. Compare track identity and edition, not only title. Keep distinct acoustic, remix, live, and guest versions unless directed otherwise; explain style outliers instead of deleting them.

## Save and report

Use a user-authorized Music connector if it can write, otherwise the authorized native Music interface. Verify the exact name, count, and order after saving. A submitted add or catalog card is not a saved playlist. If writing is unavailable, deliver ordered catalog links and report the limitation. Distinguish saved, linked, copied, skipped, deleted, and unverified results. When handing over the edition, include sources, one concrete listening note per track, the commute split, and one useful suggestion for the next iteration.
