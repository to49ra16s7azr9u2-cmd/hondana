わたしの蔵書館 — デスクトップ版(Python)
==========================================

■ 必要なもの
  - Python 3.9 以上(https://www.python.org からインストール)

■ はじめかた
  1. このフォルダを好きな場所に置く
  2. コマンドプロンプト(またはターミナル)でこのフォルダに移動して、次を実行:

       pip install pywebview
       python app.py

  3. 蔵書館の窓が開きます

■ ブラウザ版(GitHub Pages)とのちがい
  - 書庫の総容量が「512GB固定」ではなく、お使いのパソコンの
    実際のディスク容量に自動で一致します
  - 蔵書データはホームフォルダの「.my-library.json」に保存されます
  - 本のURLは、パソコンの既定のブラウザで開きます

■ うまく動かないとき
  - Windowsで真っ白な窓が出る場合:
      pip install pywebview[cef]
    を試すか、Microsoft Edge WebView2 ランタイムをインストールしてください
  - Linuxの場合:
      sudo apt install python3-gi gir1.2-webkit2-4.1
    などWebKit関連の部品が必要なことがあります

■ データの場所
  Windows: C:\Users\(あなたの名前)\.my-library.json
  Mac:     /Users/(あなたの名前)/.my-library.json
  ※ このファイルをコピーすれば、別のパソコンへ蔵書を引っ越しできます
