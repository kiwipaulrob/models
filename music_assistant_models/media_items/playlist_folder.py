"""Models for a playlist folder: a named folder Music Assistant playlists sit under."""

from __future__ import annotations

from dataclasses import dataclass

from mashumaro import DataClassDictMixin


@dataclass
class PlaylistFolder(DataClassDictMixin):
    """A named folder that Music Assistant playlists can be filed under.

    Folders nest through ``parent_id``: a folder without a parent sits at the
    root of the tree. Siblings are listed by name, so a folder carries no
    position of its own.
    """

    item_id: int
    name: str
    # parent_id: item_id of the folder this folder sits in; None for a root folder
    parent_id: int | None = None
    # playlist_count: playlists filed directly in this folder (not in its subfolders)
    playlist_count: int = 0
