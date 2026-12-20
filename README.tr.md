# Snapmaker U1 kamerası (Home Assistant custom integration)

Snapmaker U1'in stok kamera karesini (`monitor.jpg`) canlı tutar ve Home Assistant'ta kamera varlığı olarak gösterir. Stok firmware, son `camera.start_monitor` çağrısından yaklaşık 6 dakika sonra kamerayı kapatır; bu yüzden entegrasyon baskı çalışırken veya duraklatılmışken her 10 sn'de bir çağrıyı yeniden gönderir.

English: [README.md](README.md)

| Alan | Değer |
|---|---|
| Durum | Prototip |
| Modüller | software (Home Assistant custom integration) |
| Başlangıç | 2026-12-20 |

## Özellikler
- Config flow: yazıcı adresi (IP veya ad) girilir. API anahtarı yok.
- Kamera varlığı: `/server/files/camera/monitor.jpg` anlık görüntüsü.
- Keepalive: `print_stats.state` `printing` veya `paused` iken Moonraker websocket üzerinden `camera.start_monitor`.
- Seçenek: "Baskı yokken de kamera açık kalsın" (varsayılan kapalı).
- Örnek dashboard kartı: `examples/dashboard-card.yaml`. Moonraker entegrasyonu varlıkları ve bu kamerayı kullanır. Acil durdurma bilinçli olarak yok; tüm yazıcı gücünü keser.

## Klasör yapısı
```
snapmaker-u1/
├─ custom_components/snapmaker_u1/   entegrasyon (config_flow, camera, keepalive __init__, protocol)
├─ examples/dashboard-card.yaml      örnek Lovelace kartı
├─ tests/test_protocol.py            birim testleri (ağ yok, Home Assistant gerekmez)
├─ docs/                             gereksinimler, devlog, kararlar
└─ hacs.json, manifest.json          HACS uyumlu yapı
```

## Hızlı başlangıç
1. HACS: `https://github.com/kalkanozgur/ha-snapmaker-u1` adresini özel depo (tür: Integration) olarak ekleyin ya da `custom_components/snapmaker_u1` klasörünü elle `<config>/custom_components/` içine kopyalayın.
2. Home Assistant'ı yeniden başlatın. Baskı yokken veya güvenli olduğunu doğruladıktan sonra yapın.
3. Ayarlar > Cihazlar ve hizmetler > Entegrasyon ekle > Snapmaker U1. Adresi girin.
4. Testler: `python -m unittest discover -s tests -v`

## Sınırlar
- Moonraker ve U1, Home Assistant'tan erişilebilir olmalı. Port 80 (`/websocket` ve HTTP sorgusu) kullanılır.
- Yalnız stok firmware 1.4.1 ile doğrulandı. Diğer sürümlerde farklı olabilir.
- Kamera anlık görüntüdür (~10 sn), canlı yayın değil.

## Yapay zeka ajanı devri
Güncel durum için `HANDOFF.md`, kurallar için `CLAUDE.md`.
