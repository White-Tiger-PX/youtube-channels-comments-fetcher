"""Portable, inert defaults; no paths or credentials copied from the original."""
import os

log_folder = "logs/youtube_comments_fetcher"
utc_offset_hours = 0
database_path = "comments.db"
scopes = ["https://www.googleapis.com/auth/youtube.readonly"]
account_files = [s for s in os.getenv("YT_COMMENTS_ACCOUNTS", "").split(os.pathsep) if s]
path_to_comments_data_storage_dir = "comments_data"
save_comments_data_to_json = False
send_notification_on_telegram = False
telegram_bot_token = ""
chat_id = None
user_id = None
thread_id = None
