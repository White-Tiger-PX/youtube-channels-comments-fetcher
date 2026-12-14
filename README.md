# YouTube Channels Comments Fetcher

[Русская документация](README.ru.md)

Historical archive of a Python tool that exports comments and replies from videos on your YouTube channels into SQLite. Optional JSON export is available.

The public history omits original local settings and sign-in helpers. Older snapshots are for reference and may not run.

The final snapshot does not launch a browser, load pickle data, or send Telegram notifications by default. To run locally, install the dependencies in requirements.txt, obtain a Google authorized-user JSON file with the youtube.readonly scope yourself, and set YT_COMMENTS_ACCOUNTS to its path. Separate multiple paths with the system path separator. Keep those files outside the repository.

Run: python youtube_channels_comments_fetcher.py

Live YouTube sign-in was not tested for this archival release. The project is not maintained.
