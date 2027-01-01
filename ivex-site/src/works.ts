// Çalışmalarımız: work tiles open into a full-size viewer, and video tiles loop
// muted only while on screen. Without JS the tiles are plain links to the image.

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

const dialog = document.querySelector<HTMLDialogElement>("[data-lightbox-dialog]");
const links = Array.from(document.querySelectorAll<HTMLAnchorElement>("a[data-lightbox]"));

if (dialog && typeof dialog.showModal === "function" && links.length) {
  const img = dialog.querySelector<HTMLImageElement>("img")!;
  let index = 0;
  const show = (i: number) => {
    index = (i + links.length) % links.length;
    const link = links[index];
    img.src = link.href;
    img.alt = link.querySelector("img")?.alt ?? "";
  };
  links.forEach((link, i) =>
    link.addEventListener("click", (event) => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.button !== 0) return;
      event.preventDefault();
      show(i);
      dialog.showModal();
    }),
  );
  dialog.querySelectorAll<HTMLButtonElement>("[data-lightbox-step]").forEach((btn) =>
    btn.addEventListener("click", () => show(index + Number(btn.dataset.lightboxStep))),
  );
  dialog.querySelector("[data-lightbox-close]")?.addEventListener("click", () => dialog.close());
  // A click on the backdrop (the dialog box itself, outside the image and buttons) closes it.
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("keydown", (event) => {
    if (event.key === "ArrowRight") show(index + 1);
    if (event.key === "ArrowLeft") show(index - 1);
  });
  dialog.addEventListener("close", () => links[index]?.focus());
}

const videos = Array.from(document.querySelectorAll<HTMLVideoElement>("video[data-work-video]"));
if (videos.length) {
  if (reduceMotion.matches || !("IntersectionObserver" in window)) {
    videos.forEach((v) => (v.controls = true));
  } else {
    const seen = new IntersectionObserver(
      (entries) =>
        entries.forEach(({ target, isIntersecting }) => {
          const v = target as HTMLVideoElement;
          if (isIntersecting) v.play().catch(() => (v.controls = true));
          else v.pause();
        }),
      { threshold: 0.4 },
    );
    videos.forEach((v) => seen.observe(v));
  }
}
