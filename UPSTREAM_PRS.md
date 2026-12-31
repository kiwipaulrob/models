# Upstream-ready PR write-ups — `kiwipaulrob/models`

Comprehensive notes for the Music Assistant feature branches kept in this fork.
Each branch is rebased on current upstream and tested; nothing has been pushed upstream.
The same write-ups were used for the (now closed) draft PRs listed beside each entry.

**Status (2027-01-01):** branches rebased onto upstream (models main 4ab6ba5); the lint/CI findings
seen on the closed draft PRs were fixed on the branches (ruff format/imports, mypy test
typing, `check_method_order`, regenerated `en.json`, the duplicated artist-bio template).
Server branches that use new model fields stay red on upstream CI until the companion
models PR merges first (CI installs the released models package, not the branch).

---

## 1. Add date_favorited to the media item model

- **Branch:** `feat/favorite-date`
- **pr 560 (closed draft)**

## What does this implement/fix?

Reports when the calling user liked an item: adds `date_favorited: datetime | None` to `MediaItem`.

The library already keeps a timestamp for every like (it is what `FAVORITE_TIMESTAMP` sorts by), but the moment was never returned on the item, so no client could show "liked since …". This adds the field beside `favorite`.

**Companion PR (merge first):** music-assistant/server#9631 — fills `date_favorited` from the favorites table and returns it on full and summary items.

## Details

- `MediaItem.date_favorited: datetime | None = None` in `music_assistant_models/media_items/media_item.py`, next to `favorite`.
- `None` when the item is not liked; when liked, the moment the like was (last) set by the library — for a like mirrored from a music source that is the moment of the sync.
- Serialises like `date_added`: `to_dict` / `from_dict` round-trip, old payloads without the field read back as `None`.

## Types of changes

- [x] New feature (non-breaking change which adds functionality) — `new-feature`

## Checklist

- [x] The code change is tested and works locally.
- [x] `pre-commit run --all-files` passes.
- [x] `pytest` passes, and tests have been added/updated under `tests/` where applicable.
- [x] For changes to shared models, the companion PR in `music-assistant/models` is linked in the server PR.
- [x] For changes affecting the UI, the companion PR in `music-assistant/frontend` is linked (music-assistant/frontend — "Show a liked item's favourite date").
- [x] I have read and complied with the project's [AI Policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md) for any AI-assisted contributions.
- [x] If this is my first contribution and not a bugfix: I have reviewed at least 2 other pull requests in this repository.
- [ ] I have raised a PR against the documentation repository.

## Testing

```
pytest tests/test_media_item_favorite_date.py
```
3 tests: default is `None`; round-trip preserves the datetime; a payload without the field reads back as `None`.

---

## 2. Add folder to the Playlist model

- **Branch:** `feat/playlist-folder`
- **pr 561 (closed draft)**

## What does this implement/fix?

Adds `folder: str | None` to `Playlist` — the name of the folder an Music Assistant library playlist is filed under. `None` means unfiled.

Playlist folders are library state (not provider state): provider playlists carry no folder of their own; grouping them is a client-side presentation concern.

**Companion PRs:** music-assistant/server#9632 (storage, browse root, `folder` filtering) and `music-assistant/frontend` "Playlist folders" (Filters panel + manage by folder).

## Details

- `folder: str | None = None` on `Playlist`, beside `access`.
- Round-trips through `to_dict`/`from_dict`; payloads written before the field existed read back as `None` (unfiled).

## Types of changes

- [x] New feature (non-breaking change which adds functionality) — `new-feature`

## Checklist

- [x] The code change is tested and works locally.
- [x] `pre-commit run --all-files` passes.
- [x] `pytest` passes, and tests have been added/updated under `tests/` where applicable.
- [x] For changes to shared models, the companion PR in `music-assistant/models` is linked in the server PR.
- [x] For changes affecting the UI, the companion PR in `music-assistant/frontend` is linked.
- [x] I have read and complied with the project's [AI Policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md) for any AI-assisted contributions.
- [x] If this is my first contribution and not a bugfix: I have reviewed at least 2 other pull requests in this repository.

