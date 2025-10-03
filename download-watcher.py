import os
import shutil
from time import sleep
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# ここで監視フォルダと移動先フォルダ、キーワードを設定
download_dir = os.path.expanduser("~/Downloads")
dest_dir = r"C:\Users\hatar\OneDrive\デスクトップ\プログラミング演習III"
keywords = ["プログラミング", "programming", "演習", "基本課題", ".java"]

os.makedirs(dest_dir, exist_ok=True)

class DownloadHandler(FileSystemEventHandler):
    def handle_file(self, path):
        filename = os.path.basename(path)
        lower_name = filename.lower()

        if any(keyword.lower() in lower_name for keyword in keywords):
            dest_path = os.path.join(dest_dir, filename)

            if os.path.exists(dest_path):
                base, ext = os.path.splitext(filename)
                i = 1
                while True:
                    new_name = f"{base}_{i}{ext}"
                    dest_path = os.path.join(dest_dir, new_name)
                    if not os.path.exists(dest_path):
                        break
                    i += 1

            sleep(2)
            try:
                shutil.move(path, dest_path)
                print(f"✅ 移動完了: {filename} → {dest_path}")
            except Exception as e:
                print(f"⚠️ 移動失敗: {filename} - {e}")
        else:
            print(f"🟡 キーワード不一致: {filename}")

    def on_created(self, event):
        if not event.is_directory:
            sleep(2)
            self.handle_file(event.src_path)

    def on_modified(self, event):
        if not event.is_directory and not event.src_path.endswith('.tmp'):
            self.handle_file(event.src_path)

observer = Observer()
observer.schedule(DownloadHandler(), download_dir, recursive=False)
observer.start()

print("📂 ダウンロードフォルダを監視中... Ctrl+Cで終了")

try:
    while True:
        sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()
