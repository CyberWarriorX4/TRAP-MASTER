# Extreme Nightmare
Ekstrak semua fail dan buka Preview.html. Pilih cabaran, tekan Jeda dan gunakan anak panah untuk melihat bingkai satu demi satu. Perlanggaran menunjukkan kawasan interaksi termasuk lantai, bahaya dan zon fizik.

## Integrasi
Setiap kategori mengandungi sepuluh profil JSON. manifest.json menghimpunkan profil sama. Individual_PNG ialah pose contoh. Spritesheets mengandungi 12 bingkai 320×192 dari kiri ke kanan. Animation_Frames mengandungi salinan berasingan. Gunakan penskalaan nearest-neighbour dan sauh (160,144) pada paras tanah. Koordinat piksel dari kiri atas, y ke bawah.

Selepas activation, gunakan t = max(0, masa_ms - delayMs) × speed. Pilih indeks floor(t / 120). Untuk cycle gunakan baki bahagi 12. Untuk hold atau respawn hadkan indeks pada 11 sehingga bilik dimulakan semula. Pulihkan jam dan pencetus semasa pemain muncul semula. Laraskan settings dalam profil untuk enjin anda. Untuk game asal, sunting manifest.json dan jalankan python3 src/nightmare_sync.py dari akar projek.

colliders ialah segi empat x,y,w,h mengikut bingkai. solid dan crumb menyokong kaki, ghost ialah ilusi, wall menghalang gerakan, danger membunuh. hunter aktif selepas pencetus. Zon lain mengubah fizik atau destinasi mengikut kind. Gunakan solution sebagai petunjuk. Pergerakan kamera, pengejar, kawalan dan gabungan beberapa bilik dikendalikan oleh game.