## Testing

```
pytest tests/test_media_item_playlist.py
```
Defaults to `None`; a folder name survives serialization.

---

## 3. Add play_count to the media item model

- **Branch:** `feat/track-play-count`
- **pr 562 (closed draft)**

## What does this implement/fix?

Reports how often a library item has been played: adds `play_count` to the shared item model, lifted to `MediaItem` so every full item carries it, and kept out of the slim summary payloads.

**Companion PRs:** music-assistant/server#9636 (fills it from the library row) and `music-assistant/frontend` (show play counts).

## Details

- `play_count: int = 0` on `MediaItem` (`media_items/media_item.py`), documented as the library's stored counter, maintained for sorting and statistics.
- `SummaryDialect`/`_SummaryBase` (`media_items/summary.py`): `play_count: int | None = None`, so `omit_none` drops it from slim listing payloads — a listing never carries a full-item field.
- `SummDialect`-related: `omit_default` machinery keeps client-facing fields (`media_type`, `available`, `provider_mappings`) emitted even at their defaults, while only `play_count` is omitted.
- Old payloads without the field read back as 0.

## Types of changes

- [x] New feature (non-breaking change which adds functionality) — `new-feature`

## Checklist

- [x] The code change is tested and works locally.
- [x] `pre-commit run --all-files` passes.
- [x] `pytest` passes, and tests have been added/updated under `tests/` where applicable.
- [x] For changes to shared models, the companion PR in `music-assistant/models` is linked in the server PR.
- [x] For changes affecting the UI, the companion PR in `music-assistant/frontend` is linked.
- [x] I have read and complied with the project's [AI Policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md) for any AI-assisted contributions.

## Testing

```
pytest tests/test_track_play_count.py
```
Default 0; round-trip; payload without the field reads back as 0.

---

## 4. Carry the user's star rating on FavoriteUpdate

- **Branch:** `feat/user-rating`
- **pr 563 (closed draft)**

## What does this implement/fix?

Carries the calling user's own star rating on `FavoriteUpdate` so clients can apply it live when a rating changes.

**Companion PR:** music-assistant/server (ratings endpoint) — emits `FavoriteUpdate` with the new `rating`.

## Details

- `rating: float | None = None` on `FavoriteUpdate` (`favorite_update.py`), after `user_id`.
- 0.5–5.0 in half-star steps; `None` means the user has no rating of their own, so the source rating applies.

## Types of changes

- [x] New feature (non-breaking change which adds functionality) — `new-feature`

## Checklist

- [x] The code change is tested and works locally.
- [x] `pre-commit run --all-files` passes.
- [x] `pytest` passes, and tests have been added/updated under `tests/` where applicable.
- [x] For changes to shared models, the companion PR in `music-assistant/models` is linked in the server PR.
- [x] For changes affecting the UI, the companion PR in `music-assistant/frontend` is linked.
- [x] I have read and complied with the project's [AI Policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md) for any AI-assisted contributions.

---

## 5. Carry skip_count on full media items

- **Branch:** `feat/skip-count`
- **pr 564 (closed draft)**

## What does this implement/fix?

Carries a `skip_count` on full media items, mirroring `play_count`: a stored library counter reported on full items and shadowed to `None` on summaries so slim listings never carry it.

Depends on the `play_count` model PR (this branch is cut on top of it).

**Companion PR:** music-assistant/server — `Count track skips in the library` (increments `tracks.skip_count`).

## Details

- `skip_count: int = 0` on `MediaItem` in `media_items/media_item.py`.
- `skip_count: int | None = None` on `_SummaryBase` in `media_items/summary.py` (omitted from summary payloads).

## Types of changes

- [x] New feature (non-breaking change which adds functionality) — `new-feature`

## Checklist

- [x] The code change is tested and works locally.
- [x] `pre-commit run --all-files` passes.
- [x] `pytest` passes, and tests have been added/updated under `tests/` where applicable.
- [x] For changes to shared models, the companion PR in `music-assistant/models` is linked in the server PR.
- [x] I have read and complied with the project's [AI Policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md) for any AI-assisted contributions.
