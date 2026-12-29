import json
import tempfile
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

from logika import sanitize_exams_list

DEFAULT_APP_URL = "https://diagnoplan.streamlit.app"

_COMPONENT_HTML = """<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8" />
<title>DiagnoPlan Device Storage</title>
</head>
<body style="margin:0;padding:0;background:transparent;">
<script>
(function () {
  const EXAMS_KEY = "diagnoplan_exams_v1";
  const THEME_KEY = "diagnoplan_theme_v1";
  const DEVICE_ID_KEY = "diagnoplan_device_id_v1";
  const SHORTCUT_KEY = "diagnoplan_shortcut_installed_v1";
  const FALLBACK_URL = "https://diagnoplan.streamlit.app";

  let hasSentInitialRead = false;
  let lastWrittenRev = -1;

  function postToStreamlit(type, extra) {
    const msg = Object.assign({ isStreamlitMessage: true, type: type }, extra || {});
    window.parent.postMessage(msg, "*");
  }

  function detectStandaloneMode() {
    let standalone = false;
    const wins = [window];
    try {
      if (window.parent && window.parent !== window) wins.push(window.parent);
    } catch (e) {}
    try {
      if (window.top && wins.indexOf(window.top) === -1) wins.push(window.top);
    } catch (e) {}

    for (let i = 0; i < wins.length; i++) {
      const w = wins[i];
      try {
        if (w.navigator && w.navigator.standalone === true) {
          standalone = true;
        }
        if (w.matchMedia) {
          if (
            w.matchMedia("(display-mode: standalone)").matches ||
            w.matchMedia("(display-mode: fullscreen)").matches ||
            w.matchMedia("(display-mode: minimal-ui)").matches ||
            w.matchMedia("(display-mode: window-controls-overlay)").matches
          ) {
            standalone = true;
          }
        }
      } catch (e) {}
    }
    return standalone;
  }

  function detectAppUrl() {
    try {
      const topHref = window.top.location.href;
      if (topHref && /^https?:\/\//i.test(topHref) && !/component/i.test(topHref)) {
        const u = new URL(topHref);
        const path = u.pathname && u.pathname !== "/" ? u.pathname.replace(/\/+$/, "") : "";
        return u.origin + path;
      }
    } catch (e) {}
    try {
      if (document.referrer && /^https?:\/\//i.test(document.referrer)) {
        const r = new URL(document.referrer);
        if (!/component/i.test(r.pathname)) {
          const path = r.pathname && r.pathname !== "/" ? r.pathname.replace(/\/+$/, "") : "";
          return r.origin + path;
        }
        return r.origin;
      }
    } catch (e) {}
    try {
      if (window.location.origin && /^https?:\/\//i.test(window.location.origin) && window.location.origin !== "null") {
        return window.location.origin;
      }
    } catch (e) {}
    return FALLBACK_URL;
  }

  function detectDevice() {
    const ua = navigator.userAgent || "";
    const platform = navigator.platform || "";
    const touchPoints = navigator.maxTouchPoints || 0;

    let label = "To urządzenie";
    let kind = "urządzenie";
    let icon = "💻";
    let platform_group = "pc";
    let os_key = "windows";

    if (/iPhone/i.test(ua)) {
      label = "iPhone";
      kind = "telefon";
      icon = "📱";
      platform_group = "iphone";
      os_key = "ios";
    } else if (/iPad/i.test(ua) || (/Macintosh/i.test(ua) && touchPoints > 1)) {
      label = "iPad";
      kind = "tablet";
      icon = "📱";
      platform_group = "iphone";
      os_key = "ios";
    } else if (/Android/i.test(ua)) {
      if (/Mobile/i.test(ua)) {
        label = "Telefon Android";
        kind = "telefon";
      } else {
        label = "Tablet Android";
        kind = "tablet";
      }
      icon = "📱";
      platform_group = "android";
      os_key = "android";
    } else if (/Macintosh|Mac OS X/i.test(ua) || /Mac/i.test(platform)) {
      label = "Komputer Mac";
      kind = "komputer";
      icon = "💻";
      platform_group = "pc";
      os_key = "mac";
    } else if (/Windows/i.test(ua) || /Win/i.test(platform)) {
      label = "Komputer Windows";
      kind = "komputer";
      icon = "💻";
      platform_group = "pc";
      os_key = "windows";
    } else if (/Linux/i.test(ua)) {
      label = "Komputer Linux";
      kind = "komputer";
      icon = "💻";
      platform_group = "pc";
      os_key = "linux";
    }

    let browser = "";
    if (/Edg\//i.test(ua)) browser = "Edge";
    else if (/OPR|Opera/i.test(ua)) browser = "Opera";
    else if (/SamsungBrowser/i.test(ua)) browser = "Samsung Internet";
    else if (/CriOS|Chrome/i.test(ua)) browser = "Chrome";
    else if (/FxiOS|Firefox/i.test(ua)) browser = "Firefox";
    else if (/Safari/i.test(ua)) browser = "Safari";

    return {
      label: browser ? (label + " • " + browser) : label,
      short_label: label,
      kind: kind,
      icon: icon,
      browser: browser,
      platform_group: platform_group,
      os_key: os_key,
      app_url: detectAppUrl()
    };
  }

  function getStore() {
    try {
      const testKey = "__diagnoplan_ls_test__";
      window.localStorage.setItem(testKey, "1");
      window.localStorage.removeItem(testKey);
      return { store: window.localStorage, persistent: true };
    } catch (e) {
      try {
        const testKey = "__diagnoplan_ss_test__";
        window.sessionStorage.setItem(testKey, "1");
        window.sessionStorage.removeItem(testKey);
        return { store: window.sessionStorage, persistent: false };
      } catch (e2) {
        return { store: null, persistent: false };
      }
    }
  }

  function ensureDeviceId(store) {
    if (!store) return "TEMP";
    try {
      let id = store.getItem(DEVICE_ID_KEY);
      if (!id) {
        const rnd = Math.random().toString(36).substring(2, 8).toUpperCase();
        id = "DP-" + rnd;
        store.setItem(DEVICE_ID_KEY, id);
      }
      return id;
    } catch (e) {
      return "TEMP";
    }
  }

  function readStorage(store) {
    const isStandalone = detectStandaloneMode();
    if (!store) {
      return {
        exams_json: "[]",
        theme_mode: "auto",
        shortcut_installed: isStandalone,
        is_standalone: isStandalone
      };
    }
    try {
      const exams = store.getItem(EXAMS_KEY) || "[]";
      const theme = store.getItem(THEME_KEY) || "auto";
      let shortcutInstalled = store.getItem(SHORTCUT_KEY) === "1";
      if (isStandalone && !shortcutInstalled) {
        store.setItem(SHORTCUT_KEY, "1");
        shortcutInstalled = true;
      }
      return {
        exams_json: exams,
        theme_mode: theme,
        shortcut_installed: shortcutInstalled,
        is_standalone: isStandalone
      };
    } catch (e) {
      return {
        exams_json: "[]",
        theme_mode: "auto",
        shortcut_installed: isStandalone,
        is_standalone: isStandalone
      };
    }
  }

  function writeStorage(store, examsJson, themeMode, shortcutInstalled) {
    if (!store) return false;
    try {
      if (typeof examsJson === "string") {
        store.setItem(EXAMS_KEY, examsJson);
      }
      if (typeof themeMode === "string" && themeMode) {
        store.setItem(THEME_KEY, themeMode);
      }
      if (typeof shortcutInstalled === "boolean") {
        store.setItem(SHORTCUT_KEY, shortcutInstalled ? "1" : "0");
      }
      return true;
    } catch (e) {
      return false;
    }
  }

  function bindAppInstalledListener() {
    const wins = [window];
    try {
      if (window.parent && window.parent !== window) wins.push(window.parent);
    } catch (e) {}
    try {
      if (window.top && wins.indexOf(window.top) === -1) wins.push(window.top);
    } catch (e) {}

    for (let i = 0; i < wins.length; i++) {
      try {
        wins[i].addEventListener("appinstalled", function () {
          const env = getStore();
          if (env.store) {
            try { env.store.setItem(SHORTCUT_KEY, "1"); } catch (e) {}
          }
          const device = detectDevice();
          device.id = ensureDeviceId(env.store);
          postToStreamlit("streamlit:setComponentValue", {
            dataType: "json",
            value: {
              status: "shortcut_installed",
              shortcut_installed: true,
              is_standalone: true,
              device: device,
              persistent: env.persistent
            }
          });
        });
      } catch (e) {}
    }
  }

  bindAppInstalledListener();

  window.addEventListener("message", function (event) {
    const data = event.data;
    if (!data || data.type !== "streamlit:render") return;

    const args = data.args || {};
    const mode = args.mode || "read";
    const writeRev = typeof args.write_rev === "number" ? args.write_rev : 0;

    const env = getStore();
    const device = detectDevice();
    device.id = ensureDeviceId(env.store);

    if (mode === "write") {
      if (writeRev > lastWrittenRev) {
        const scFlag = Boolean(args.shortcut_installed) || detectStandaloneMode();
        const ok = writeStorage(env.store, args.exams_json, args.theme_mode, scFlag);
        lastWrittenRev = writeRev;
        hasSentInitialRead = true;
        postToStreamlit("streamlit:setComponentValue", {
          dataType: "json",
          value: {
            status: "written",
            write_rev: writeRev,
            shortcut_installed: scFlag,
            is_standalone: detectStandaloneMode(),
            device: device,
            persistent: env.persistent && ok
          }
        });
      }
      return;
    }

    if (!hasSentInitialRead) {
      hasSentInitialRead = true;
      const saved = readStorage(env.store);
      postToStreamlit("streamlit:setComponentValue", {
        dataType: "json",
        value: {
          status: "loaded",
          exams_json: saved.exams_json,
          theme_mode: saved.theme_mode,
          shortcut_installed: saved.shortcut_installed,
          is_standalone: saved.is_standalone,
          device: device,
          persistent: env.persistent
        }
      });
    }
  });

  postToStreamlit("streamlit:componentReady", { apiVersion: 1 });
  postToStreamlit("streamlit:setFrameHeight", { height: 0 });
})();
</script>
</body>
</html>
"""


