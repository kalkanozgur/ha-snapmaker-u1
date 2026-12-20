# ADR-0001: Proje başlangıcı
- Tarih: 2026-12-20
- Durum: Kabul

## Bağlam
Stok U1 kamerası yalnız WebSocket `camera.start_monitor` ile `monitor.jpg` yazar ve ~6 dk sonra kapanır. xanpi'de bu betikle çözüldü, ama HA tarafında bağımsız bir eklenti olarak paketlenmesi istendi. HA 2026.11'de HACS çalışmıyor.

## Karar
- Custom integration `snapmaker_u1`, yalnız keepalive + snapshot kamera. Moonraker entegrasyonu yeniden yazılmaz.
- Saf mantık ayrı modülde; testler `unittest` (yeni bağımlılık yok).
- HACS uyumlu yapı, ama birincil kurulum elle `custom_components`.
- Acil durdurma eklenmez.

## Sonuçlar
- Artı: küçük, bağımlılıksız, test edilebilir.
- Eksi: keepalive kullanıcının stok firmware'ine bağlı; canlı doğrulama yapılmadı.
- Risk: HA aiohttp/ws API'leri gerçek HA 2026.11'de doğrulanmadı.
