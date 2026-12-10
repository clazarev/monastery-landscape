const dialog = document.querySelector("dialog");
const image = dialog.querySelector("img");
const caption = document.querySelector("#caption");
const zoom = document.querySelector("#zoom");
function toggleZoom() {
  zoom.setAttribute("aria-pressed", String(image.classList.toggle("zoom")));
}
for (const opener of document.querySelectorAll("[data-photo]")) {
  opener.addEventListener("click", () => {
    image.src = opener.dataset.photo;
    image.alt = opener.querySelector("img").alt;
    caption.textContent = image.alt;
    image.classList.remove("zoom");
    zoom.setAttribute("aria-pressed", "false");
    dialog.showModal();
  });
}
zoom.addEventListener("click", toggleZoom);
image.addEventListener("click", toggleZoom);
dialog.querySelector("[data-close]").addEventListener("click", () => dialog.close());
dialog.addEventListener("click", event => { if (event.target === dialog) dialog.close(); });
for (const link of document.querySelectorAll(".langs a")) {
  link.addEventListener("click", () => { link.hash = location.hash; });
}
