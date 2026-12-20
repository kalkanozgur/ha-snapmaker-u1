# HANDOFF — snapmaker-u1
**Güncelleme:** 2026-12-20 · **Güncelleyen:** Claude Code

## Durum
Entegrasyon iskeleti ve birim testleri hazır (7/7). Canlı test yok.

## Son yapılanlar
- Config flow, kamera, keepalive, seçenek, README EN+TR, örnek kart, ADR-0001.

## Açık sorun / blokaj
- Canlı doğrulama yapılmadı (yazıcı baskıda; istek gönderilmedi).

## Açık sorular
- Repo yayını (GitHub public) ve adı: kullanıcı onayı bekleniyor.
- HA'ya kurulum zamanı: baskı bittikten sonra; HA yeniden başlatma kullanıcı onayıyla.

## Yapılacaklar
- [ ] Kullanıcı onayıyla HA'ya kopyala, yeniden başlat, entegrasyonu ekle (baskı yokken)
- [ ] Baskıda kamera karesi ve keepalive logunu kontrol et

## Sıradaki adımlar
1. Kullanıcı onayı: HA'ya kurulum
2. Canlı test (baskı sırasında)
3. Yayın kararı (GitHub public repo)

## Dokunma
- Gerçek yazıcı (192.168.1.178) ve Pi (192.168.1.176): istek yok
- xanpi projesi: değiştirme

## Kritik dosyalar
- `custom_components/snapmaker_u1/protocol.py` — saf mantık
- `custom_components/snapmaker_u1/__init__.py` — keepalive döngüsü

## Doğrulama
- `python -m unittest discover -s tests -v` (7 test)

## Kısıtlar / kararlar
- ADR-0001. HA 2026.11, HACS çalışmıyor; Moonraker elle kurulu.
