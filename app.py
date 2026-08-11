
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="id">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Ulang Tahun Ustadzah Afrida</title>

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            font-family: Georgia, serif;
            background: #faf7f2;
            color: #4b3b2c;
            overflow-x: hidden;
        }


        /* =========================
           COVER
        ========================= */

        .cover {
            position: fixed;
            inset: 0;
            z-index: 9999;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            overflow: hidden;

            transition:
                opacity 1s ease,
                visibility 1s ease;
        }

        .cover.hide {
            opacity: 0;
            visibility: hidden;
            pointer-events: none;
        }

        .cover-image {
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .cover-overlay {
            position: absolute;
            inset: 0;

            background:
                linear-gradient(
                    rgba(25,18,12,.45),
                    rgba(25,18,12,.75)
                );
        }

        .cover-card {
            position: relative;
            z-index: 2;

            width: calc(100% - 40px);
            max-width: 650px;

            padding: 50px 25px;

            background: rgba(255,255,255,.94);

            border-radius: 30px;

            box-shadow:
                0 25px 70px rgba(0,0,0,.35);

            animation: coverIn 1.3s ease;
        }

        @keyframes coverIn {

            from {
                opacity: 0;
                transform:
                    translateY(50px)
                    scale(.95);
            }

            to {
                opacity: 1;
                transform:
                    translateY(0)
                    scale(1);
            }
        }

        .cover-small {
            font-family: Arial, sans-serif;
            font-size: 12px;
            letter-spacing: 4px;
            text-transform: uppercase;
            color: #9b8064;
        }

        .cover-card h1 {
            font-size:
                clamp(38px, 8vw, 65px);

            color: #604936;
            margin: 22px 0;
            line-height: 1.1;
        }

        .cover-card p {
            font-size: 19px;
            line-height: 1.7;
            color: #705d4b;
        }

        .open-button {
            margin-top: 30px;

            border: none;

            padding: 17px 38px;

            border-radius: 50px;

            background: #604936;
            color: white;

            font-size: 16px;
            font-weight: bold;

            cursor: pointer;

            box-shadow:
                0 10px 25px rgba(0,0,0,.2);

            transition: .3s;
        }

        .open-button:hover {
            transform: translateY(-4px);
            background: #463425;
        }


        /* =========================
           MUSIK
        ========================= */

        .music-button {
            position: fixed;

            right: 20px;
            bottom: 20px;

            z-index: 9998;

            width: 55px;
            height: 55px;

            border-radius: 50%;
            border: none;

            background: #604936;
            color: white;

            font-size: 22px;

            cursor: pointer;

            box-shadow:
                0 8px 25px rgba(0,0,0,.25);

            display: none;
        }

        .music-button.show {
            display: block;
        }

        .music-button.playing {
            animation:
                rotateMusic 3s linear infinite;
        }

        @keyframes rotateMusic {

            from {
                transform: rotate(0deg);
            }

            to {
                transform: rotate(360deg);
            }
        }


        /* =========================
           HERO
        ========================= */

        .hero {
            min-height: 100vh;

            position: relative;

            display: flex;
            align-items: center;
            justify-content: center;

            text-align: center;

            overflow: hidden;
        }

        .hero video {
            position: absolute;
            inset: 0;

            width: 100%;
            height: 100%;

            object-fit: cover;
        }

        .hero-overlay {
            position: absolute;
            inset: 0;

            background:
                linear-gradient(
                    rgba(25,18,12,.4),
                    rgba(25,18,12,.7)
                );
        }

        .hero-card {
            position: relative;
            z-index: 2;

            width: calc(100% - 40px);
            max-width: 700px;

            padding: 50px 30px;

            background: rgba(255,255,255,.94);

            border-radius: 28px;

            box-shadow:
                0 25px 60px rgba(0,0,0,.3);
        }

        .hero-small {
            font-family: Arial, sans-serif;

            font-size: 13px;

            letter-spacing: 4px;

            text-transform: uppercase;

            color: #9b8064;
        }

        .hero h2 {
            font-size:
                clamp(45px, 9vw, 80px);

            color: #604936;

            margin: 25px 0;
        }

        .nama {
            font-size: 23px;
            line-height: 1.7;
        }


        /* =========================
           SECTION
        ========================= */

        section {
            max-width: 1000px;
            margin: auto;
            padding: 90px 20px;
        }

        .judul {
            text-align: center;
            margin-bottom: 50px;
        }

        .judul h2 {
            font-size:
                clamp(32px, 6vw, 45px);

            color: #604936;

            margin-bottom: 15px;
        }

        .judul p {
            color: #927c66;
        }

        .divider {
            width: 90px;
            height: 2px;

            background: #b9a18a;

            margin: 20px auto;
        }


        /* =========================
           UCAPAN
        ========================= */

        .ucapan {
            max-width: 850px;

            margin: auto;

            text-align: center;

            font-size: 19px;

            line-height: 2;
        }

        .ucapan p {
            margin-bottom: 22px;
        }

        .doa {
            font-size: 22px;
            color: #604936;
        }


        /* =========================
           FOTO DI TENGAH UCAPAN
        ========================= */

        .memory-photo {
            margin: 45px auto;

            max-width: 650px;

            opacity: 0;
            transform: translateY(50px);

            transition:
                opacity 1s ease,
                transform 1s ease;
        }

        .memory-photo.show {
            opacity: 1;
            transform: translateY(0);
        }

        .memory-photo img {
            width: 100%;

            max-height: 430px;

            object-fit: cover;

            border-radius: 28px;

            display: block;

            box-shadow:
                0 20px 45px rgba(0,0,0,.18);
        }

        .memory-caption {
            margin-top: 14px;

            font-size: 14px;

            font-family: Arial, sans-serif;

            color: #927c66;
        }


        /* =========================
           VIDEO
        ========================= */

        .video-section {
            max-width: none;
            background: #eee5da;
        }

        .video-container {
            max-width: 900px;
            margin: auto;
        }

        .video-container video {
            width: 100%;

            border-radius: 25px;

            display: block;

            box-shadow:
                0 20px 45px rgba(0,0,0,.2);
        }


        /* =========================
           GALERI
        ========================= */

        .gallery {
            display: grid;

            grid-template-columns:
                repeat(
                    auto-fit,
                    minmax(210px, 1fr)
                );

            gap: 22px;
        }

        .gallery-item {
            opacity: 0;

            transform: translateY(70px);

            transition: all 1s ease;
        }

        .gallery-item.show {
            opacity: 1;
            transform: translateY(0);
        }

        .gallery-item img {
            width: 100%;

            height: 280px;

            object-fit: cover;

            border-radius: 22px;

            cursor: pointer;

            box-shadow:
                0 10px 25px rgba(0,0,0,.15);

            transition: .3s;
        }

        .gallery-item img:hover {
            transform: scale(1.04);
        }


        /* =========================
           LIGHTBOX
        ========================= */

        .lightbox {
            position: fixed;

            inset: 0;

            background:
                rgba(0,0,0,.93);

            z-index: 10000;

            display: none;

            align-items: center;
            justify-content: center;
        }

        .lightbox.active {
            display: flex;
        }

        .lightbox img {
            max-width: 85%;
            max-height: 80vh;

            border-radius: 15px;
        }

        .close,
        .prev,
        .next {
            position: absolute;

            color: white;

            cursor: pointer;

            user-select: none;
        }

        .close {
            top: 15px;
            right: 25px;

            font-size: 50px;
        }

        .prev,
        .next {
            top: 50%;

            transform:
                translateY(-50%);

            font-size: 60px;

            padding: 20px;
        }

        .prev {
            left: 5px;
        }

        .next {
            right: 5px;
        }

        .counter {
            position: absolute;

            bottom: 20px;

            color: white;

            font-family: Arial;
        }


        /* =========================
           GOOGLE MEET
        ========================= */

        .meet {
            max-width: none;

            text-align: center;

            background: #e8ded1;
        }

        .meet-content {
            max-width: 700px;
            margin: auto;
        }

        .meet h2 {
            font-size: 43px;

            color: #604936;

            margin-bottom: 20px;
        }

        .meet p {
            font-size: 18px;

            line-height: 1.8;

            margin-bottom: 30px;
        }

        .button {
            display: inline-block;

            padding: 18px 40px;

            border-radius: 50px;

            background: #604936;

            color: white;

            text-decoration: none;

            font-family: Arial;

            font-weight: bold;

            transition: .3s;
        }

        .button:hover {
            transform: translateY(-4px);
            background: #463425;
        }


        /* =========================
           FOOTER
        ========================= */

        footer {
            text-align: center;

            padding: 35px;

            color: #927c66;

            font-family: Arial;
        }


        /* =========================
           HP
        ========================= */

        @media(max-width:600px) {

            .cover-card {
                padding: 40px 20px;
            }

            .cover-card h1 {
                font-size: 42px;
            }

            section {
                padding: 65px 18px;
            }

            .gallery {
                grid-template-columns:
                    repeat(2, 1fr);

                gap: 12px;
            }

            .gallery-item img {
                height: 200px;
            }

            .prev,
            .next {
                font-size: 40px;
            }

            .lightbox img {
                max-width: 90%;
                max-height: 70vh;
            }

            .memory-photo img {
                max-height: 350px;
            }
        }

    </style>

</head>


<body>


    <!-- =========================
         MUSIK
    ========================= -->

    <audio
        id="backgroundMusic"
        loop
        preload="auto"
    >

        <source
            src="/static/music/lagu.mp3"
            type="audio/mpeg"
        >

    </audio>


    <button
        class="music-button"
        id="musicButton"
        onclick="toggleMusic()"
    >
        🎵
    </button>


    <!-- =========================
         COVER
    ========================= -->

    <div
        class="cover"
        id="cover"
    >

        <img
            class="cover-image"
            src="/static/photos/cover.jpeg"
            alt="Cover"
        >

        <div class="cover-overlay"></div>


        <div class="cover-card">

            <div class="cover-small">
                Sebuah Persembahan dari OSIM
            </div>

            <h1>
                Untuk Ustadzah Afrida 🤍
            </h1>

            <p>
                Ada sebuah kejutan kecil
                yang ingin kami persembahkan
                untuk Ustadzah.
            </p>

            <button
                class="open-button"
                onclick="openInvitation()"
            >
                🎁 Buka Undangan
            </button>

        </div>

    </div>


    <!-- =========================
         HERO
    ========================= -->

    <section class="hero">

        <video
            id="heroVideo"
            muted
            loop
            playsinline
        >

            <source
                src="/static/videos/video1.mp4"
                type="video/mp4"
            >

        </video>


        <div class="hero-overlay"></div>


        <div class="hero-card">

            <div class="hero-small">
                Sebuah Persembahan dari OSIM
            </div>

            <h2>
                Selamat<br>
                Ulang Tahun
            </h2>

            <div class="nama">

                Untuk

                <br>

                <strong>
                    Ustadzah Afrida
                </strong>

                <br>

                Pembina OSIM

            </div>

        </div>

    </section>


    <!-- =========================
         UCAPAN
    ========================= -->

    <section>

        <div class="judul">

            <h2>
                Barakallahu Fii Umrik 🌷
            </h2>

            <div class="divider"></div>

            <p>
                Sebuah ucapan penuh doa
                dari kami
            </p>

        </div>


        <div class="ucapan">


            <p>

                Selamat ulang tahun,
                Ustadzah Afrida.

            </p>


            <!-- FOTO 1 -->

            <div class="memory-photo">

                <img
                    src="/static/photos/foto1.jpeg"
                    alt="Kenangan bersama Ustadzah Afrida"
                >

                <div class="memory-caption">
                    Sebuah kenangan yang selalu kami simpan 🤍
                </div>

            </div>


            <p>

                Semoga Allah SWT senantiasa
                memberikan kesehatan,
                keberkahan umur,
                kebahagiaan, serta kemudahan
                dalam setiap langkah Ustadzah.

            </p>


            <!-- FOTO 2 -->

            <div class="memory-photo">

                <img
                    src="/static/photos/foto2.jpeg"
                    alt="Kenangan bersama Ustadzah Afrida"
                >

                <div class="memory-caption">
                    Terima kasih untuk setiap momen indah 🌷
                </div>

            </div>


            <p>

                Terima kasih telah menjadi
                pembimbing, penyemangat,
                dan sosok yang selalu
                memberikan inspirasi
                kepada kami.

            </p>


            <!-- FOTO 3 -->

            <div class="memory-photo">

                <img
                    src="/static/photos/foto3.jpeg"
                    alt="Kenangan bersama Ustadzah Afrida"
                >

                <div class="memory-caption">
                    Momen sederhana yang begitu berarti 🤍
                </div>

            </div>


            <p>

                Setiap nasihat,
                perhatian, dan kebaikan
                yang Ustadzah berikan
                akan selalu menjadi
                bagian dari kenangan
                yang kami bawa.

            </p>


            <!-- FOTO 4 -->

            <div class="memory-photo">

                <img
                    src="/static/photos/foto4.jpeg"
                    alt="Kenangan bersama Ustadzah Afrida"
                >

                <div class="memory-caption">
                    Terima kasih telah menjadi bagian dari perjalanan kami ✨
                </div>

            </div>


            <p>

                Semoga setiap ilmu,
                nasihat,
                perhatian,
                dan kebaikan yang Ustadzah
                berikan menjadi amal jariyah
                yang terus mengalir.

            </p>


            <!-- FOTO 5 -->

            <div class="memory-photo">

                <img
                    src="/static/photos/foto5.jpeg"
                    alt="Kenangan bersama Ustadzah Afrida"
                >

                <div class="memory-caption">
                    Kenangan yang akan selalu kami ingat 📸
                </div>

            </div>


            <p>

                Semoga Allah selalu memberikan
                tempat terbaik untuk Ustadzah,
                melimpahkan keberkahan dalam
                setiap langkah, serta menjadikan
                setiap perjuangan sebagai
                ibadah yang bernilai.

            </p>


            <!-- FOTO 6 -->

            <div class="memory-photo">

                <img
                    src="/static/photos/foto6.jpeg"
                    alt="Kenangan bersama Ustadzah Afrida"
                >

                <div class="memory-caption">
                    Dari kami, dengan penuh doa dan kasih 🤍
                </div>

            </div>


            <p class="doa">

                🤍 Semoga selalu dalam
                lindungan Allah SWT.

                <br><br>

                Aamiin Ya Rabbal 'Alamin.

            </p>


        </div>

    </section>


    <!-- =========================
         VIDEO 2
    ========================= -->

    <section class="video-section">

        <div class="judul">

            <h2>
                Kenangan Bersama 🎬
            </h2>

            <p>
                Sebuah video kecil untuk
                Ustadzah Afrida
            </p>

        </div>


        <div class="video-container">

            <video
                controls
                playsinline
            >

                <source
                    src="/static/videos/video2.mp4"
                    type="video/mp4"
                >

            </video>

        </div>

    </section>


    <!-- =========================
         GALERI
    ========================= -->

    <section>

        <div class="judul">

            <h2>
                Kenangan Bersama 📸
            </h2>

            <div class="divider"></div>

            <p>
                Klik foto untuk melihat slideshow
            </p>

        </div>


        <div class="gallery">


            <div class="gallery-item">
                <img
                    src="/static/photos/foto1.jpeg"
                    onclick="openPhoto(0)"
                    alt="Foto 1"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto2.jpeg"
                    onclick="openPhoto(1)"
                    alt="Foto 2"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto3.jpeg"
                    onclick="openPhoto(2)"
                    alt="Foto 3"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto4.jpeg"
                    onclick="openPhoto(3)"
                    alt="Foto 4"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto5.jpeg"
                    onclick="openPhoto(4)"
                    alt="Foto 5"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto6.jpeg"
                    onclick="openPhoto(5)"
                    alt="Foto 6"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto7.jpeg"
                    onclick="openPhoto(6)"
                    alt="Foto 7"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto8.jpeg"
                    onclick="openPhoto(7)"
                    alt="Foto 8"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto9.jpeg"
                    onclick="openPhoto(8)"
                    alt="Foto 9"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto10.jpeg"
                    onclick="openPhoto(9)"
                    alt="Foto 10"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto11.jpeg"
                    onclick="openPhoto(10)"
                    alt="Foto 11"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto12.jpeg"
                    onclick="openPhoto(11)"
                    alt="Foto 12"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto13.jpeg"
                    onclick="openPhoto(12)"
                    alt="Foto 13"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto14.jpeg"
                    onclick="openPhoto(13)"
                    alt="Foto 14"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto15.jpeg"
                    onclick="openPhoto(14)"
                    alt="Foto 15"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto16.jpeg"
                    onclick="openPhoto(15)"
                    alt="Foto 16"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto17.jpeg"
                    onclick="openPhoto(16)"
                    alt="Foto 17"
                >
            </div>


            <div class="gallery-item">
                <img
                    src="/static/photos/foto18.jpeg"
                    onclick="openPhoto(17)"
                    alt="Foto 18"
                >
            </div>


        </div>

    </section>


    <!-- =========================
         SLIDESHOW
    ========================= -->

    <div
        class="lightbox"
        id="lightbox"
    >

        <span
            class="close"
            onclick="closePhoto()"
        >
            &times;
        </span>


        <span
            class="prev"
            onclick="changePhoto(-1)"
        >
            &#10094;
        </span>


        <img
            id="bigPhoto"
            alt="Foto besar"
        >


        <span
            class="next"
            onclick="changePhoto(1)"
        >
            &#10095;
        </span>


        <div
            class="counter"
            id="counter"
        >
        </div>

    </div>


    <!-- =========================
         VIDEO 3
    ========================= -->

    <section class="video-section">

        <div class="judul">

            <h2>
                Sebelum Kita Berpisah 🤍
            </h2>

            <p>
                Satu video terakhir
                untuk Ustadzah
            </p>

        </div>


        <div class="video-container">

            <video
                controls
                playsinline
            >

                <source
                    src="/static/videos/video3.mp4"
                    type="video/mp4"
                >

            </video>

        </div>

    </section>


    <!-- =========================
         GOOGLE MEET
    ========================= -->

    <section class="meet">

        <div class="meet-content">

            <h2>
                Sampai Bertemu 🤍
            </h2>


            <p>

                Mari bergabung bersama kami
                untuk memberikan ucapan terbaik
                kepada Ustadzah Afrida.

            </p>


            <a
                class="button"
                href="https://meet.google.com/tsm-bjon-kza"
                target="_blank"
            >

                🎥 Join Google Meet

            </a>

        </div>

    </section>


    <!-- =========================
         FOOTER
    ========================= -->

    <footer>

        Dibuat dengan penuh doa
        dan kasih oleh OSIM 🤍

    </footer>


    <script>


        /* =========================
           MUSIK
        ========================= */

        const music =
            document.getElementById(
                "backgroundMusic"
            );


        const musicButton =
            document.getElementById(
                "musicButton"
            );


        let musicPlaying = false;


        function startMusic() {

            music.volume = 0.5;


            music.play()
                .then(function() {

                    musicPlaying = true;

                    musicButton.classList.add(
                        "show"
                    );

                    musicButton.classList.add(
                        "playing"
                    );

                })
                .catch(function(error) {

                    console.log(
                        "Musik gagal diputar:",
                        error
                    );

                });

        }


        function toggleMusic() {

            if (musicPlaying) {

                music.pause();

                musicPlaying = false;

                musicButton.classList.remove(
                    "playing"
                );

                musicButton.innerHTML = "🔇";

            }

            else {

                music.play()
                    .then(function() {

                        musicPlaying = true;

                        musicButton.classList.add(
                            "playing"
                        );

                        musicButton.innerHTML = "🎵";

                    });

            }

        }


        /* =========================
           BUKA UNDANGAN
        ========================= */

        function openInvitation() {

            const cover =
                document.getElementById(
                    "cover"
                );


            cover.classList.add(
                "hide"
            );


            const video =
                document.getElementById(
                    "heroVideo"
                );


            video.play().catch(
                function() {}
            );


            startMusic();


            setTimeout(
                function() {

                    cover.style.display =
                        "none";

                },
                1000
            );

        }


        /* =========================
           ANIMASI
           GALERI + FOTO UCAPAN
        ========================= */

        const animatedItems =
            document.querySelectorAll(
                ".gallery-item, .memory-photo"
            );


        const observer =
            new IntersectionObserver(
                function(entries) {

                    entries.forEach(
                        function(entry) {

                            if (
                                entry.isIntersecting
                            ) {

                                entry.target
                                    .classList
                                    .add("show");

                            }

                        }
                    );

                },
                {
                    threshold: 0.1
                }
            );


        animatedItems.forEach(
            function(item) {

                observer.observe(item);

            }
        );


        /* =========================
           SLIDESHOW
        ========================= */

        const photos = [

            "/static/photos/foto1.jpeg",
            "/static/photos/foto2.jpeg",
            "/static/photos/foto3.jpeg",
            "/static/photos/foto4.jpeg",
            "/static/photos/foto5.jpeg",
            "/static/photos/foto6.jpeg",
            "/static/photos/foto7.jpeg",
            "/static/photos/foto8.jpeg",
            "/static/photos/foto9.jpeg",
            "/static/photos/foto10.jpeg",
            "/static/photos/foto11.jpeg",
            "/static/photos/foto12.jpeg",
            "/static/photos/foto13.jpeg",
            "/static/photos/foto14.jpeg",
            "/static/photos/foto15.jpeg",
            "/static/photos/foto16.jpeg",
            "/static/photos/foto17.jpeg",
            "/static/photos/foto18.jpeg"

        ];


        let currentPhoto = 0;


        function openPhoto(index) {

            currentPhoto = index;


            document.getElementById(
                "bigPhoto"
            ).src =
                photos[currentPhoto];


            document.getElementById(
                "counter"
            ).innerText =
                (currentPhoto + 1)
                + " / "
                + photos.length;


            document.getElementById(
                "lightbox"
            ).classList.add(
                "active"
            );

        }


        function closePhoto() {

            document.getElementById(
                "lightbox"
            ).classList.remove(
                "active"
            );

        }


        function changePhoto(direction) {

            currentPhoto += direction;


            if (
                currentPhoto < 0
            ) {

                currentPhoto =
                    photos.length - 1;

            }


            if (
                currentPhoto >=
                photos.length
            ) {

                currentPhoto = 0;

            }


            document.getElementById(
                "bigPhoto"
            ).src =
                photos[currentPhoto];


            document.getElementById(
                "counter"
            ).innerText =
                (currentPhoto + 1)
                + " / "
                + photos.length;

        }


        /* =========================
           KEYBOARD
        ========================= */

        document.addEventListener(
            "keydown",
            function(event) {

                if (
                    event.key === "Escape"
                ) {

                    closePhoto();

                }


                if (
                    event.key === "ArrowLeft"
                ) {

                    changePhoto(-1);

                }


                if (
                    event.key === "ArrowRight"
                ) {

                    changePhoto(1);

                }

            }
        );


        /* =========================
           KLIK BACKGROUND
        ========================= */

        document.getElementById(
            "lightbox"
        ).addEventListener(
            "click",
            function(event) {

                if (
                    event.target === this
                ) {

                    closePhoto();

                }

            }
        );


    </script>


</body>

</html>
"""


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
