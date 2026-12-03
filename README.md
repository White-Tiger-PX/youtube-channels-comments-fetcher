# YouTube Channels Comments Fetcher

A Python tool for archiving comments and replies from videos published on multiple YouTube channels.

For each configured Google account, the program authenticates with OAuth, identifies the channel's uploads playlist, enumerates its videos, retrieves comment threads and replies through the YouTube Data API v3, and stores the results in SQLite. Optional JSON export and Telegram notifications are available.

[Русская документация](README.ru.md)

## Features

- Process multiple YouTube channels, each with its own OAuth token and client-secret file.
- Identify the authenticated channel and enumerate videos from its uploads playlist.
- Fetch top-level comments and replies for each video.
- Store comment text, author, video ID, channel ID, comment ID, publication/update timestamps, and parent-comment relationship in SQLite.
- Detect already stored comments and distinguish updated versions using the comment update timestamp.
- Optionally save comment data as JSON files.
- Optionally send notifications about newly collected comments to a Telegram chat or forum topic.
- Include the parent comment when notifying about a reply.
- Configure the local UTC offset used in notification timestamps.
- Refresh expired OAuth credentials where a refresh token is available; otherwise offer an interactive authorization flow.

## Requirements

- Python 3.10 or newer is recommended.
- A Google Cloud project with the YouTube Data API v3 enabled.
- OAuth 2.0 Desktop application credentials for each YouTube account/channel.
- Optional Telegram bot and destination chat if notifications are enabled.

Install dependencies:

```powershell
py -m pip install google-api-python-client google-auth google-auth-oauthlib python-telegram-bot
```

## Google / YouTube setup

1. Create or select a project in [Google Cloud Console](https://console.cloud.google.com/).
2. Enable **YouTube Data API v3**.
3. Configure an OAuth consent screen and create an OAuth client of type **Desktop app**.
4. Download the client-secret JSON file for each account.
5. Put each client-secret file in a private local folder and create the parent folder for each token path before the first run. Do not commit client secrets or token files to GitHub. The sample uses `C:/Private/YouTubeComments`; replace it with a folder that exists on your computer.
6. In `config.py`, add one entry per channel to `channels`:

```python
channels = [
    {
        "token_channel_path": "C:/Private/YouTubeComments/token_channel_1.pickle",
        "client_secret_path": "C:/Private/YouTubeComments/client_secret_1.json",
    },
    {
        "token_channel_path": "C:/Private/YouTubeComments/token_channel_2.pickle",
        "client_secret_path": "C:/Private/YouTubeComments/client_secret_2.json",
    },
]
```

The first run may open a browser window for OAuth authorization. The resulting token is stored at the configured token path and reused on later runs.

## Optional Telegram notifications

Set `send_notification_on_telegram = True` in `config.py`, then configure:

- `telegram_bot_token` — token of your Telegram bot;
- `chat_id` — destination chat or group ID;
- `thread_id` — optional forum topic ID;
- `user_id` — optional user ID to mention.

The helper `get_telegram_message_info.py` can help identify Telegram chat and topic information. Keep the bot token private.

## Optional JSON export

Set `save_comments_data_to_json = True` and configure `path_to_comments_data_storage_dir` to save comment data as JSON in addition to SQLite.

## Other settings

The main settings are in `config.py`:

- `database_path` — SQLite database file;
- `log_folder` — application logs;
- `utc_offset_hours` — local offset used for displayed timestamps;
- `channels` — OAuth token and client-secret paths for each channel;
- `scopes` — Google OAuth scopes requested during authorization;
- `use_specific_chrome_profile`, `user_data_dir`, and `profile_directory` — optional Chrome profile settings for the authorization flow.

Review the configured OAuth scopes and grant only the access needed for your use.

## Run

From the repository directory:

```powershell
py youtube_channels_comments_fetcher.py
```

The program processes each entry in `config.channels`, enumerates the channel's videos, and updates the comments database. It is a run-to-completion job; schedule or launch it again when you want to check for newer comments.

## Data and privacy

- The SQLite database may contain public comments, author names, IDs, and timestamps.
- OAuth token pickle files and Google client-secret JSON files are credentials. Store them securely and never publish them.
- Telegram notifications send selected comment content to the chat configured by you.
- YouTube API quota limits apply. Videos with disabled comments or unavailable comment threads may be skipped or logged.