def _get_storage_component():
    comp_dir = Path(tempfile.gettempdir()) / "diagnoplan_device_storage_v4"
    comp_dir.mkdir(parents=True, exist_ok=True)
    index_path = comp_dir / "index.html"
    if not index_path.exists() or index_path.read_text(encoding="utf-8") != _COMPONENT_HTML:
        index_path.write_text(_COMPONENT_HTML, encoding="utf-8")
    return components.declare_component("diagnoplan_device_storage", path=str(comp_dir))


_storage_widget = _get_storage_component()


def init_device_storage_state() -> None:
    if "saved_exams" not in st.session_state:
        st.session_state.saved_exams = []
    if "storage_synced" not in st.session_state:
        st.session_state.storage_synced = False
    if "storage_dirty" not in st.session_state:
        st.session_state.storage_dirty = False
    if "storage_write_rev" not in st.session_state:
        st.session_state.storage_write_rev = 0
    if "shortcut_installed" not in st.session_state:
        st.session_state.shortcut_installed = False
    if "is_standalone" not in st.session_state:
        st.session_state.is_standalone = False
    if "device_info" not in st.session_state:
        st.session_state.device_info = {
            "label": "To urządzenie",
            "short_label": "To urządzenie",
            "kind": "urządzenie",
            "icon": "📱",
            "browser": "",
            "platform_group": "iphone",
            "os_key": "ios",
            "app_url": DEFAULT_APP_URL,
            "id": "",
        }
    if "storage_persistent" not in st.session_state:
        st.session_state.storage_persistent = True


