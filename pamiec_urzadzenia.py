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
  const CITY_KEY = "diagnoplan_user_city_v1";
  const FALLBACK_URL = "https://diagnoplan.streamlit.app";

  let hasSentInitialRead = false;
  let hasTriedAutoIp = false;
  let lastWrittenRev = -1;
  let lastLocateRev = 0;

  function postToStreamlit(type, extra) {
    const msg = Object.assign({ isStreamlitMessage: true, type: type }, extra || {});
    window.parent.postMessage(msg, "*");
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
    if (!store) return { exams_json: "[]", theme_mode: "auto", user_city: "" };
    try {
      const exams = store.getItem(EXAMS_KEY) || "[]";
      const theme = store.getItem(THEME_KEY) || "auto";
      const city = store.getItem(CITY_KEY) || "";
      return { exams_json: exams, theme_mode: theme, user_city: city };
    } catch (e) {
      return { exams_json: "[]", theme_mode: "auto", user_city: "" };
    }
  }

  function writeStorage(store, examsJson, themeMode, userCity) {
    if (!store) return false;
    try {
      if (typeof examsJson === "string") {
        store.setItem(EXAMS_KEY, examsJson);
      }
      if (typeof themeMode === "string" && themeMode) {
        store.setItem(THEME_KEY, themeMode);
      }
      if (typeof userCity === "string") {
        if (userCity.trim()) {
          store.setItem(CITY_KEY, userCity.trim());
        } else {
          store.removeItem(CITY_KEY);
        }
      }
      return true;
    } catch (e) {
      return false;
    }
  }

  function fetchWithTimeout(url, ms) {
    return new Promise(function (resolve, reject) {
      const timer = setTimeout(function () { reject(new Error("timeout")); }, ms);
      fetch(url, { mode: "cors", cache: "no-store" })
        .then(function (r) {
          clearTimeout(timer);
          if (!r.ok) throw new Error("http_" + r.status);
          return r.json();
        })
        .then(resolve)
        .catch(function (err) {
          clearTimeout(timer);
          reject(err);
        });
    });
  }

  async function lookupIpLocation() {
    // 1. geojs.io (szybkie, HTTPS, przyjazne CORS)
    try {
      const d = await fetchWithTimeout("https://get.geojs.io/v1/ip/geo.json", 3500);
      const lat = parseFloat(d && d.latitude);
      const lon = parseFloat(d && d.longitude);
      if (isFinite(lat) && isFinite(lon)) {
        const cc = String((d && d.country_code) || "").toUpperCase();
        if (cc === "PL" || (lat >= 48.8 && lat <= 55.2 && lon >= 13.8 && lon <= 24.5)) {
          return {
            source: "ip",
            lat: lat,
            lon: lon,
            city: String((d && d.city) || "").trim()
          };
        }
      }
    } catch (e) {}

    // 2. ipwho.is (zapasowe darmowe API CORS)
    try {
      const d = await fetchWithTimeout("https://ipwho.is/?lang=pl", 3500);
      const lat = parseFloat(d && d.latitude);
      const lon = parseFloat(d && d.longitude);
      if (d && d.success !== false && isFinite(lat) && isFinite(lon)) {
        const cc = String(d.country_code || "").toUpperCase();
        if (cc === "PL" || (lat >= 48.8 && lat <= 55.2 && lon >= 13.8 && lon <= 24.5)) {
          return {
            source: "ip",
            lat: lat,
            lon: lon,
            city: String(d.city || "").trim()
          };
        }
      }
    } catch (e) {}

    return null;
  }

  function requestGpsOnce() {
    return new Promise(function (resolve, reject) {
      if (!navigator.geolocation) {
        reject("no_api");
        return;
      }
      let settled = false;
      const guard = setTimeout(function () {
        if (!settled) {
          settled = true;
          reject("timeout");
        }
      }, 7500);

      try {
        navigator.geolocation.getCurrentPosition(
          function (pos) {
            if (settled) return;
            settled = true;
            clearTimeout(guard);
            if (pos && pos.coords && isFinite(pos.coords.latitude) && isFinite(pos.coords.longitude)) {
              resolve({
                source: "gps",
                lat: pos.coords.latitude,
                lon: pos.coords.longitude,
                city: ""
              });
            } else {
              reject("empty_coords");
            }
          },
          function (err) {
            if (settled) return;
            settled = true;
            clearTimeout(guard);
            reject(err && err.code ? ("code_" + err.code) : "denied");
          },
          { enableHighAccuracy: false, timeout: 7000, maximumAge: 300000 }
        );
      } catch (e) {
        if (!settled) {
          settled = true;
          clearTimeout(guard);
          reject("blocked");
        }
      }
    });
  }

  async function runActiveLocate(locateRev, device, env) {
    let gpsFailReason = "";
    try {
      const gpsLoc = await requestGpsOnce();
      postToStreamlit("streamlit:setComponentValue", {
        dataType: "json",
        value: {
          status: "located",
          locate_rev: locateRev,
          location: gpsLoc,
          device: device,
          persistent: env.persistent
        }
      });
      return;
    } catch (reason) {
      gpsFailReason = String(reason || "blocked");
    }

    const ipLoc = await lookupIpLocation();
    if (ipLoc) {
      ipLoc.gps_fallback_reason = gpsFailReason;
      postToStreamlit("streamlit:setComponentValue", {
        dataType: "json",
        value: {
          status: "located",
          locate_rev: locateRev,
          location: ipLoc,
          device: device,
          persistent: env.persistent
        }
      });
      return;
    }

    postToStreamlit("streamlit:setComponentValue", {
      dataType: "json",
      value: {
        status: "locate_failed",
        locate_rev: locateRev,
        reason: gpsFailReason,
        device: device,
        persistent: env.persistent
      }
    });
  }

  async function runSilentIpSuggestion(device, env) {
    if (hasTriedAutoIp) return;
    hasTriedAutoIp = true;
    const ipLoc = await lookupIpLocation();
    if (ipLoc) {
      postToStreamlit("streamlit:setComponentValue", {
        dataType: "json",
        value: {
          status: "ip_suggested",
          location: ipLoc,
          device: device,
          persistent: env.persistent
        }
      });
    }
  }

  window.addEventListener("message", function (event) {
    const data = event.data;
    if (!data || data.type !== "streamlit:render") return;

    const args = data.args || {};
    const mode = args.mode || "read";
    const writeRev = typeof args.write_rev === "number" ? args.write_rev : 0;
    const locateRev = typeof args.locate_rev === "number" ? args.locate_rev : 0;

    const env = getStore();
    const device = detectDevice();
    device.id = ensureDeviceId(env.store);

    // 1. Zapis danych do pamięci urządzenia ma najwyższy priorytet
    if (mode === "write") {
      if (writeRev > lastWrittenRev) {
        const ok = writeStorage(env.store, args.exams_json, args.theme_mode, args.user_city);
        lastWrittenRev = writeRev;
        hasSentInitialRead = true;
        postToStreamlit("streamlit:setComponentValue", {
          dataType: "json",
          value: {
            status: "written",
            write_rev: writeRev,
            device: device,
            persistent: env.persistent && ok
          }
        });
      }
      return;
    }

    // 2. Pierwsze wczytanie z pamięci urządzenia
    if (!hasSentInitialRead) {
      hasSentInitialRead = true;
      const saved = readStorage(env.store);
      postToStreamlit("streamlit:setComponentValue", {
        dataType: "json",
        value: {
          status: "loaded",
          exams_json: saved.exams_json,
          theme_mode: saved.theme_mode,
          user_city: saved.user_city,
          device: device,
          persistent: env.persistent
        }
      });
      // Cicha sugestia po IP w tle, jeśli pacjent nie zapisał jeszcze miasta na tym urządzeniu
      if (!saved.user_city) {
        setTimeout(function () { runSilentIpSuggestion(device, env); }, 450);
      }
      return;
    }

    // 3. Aktywne żądanie wykrycia lokalizacji po kliknięciu przycisku "Wykryj lokalizację"
    if (locateRev > lastLocateRev) {
      lastLocateRev = locateRev;
      runActiveLocate(locateRev, device, env);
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
    comp_dir = Path(tempfile.gettempdir()) / "diagnoplan_device_storage_v6"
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
    if "saved_user_city" not in st.session_state:
        st.session_state.saved_user_city = ""
    if "detected_location" not in st.session_state:
        st.session_state.detected_location = None
    if "locate_request_rev" not in st.session_state:
        st.session_state.locate_request_rev = 0
    if "locate_ack_rev" not in st.session_state:
        st.session_state.locate_ack_rev = 0
    if "locate_status" not in st.session_state:
        st.session_state.locate_status = "idle"  # idle | pending | ok | failed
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
    """Oznacza, że dane, motyw lub zapisana miejscowość uległy zmianie i mają trafić do localStorage."""
    st.session_state.storage_synced = True
    st.session_state.storage_write_rev += 1
    st.session_state.storage_dirty = True


def request_device_location() -> None:
    """Uruchamia jednorazowe wykrywanie lokalizacji (GPS z zapasowym fallbackiem IP) po stronie przeglądarki."""
    st.session_state.locate_request_rev = int(st.session_state.get("locate_request_rev", 0)) + 1
    st.session_state.locate_status = "pending"


def _sanitize_location_payload(raw_loc: object) -> dict | None:
    if not isinstance(raw_loc, dict):
        return None
    try:
        lat = float(raw_loc.get("lat"))
        lon = float(raw_loc.get("lon"))
    except (TypeError, ValueError):
        return None
    if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
        return None
    source = str(raw_loc.get("source", "ip"))
    if source not in ("gps", "ip"):
        source = "ip"
    return {
        "source": source,
        "lat": lat,
        "lon": lon,
        "city": str(raw_loc.get("city", "") or "").strip(),
        "gps_fallback_reason": str(raw_loc.get("gps_fallback_reason", "") or ""),
    }


def sync_device_storage(valid_themes: set[str]) -> None:
    """Dwukierunkowa synchronizacja listy badań, motywu, zapisanego miasta i lokalizacji z przeglądarką."""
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
            locate_rev=int(st.session_state.get("locate_request_rev", 0)),
            exams_json=payload_json,
            theme_mode=str(st.session_state.get("theme_mode", "auto")),
            user_city=str(st.session_state.get("saved_user_city", "")),
            key="diagnoplan_device_storage_bridge",
            default=None,
        )

    if not isinstance(result, dict):
        return

    if isinstance(result.get("device"), dict):
        st.session_state.device_info = result["device"]
    if "persistent" in result:
        st.session_state.storage_persistent = bool(result["persistent"])

    status = result.get("status")

    if status == "loaded" and not st.session_state.storage_synced:
        raw_json = result.get("exams_json", "[]")
        try:
            parsed = json.loads(raw_json) if isinstance(raw_json, str) else []
        except json.JSONDecodeError:
            parsed = []

        loaded_exams = sanitize_exams_list(parsed)
        loaded_theme = result.get("theme_mode", "auto")
        loaded_city = str(result.get("user_city", "") or "").strip()

        st.session_state.saved_exams = loaded_exams
        if loaded_theme in valid_themes:
            st.session_state.theme_mode = loaded_theme
        if loaded_city:
            st.session_state.saved_user_city = loaded_city
            if not st.session_state.get("facilities_city_query"):
                st.session_state.facilities_city_query = loaded_city
        st.session_state.storage_synced = True
        st.rerun()

    elif status == "written":
        ack_rev = result.get("write_rev", 0)
        if ack_rev >= st.session_state.storage_write_rev:
            st.session_state.storage_dirty = False

    elif status == "ip_suggested":
        loc = _sanitize_location_payload(result.get("location"))
        if loc and st.session_state.get("detected_location") is None:
            st.session_state.detected_location = loc
            st.rerun()

    elif status == "located":
        ack_loc = int(result.get("locate_rev", 0))
        if ack_loc > int(st.session_state.get("locate_ack_rev", 0)):
            st.session_state.locate_ack_rev = ack_loc
            loc = _sanitize_location_payload(result.get("location"))
            if loc:
                st.session_state.detected_location = loc
                st.session_state.locate_status = "ok"
            else:
                st.session_state.locate_status = "failed"
            st.rerun()

    elif status == "locate_failed":
        ack_loc = int(result.get("locate_rev", 0))
        if ack_loc > int(st.session_state.get("locate_ack_rev", 0)):
            st.session_state.locate_ack_rev = ack_loc
            st.session_state.locate_status = "failed"
            st.rerun()
