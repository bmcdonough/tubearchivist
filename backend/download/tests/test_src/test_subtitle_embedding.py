"""tests for subtitle language selection and embedding lifecycle logs"""

import pytest
from download.src.yt_dlp_base import YtWrap
from download.src.yt_dlp_handler import _parse_subtitle_languages
from yt_dlp import YoutubeDL


@pytest.mark.parametrize("configured", ["en-US,en", "en-US, en"])
def test_subtitle_language_input_selects_either_language(configured):
    languages = _parse_subtitle_languages(configured)
    assert languages == ["en-US", "en"]

    with YoutubeDL(
        {
            "quiet": True,
            "writesubtitles": True,
            "subtitleslangs": languages,
        }
    ) as ydl:
        for available_language in ("en-US", "en"):
            selected = ydl.process_subtitles(
                "test-video",
                {
                    available_language: [
                        {
                            "ext": "vtt",
                            "url": "https://example.invalid/subtitle.vtt",
                        }
                    ]
                },
                {},
            )
            assert selected is not None
            assert list(selected) == [available_language]


def test_subtitle_embedding_hook_uses_ytdlp_postprocessor_name(capsys):
    state, hook = YtWrap._subtitle_embedding_hook("test-video")
    info_dict = {
        "id": "test-video",
        "requested_subtitles": {"en-US": {"ext": "vtt"}},
    }

    hook(
        {
            "postprocessor": "EmbedSubtitle",
            "status": "started",
            "info_dict": info_dict,
        }
    )
    hook(
        {
            "postprocessor": "EmbedSubtitle",
            "status": "finished",
            "info_dict": info_dict,
        }
    )

    assert state == {
        "started": True,
        "succeeded": True,
        "has_subtitles": True,
    }
    assert "subtitle embedding succeeded" in capsys.readouterr().out


def test_subtitle_embedding_hook_reports_no_selected_subtitles(capsys):
    state, hook = YtWrap._subtitle_embedding_hook("test-video")
    info_dict = {"id": "test-video", "requested_subtitles": None}

    hook(
        {
            "postprocessor": "EmbedSubtitle",
            "status": "started",
            "info_dict": info_dict,
        }
    )
    hook(
        {
            "postprocessor": "EmbedSubtitle",
            "status": "finished",
            "info_dict": info_dict,
        }
    )

    assert state == {
        "started": True,
        "succeeded": False,
        "has_subtitles": False,
    }
    assert (
        "no subtitles matched the configured languages"
        in capsys.readouterr().out
    )
