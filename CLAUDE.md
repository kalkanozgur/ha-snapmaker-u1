# Proje kuralları — snapmaker-u1

Genel kurallar: @CLAUDE-RULES.md (ortak kopya, elle düzenleme; bu dosya yalnız sapmaları ve projeye özel kuralları yazar).
Rol: senior yazılımcı (Python, Home Assistant).

## Proje özel
- Kaynak bilgi: `E:\Documents\Projects\rd\xanpi` (stok U1 kamera bulgusu, `software/scripts/u1-cam-keepalive.py`, dashboard kartı). Yeniden araştırma yapma; oradan kopyala.
- Moonraker durum/sıcaklık/butonları Moonraker HA entegrasyonundan gelir (marcolivierarsenault/moonraker-home-assistant). Bu entegrasyon onları yeniden yazmaz.
- Gerçek yazıcı (192.168.1.178) ve Pi (192.168.1.176) ile test yok. Canlı test kullanıcı onayıyla, baskı yokken.
- Emergency stop (acil durdurma) eklenmez.

## Python / Home Assistant
- Saf mantık `protocol.py` içinde, Home Assistant import'u yok; testler oradan.
- Ağ çağrısı yalnız `__init__.py` (keepalive) ve `camera.py`.
- Yeni bağımlılık eklenmez (`requirements: []`). `pytest` veya `pytest-homeassistant-custom-component` kurulmaz; testler `unittest`.
- Websocket yalnız `ws://host/websocket`; HTTP `/server/jsonrpc` `camera.start_monitor` için çalışmaz.
- Kullanıcı HA 2026.11 kullanıyor; HACS orada çalışmıyor, elle `custom_components` kopyası.

## Commit kapsamları
`feat(sw): …` `fix(sw): …` `docs: …` `chore: …`
Commit sonunda: `Agent: Claude Code · claude-opus-5-5 · effort ?` ve `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
Push, GitHub repo oluşturma, tag: yok (kullanıcı onayı).
