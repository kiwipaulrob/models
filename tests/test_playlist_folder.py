"""Tests for playlist folders: the folder row and the fields a playlist carries."""

from music_assistant_models.media_items import Playlist, PlaylistFolder


def test_folder_defaults_to_a_root_with_no_playlists() -> None:
    """A folder without a parent sits at the root and counts no playlists of its own."""
    folder = PlaylistFolder(item_id=1, name="Nuggets")
    assert folder.parent_id is None
    assert folder.playlist_count == 0


def test_folder_survives_roundtrip() -> None:
    """A nested folder keeps its parent and count through serialization."""
    folder = PlaylistFolder(item_id=7, name="Draft", parent_id=3, playlist_count=12)
    assert PlaylistFolder.from_dict(folder.to_dict()) == folder


def test_playlist_is_unfiled_by_default() -> None:
    """A playlist with no folder carries neither a folder id nor the path mirror."""
    playlist = Playlist(item_id="1", provider="library", name="Test", provider_mappings=set())
    assert playlist.folder_id is None
    assert playlist.folder is None


def test_playlist_folder_fields_survive_roundtrip() -> None:
    """The folder id and its path mirror are preserved through serialization."""
    playlist = Playlist(
        item_id="1",
        provider="library",
        name="Test",
        provider_mappings=set(),
        folder_id=5,
        folder="Nuggets/Draft",
    )
    back = Playlist.from_dict(playlist.to_dict())
    assert back.folder_id == 5
    assert back.folder == "Nuggets/Draft"
