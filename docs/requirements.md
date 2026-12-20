# Gereksinimler — snapmaker-u1

## Amaç
Snapmaker U1 kamerasını (stok firmware) Home Assistant'ta kullanılabilir kılmak; baskı sırasında kamera karesini canlı tutmak.

## Fonksiyonel
- Host girişi ile config flow (API anahtarı yok).
- Kamera varlığı: `monitor.jpg` anlık görüntüsü.
- Keepalive: baskı/duraklatma iken 10 sn'de bir `camera.start_monitor`.
- Seçenek: baskı yokken de açık tut (varsayılan kapalı).
- Acil durdurma yok (tüm gücü keser).

## Ağ / protokol
- Moonraker port 80: HTTP `/printer/objects/query?print_stats=state`, websocket `/websocket` (JSON-RPC).
- `camera.start_monitor` `{"domain":"lan","interval":0}`; stop yanıt vermiyor; ~6 dk sonra kapanır.

## Kabul kriterleri
- Baskı sırasında `monitor.jpg` 200 döner ve kamera varlığı kare gösterir. (TBD: canlı test, kullanıcı onayıyla)
- Baskı yokken (varsayılan) yazıcıya start gönderilmez. Birim testiyle doğrulandı.
- Birim testleri ağsız çalışır.
