import os
from streamlit.testing.v1 import AppTest


def test_app():
    # アプリをテストする準備
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(current_dir, "../main/app.py")
    at = AppTest.from_file(app_path).run()

    # タイトルを確認
    assert "小金井将棋" in at.title[0].value
    