# Changelog

## v0.5.8-bmcd07

- Normalize comma-separated subtitle language settings before passing them to
  yt-dlp, accepting both `en-US,en` and `en-US, en`.
- Correct subtitle embedding lifecycle logs and report when no configured
  subtitle language was selected.

## v0.5.8-bmcd06

- Add per-video logs for subtitle embedding start, success, failure, and cases
  where embedding does not run or complete.

## v0.5.8-bmcd05

- Synchronize `bgutil-ytdlp-pot-provider` with the configured bgutil provider
  at container startup when `BGUTIL_BASE_URL` is set.
- Run the provider synchronization before starting the application services.

## v0.5.8-bmcd04

- Make `TA_AUTO_UPDATE_YTDLP` install the updated yt-dlp package where the
  application can import it.
- Update `bgutil-ytdlp-pot-provider` at startup under the same auto-update
  setting and document the behavior.

## v0.5.8-bmcd03

- Add configurable yt-dlp extractor arguments, including multiple extractors,
  keys, values, and escaped commas.
- Add settings UI and backend configuration support for extractor arguments.

## v0.5.8-bmcd02

- Expand video stream metadata to include embedded subtitles and thumbnails.
- Display stream language and handle optional codec, bitrate, and dimensions
  in the video metadata UI.

## v0.5.8-bmcd01

- Add an option to embed downloaded subtitles into MP4 files, with language
  selection and a settings toggle.
- Fix a channel video query variable and handle missing yt-dlp progress
  metadata without raising a `KeyError`.
