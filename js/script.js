(() => {
    "use strict";

    const documentElement = document.documentElement;
    const body = document.body;
    const cover = document.getElementById("cover");
    const mainContent = document.getElementById("mainContent");
    const pageFooter = document.getElementById("pageFooter");
    const heroSection = document.getElementById("heroSection");
    const openInvitationButton = document.getElementById("openInvitationButton");
    const heroVideo = document.getElementById("heroVideo");
    const music = document.getElementById("backgroundMusic");
    const musicButton = document.getElementById("musicButton");
    const lightbox = document.getElementById("lightbox");
    const bigPhoto = document.getElementById("bigPhoto");
    const counter = document.getElementById("counter");
    const closeLightboxButton = document.getElementById("closeLightbox");
    const previousPhotoButton = document.getElementById("previousPhoto");
    const nextPhotoButton = document.getElementById("nextPhoto");

    if ("scrollRestoration" in window.history) {
        window.history.scrollRestoration = "manual";
    }

    window.scrollTo(0, 0);

    let musicPlaying = false;
    let currentPhoto = 0;
    let lastFocusedElement = null;
    let touchStartX = 0;
    let touchStartY = 0;

    const photos = [
        "./static/photos/foto1.jpeg",
        "./static/photos/foto2.jpeg",
        "./static/photos/foto3.jpeg",
        "./static/photos/foto4.jpeg",
        "./static/photos/foto5.jpeg",
        "./static/photos/foto6.jpeg",
        "./static/photos/foto7.jpeg",
        "./static/photos/foto8.jpeg",
        "./static/photos/foto9.jpeg",
        "./static/photos/foto10.jpeg",
        "./static/photos/foto11.jpeg",
        "./static/photos/foto12.jpeg",
        "./static/photos/foto13.jpeg",
        "./static/photos/foto14.jpeg",
        "./static/photos/foto15.jpeg",
        "./static/photos/foto16.jpeg",
        "./static/photos/foto17.jpeg",
        "./static/photos/foto18.jpeg"
    ];

    function syncMusicButton() {
        musicPlaying = !music.paused && !music.ended;
        musicButton.classList.toggle("playing", musicPlaying);
        musicButton.textContent = musicPlaying ? "🎵" : "🔇";
        musicButton.setAttribute("aria-pressed", String(musicPlaying));
        musicButton.setAttribute(
            "aria-label",
            musicPlaying ? "Jeda musik latar" : "Putar musik latar"
        );
    }

    function startMusic() {
        music.volume = 0.5;
        musicButton.classList.add("show");

        music.play()
            .catch(() => {
                syncMusicButton();
            });
    }

    function toggleMusic() {
        if (!music.paused) {
            music.pause();
            return;
        }

        music.play()
            .catch(() => {
                syncMusicButton();
            });
    }

    function openInvitation() {
        window.scrollTo({ top: 0, left: 0, behavior: "auto" });
        openInvitationButton.disabled = true;
        cover.classList.add("hide");
        cover.setAttribute("aria-hidden", "true");
        documentElement.classList.remove("cover-open");
        body.classList.remove("cover-open");
        mainContent.removeAttribute("inert");
        mainContent.removeAttribute("aria-hidden");
        pageFooter.removeAttribute("inert");
        pageFooter.removeAttribute("aria-hidden");
        heroSection.focus({ preventScroll: true });

        heroVideo.play().catch(() => {});
        startMusic();

        window.setTimeout(() => {
            cover.style.display = "none";
        }, 1000);
    }

    function showAnimatedItems() {
        const animatedItems = document.querySelectorAll(".gallery-item, .memory-photo");

        if (!("IntersectionObserver" in window)) {
            animatedItems.forEach((item) => item.classList.add("show"));
            return;
        }

        const observer = new IntersectionObserver((entries, activeObserver) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("show");
                    activeObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });

        animatedItems.forEach((item) => observer.observe(item));
    }

    function updatePhoto() {
        bigPhoto.src = photos[currentPhoto];
        bigPhoto.alt = `Foto ${currentPhoto + 1} dari ${photos.length}`;
        counter.textContent = `${currentPhoto + 1} / ${photos.length}`;
    }

    function openPhoto(index, triggerElement) {
        currentPhoto = index;
        lastFocusedElement = triggerElement || document.activeElement;
        updatePhoto();
        lightbox.classList.add("active");
        lightbox.setAttribute("aria-hidden", "false");
        documentElement.classList.add("lightbox-open");
        body.classList.add("lightbox-open");
        closeLightboxButton.focus({ preventScroll: true });
    }

    function closePhoto() {
        if (!lightbox.classList.contains("active")) {
            return;
        }

        lightbox.classList.remove("active");
        lightbox.setAttribute("aria-hidden", "true");
        documentElement.classList.remove("lightbox-open");
        body.classList.remove("lightbox-open");

        if (lastFocusedElement instanceof HTMLElement) {
            lastFocusedElement.focus({ preventScroll: true });
        }
    }

    function changePhoto(direction) {
        currentPhoto = (currentPhoto + direction + photos.length) % photos.length;
        updatePhoto();
    }

    function keepFocusInLightbox(event) {
        const focusableElements = [
            closeLightboxButton,
            previousPhotoButton,
            nextPhotoButton
        ];
        const currentIndex = focusableElements.indexOf(document.activeElement);

        if (event.shiftKey && currentIndex <= 0) {
            event.preventDefault();
            focusableElements[focusableElements.length - 1].focus();
        } else if (!event.shiftKey && currentIndex === focusableElements.length - 1) {
            event.preventDefault();
            focusableElements[0].focus();
        }
    }

    openInvitationButton.addEventListener("click", openInvitation);
    musicButton.addEventListener("click", toggleMusic);
    music.addEventListener("play", syncMusicButton);
    music.addEventListener("pause", syncMusicButton);
    music.addEventListener("ended", syncMusicButton);

    document.querySelectorAll("[data-photo-index]").forEach((button) => {
        button.addEventListener("click", () => {
            openPhoto(Number(button.dataset.photoIndex), button);
        });
    });

    closeLightboxButton.addEventListener("click", closePhoto);
    previousPhotoButton.addEventListener("click", () => changePhoto(-1));
    nextPhotoButton.addEventListener("click", () => changePhoto(1));

    lightbox.addEventListener("click", (event) => {
        if (event.target === lightbox) {
            closePhoto();
        }
    });

    document.addEventListener("keydown", (event) => {
        if (!lightbox.classList.contains("active")) {
            return;
        }

        if (event.key === "Escape") {
            event.preventDefault();
            closePhoto();
        } else if (event.key === "ArrowLeft") {
            event.preventDefault();
            changePhoto(-1);
        } else if (event.key === "ArrowRight") {
            event.preventDefault();
            changePhoto(1);
        } else if (event.key === "Tab") {
            keepFocusInLightbox(event);
        }
    });

    lightbox.addEventListener("touchstart", (event) => {
        const touch = event.changedTouches[0];
        touchStartX = touch.clientX;
        touchStartY = touch.clientY;
    }, { passive: true });

    lightbox.addEventListener("touchend", (event) => {
        const touch = event.changedTouches[0];
        const distanceX = touch.clientX - touchStartX;
        const distanceY = touch.clientY - touchStartY;

        if (Math.abs(distanceX) >= 50 && Math.abs(distanceX) > Math.abs(distanceY) * 1.2) {
            changePhoto(distanceX < 0 ? 1 : -1);
        }
    }, { passive: true });

    showAnimatedItems();
    syncMusicButton();
})();
