import threading
import time
from http.server import HTTPServer

from kivy.app import App
from kivy.clock import Clock
from jnius import autoclass

import app_server


class CorrectScoreApp(App):
    def build(self):
        # Kivy fournit le cycle de vie Android ; l'interface visible est une WebView.
        return None

    def on_start(self):
        self.server = HTTPServer(('127.0.0.1', 8000), app_server.Serveur)
        self.server_thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.server_thread.start()
        Clock.schedule_once(self.open_webview, 1)

    def open_webview(self, _dt):
        PythonActivity = autoclass('org.kivy.android.PythonActivity')
        WebView = autoclass('android.webkit.WebView')
        WebViewClient = autoclass('android.webkit.WebViewClient')
        activity = PythonActivity.mActivity
        webview = WebView(activity)
        settings = webview.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setDatabaseEnabled(True)
        webview.setWebViewClient(WebViewClient())
        activity.setContentView(webview)
        webview.loadUrl('http://127.0.0.1:8000')
        self.webview = webview

    def on_stop(self):
        try:
            self.server.shutdown()
            self.server.server_close()
        except Exception:
            pass


if __name__ == '__main__':
    CorrectScoreApp().run()
