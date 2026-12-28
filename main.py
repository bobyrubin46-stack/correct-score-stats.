import threading
import time
from http.server import HTTPServer

from kivy.app import App
from kivy.clock import Clock
from jnius import autoclass
from android.runnable import run_on_ui_thread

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

    @run_on_ui_thread
    def open_webview(self, _dt):
        PythonActivity = autoclass('org.kivy.android.PythonActivity')
        WebView = autoclass('android.webkit.WebView')
        WebViewClient = autoclass('android.webkit.WebViewClient')
        LayoutParams = autoclass('android.view.ViewGroup$LayoutParams')
        activity = PythonActivity.mActivity
        webview = WebView(activity)
        settings = webview.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setDatabaseEnabled(True)
        webview.setWebViewClient(WebViewClient())
        PythonActivity.getLayout().addView(webview, LayoutParams(-1, -1))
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
