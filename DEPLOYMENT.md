# Deployment Birthday Website — Ustadzah Afrida

## Local Preview

Jalankan preview dari folder root project, yaitu folder yang berisi `index.html`.

```bash
python -m http.server 8000
```

Lalu buka `http://localhost:8000` di browser. Python hanya digunakan sebagai server preview lokal; website production tetap berupa HTML, CSS, dan JavaScript murni. Alternatifnya, gunakan extension static server seperti Live Server.

Hentikan server dengan `Ctrl+C` setelah selesai menguji. Periksa cover, musik, ketiga video, seluruh foto, lightbox, tombol navigasi, swipe mobile, dan Google Meet.

## Deploy Vercel

1. Push project ke repository GitHub.
2. Login ke [Vercel](https://vercel.com/).
3. Pilih **Add New → Project**.
4. Import repository GitHub project ini.
5. Pilih **Framework Preset: Other**.
6. Jangan tambahkan build command karena project hanya menggunakan HTML, CSS, dan JavaScript.
7. Pastikan **Root Directory** adalah folder yang langsung berisi `index.html`. Jika `index.html` berada di root repository, biarkan pengaturan root pada nilai default.
8. Deploy project.
9. Setelah selesai, buka URL public yang diberikan Vercel.
10. Uji kembali seluruh foto, video, audio, gallery, lightbox, dan tombol Google Meet dari URL production.

## Deploy GitHub Pages

1. Push project ke repository GitHub.
2. Buka repository tersebut di GitHub.
3. Pilih **Settings → Pages**.
4. Pada bagian **Build and deployment**, pilih **Deploy from a branch**.
5. Pilih branch yang digunakan, biasanya `main`, lalu pilih folder `/(root)`.
6. Simpan dan tunggu proses publish selesai.
7. Buka URL GitHub Pages yang ditampilkan, misalnya `https://username.github.io/nama-repository/`.
8. Uji kembali seluruh media dan interaksi website.

Seluruh asset menggunakan path relatif sehingga kompatibel dengan deployment pada subpath GitHub Pages.

## Update Website

Jika deployment terhubung ke repository Git, lakukan perubahan lalu jalankan:

```bash
git add .
git commit -m "Update website"
git push
```

Vercel akan memulai deployment baru secara otomatis. GitHub Pages juga akan memperbarui website mengikuti workflow Pages yang digunakan.

## Troubleshooting

### Gambar tidak muncul

- Pastikan nama file, huruf besar/kecil, dan extension sama persis dengan file di folder `static/photos/`.
- Pastikan folder media ikut di-push ke repository dan tidak masuk `.gitignore`.
- Buka Developer Tools browser dan periksa request yang berstatus 404.

### Video tidak muncul atau tidak dapat diputar

- Pastikan `video1.mp4`, `video2.mp4`, dan `video3.mp4` tersedia di `static/videos/` dan berhasil ter-upload.
- Tunggu file video selesai diunduh pada koneksi yang lambat. File media original tidak dikompresi oleh project ini.
- Pastikan hosting tidak menolak file karena batas ukuran akun atau repository.

### Musik tidak berjalan otomatis

Browser modern memblokir autoplay audio sebelum interaksi pengguna. Tekan **Buka Undangan** terlebih dahulu. Jika musik masih dijeda, tekan tombol musik di kanan bawah.

### Path asset menghasilkan 404

- Jalankan atau deploy dari folder yang berisi `index.html`, `css/`, `js/`, dan `static/`.
- Pertahankan path relatif seperti `./static/photos/foto1.jpeg`; jangan mengubahnya menjadi `/static/...`.
- Pada Vercel, pastikan **Root Directory** menunjuk ke folder tempat `index.html` berada.

### Google Meet tidak terbuka

- Pastikan browser mengizinkan pembukaan tab baru dari klik pengguna.
- Pastikan koneksi internet tersedia dan akun yang digunakan memiliki izin untuk masuk ke meeting.
- Jangan mengubah URL Google Meet pada `index.html`.

### Deployment menampilkan 404

- Pastikan file bernama tepat `index.html` dan berada di directory yang dipublish.
- Untuk Vercel, gunakan **Framework Preset: Other** tanpa build command.
- Untuk GitHub Pages, pastikan branch dan folder publish sudah benar serta proses deployment Pages sudah selesai.

### Website terlihat berbeda di mobile

- Pastikan halaman tidak dibuka dalam mode desktop browser.
- Bersihkan cache lalu muat ulang halaman setelah deployment terbaru.
- Uji pada orientasi portrait dan landscape. Jika ada masalah, catat ukuran viewport dan elemen yang terpotong agar dapat diperbaiki secara tepat.