def mark_device_storage_dirty() -> None:
    """Oznacza, że dane, motyw lub status skrótu uległy zmianie i mają trafić do localStorage."""
    st.session_state.storage_synced = True
    st.session_state.storage_write_rev += 1
    st.session_state.storage_dirty = True


def sync_device_storage(valid_themes: set[str]) -> None:
    """Dwukierunkowa synchronizacja listy badań, motywu i statusu skrótu z pamięcią urządzenia."""
    is_write = bool(st.session_state.storage_dirty)
    payload_json = (
        json.dumps(st.session_state.saved_exams, ensure_ascii=False)
        if is_write
        else ""
    )

    with st.container():
        st.markdown('<div class="storage-bridge-marker"></div>', unsafe_allow_html=True)
        result = _storage_widget(
            mode="write" if is_write else "read",
            write_rev=int(st.session_state.storage_write_rev),
            exams_json=payload_json,
            theme_mode=str(st.session_state.get("theme_mode", "auto")),
            shortcut_installed=bool(st.session_state.get("shortcut_installed", False)),
            key="diagnoplan_device_storage_bridge",
            default=None,
        )

    if not isinstance(result, dict):
        return

    if isinstance(result.get("device"), dict):
        st.session_state.device_info = result["device"]
    if "persistent" in result:
        st.session_state.storage_persistent = bool(result["persistent"])
    if "is_standalone" in result:
        st.session_state.is_standalone = bool(result["is_standalone"])

    status = result.get("status")

    if status == "loaded" and not st.session_state.storage_synced:
        raw_json = result.get("exams_json", "[]")
        try:
            parsed = json.loads(raw_json) if isinstance(raw_json, str) else []
        except json.JSONDecodeError:
            parsed = []

        loaded_exams = sanitize_exams_list(parsed)
        loaded_theme = result.get("theme_mode", "auto")
        loaded_shortcut = bool(result.get("shortcut_installed", False))
        is_standalone = bool(result.get("is_standalone", False))
        detected_via_url = bool(st.session_state.get("shortcut_installed", False))

        st.session_state.saved_exams = loaded_exams
        if loaded_theme in valid_themes:
            st.session_state.theme_mode = loaded_theme
        st.session_state.shortcut_installed = bool(detected_via_url or loaded_shortcut or is_standalone)
        st.session_state.storage_synced = True

        # Jeśli wykryto uruchomienie ze skrótu (?skrot=1), zapisz ten stan trwale w pamięci urządzenia
        # (dopiero po wczytaniu zapisanych badań, aby nic nie nadpisać)
        if detected_via_url and not loaded_shortcut:
            mark_device_storage_dirty()

        st.rerun()

    elif status == "shortcut_installed":
        if not st.session_state.shortcut_installed:
            st.session_state.shortcut_installed = True
            st.rerun()

    elif status == "written":
        ack_rev = result.get("write_rev", 0)
        if ack_rev >= st.session_state.storage_write_rev:
            st.session_state.storage_dirty = False
