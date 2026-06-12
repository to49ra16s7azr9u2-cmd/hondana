# -*- coding: utf-8 -*-
"""
わたしの蔵書館 — デスクトップ版
実行方法:
  1) pip install pywebview
  2) python app.py
"""
import json
import os
import shutil
import webbrowser

import webview

# 蔵書データの保存先(ホームフォルダの隠しファイル)
DATA_FILE = os.path.join(os.path.expanduser("~"), ".my-library.json")


class Api:
    """HTML側(JavaScript)から呼び出されるPythonの窓口"""

    def get_disk_info(self):
        """パソコンの実際のディスク容量を返す(GB単位)"""
        usage = shutil.disk_usage(os.path.expanduser("~"))
        gb = 1024 ** 3
        return {
            "total_gb": round(usage.total / gb),
            "used_gb": round(usage.used / gb),
            "free_gb": round(usage.free / gb),
        }

    def load_data(self):
        """保存済みの蔵書データを読み込む"""
        try:
            with open(DATA_FILE, encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return ""
        except Exception:
            return ""

    def save_data(self, text):
        """蔵書データをファイルに保存する"""
        try:
            json.loads(text)  # 壊れたデータを書き込まないための確認
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                f.write(text)
            return True
        except Exception:
            return False

    def open_url(self, url):
        """本に登録されたURLを既定のブラウザで開く"""
        if isinstance(url, str) and url.startswith(("http://", "https://")):
            webbrowser.open(url)
            return True
        return False


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    page = os.path.join(here, "web", "index.html")
    webview.create_window(
        "わたしの蔵書館",
        page,
        js_api=Api(),
        width=920,
        height=780,
        min_size=(380, 560),
        background_color="#27311f",
    )
    webview.start()


if __name__ == "__main__":
    main()
