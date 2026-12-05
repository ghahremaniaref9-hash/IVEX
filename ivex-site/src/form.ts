// "Sizi arayalım" form: inline validation, then the details go to IVEX as a
// ready-made WhatsApp message (the site is static on GitHub Pages, so there is
// no form backend).

import { WHATSAPP as WHATSAPP_NUMBER } from "./site/content";

type Rule = (el: HTMLInputElement) => string;

const RULES: Record<string, Rule> = {
  ad: (el) => (el.value.trim().length >= 2 ? "" : "Adınızı yazın."),
  soyad: (el) => (el.value.trim().length >= 2 ? "" : "Soyadınızı yazın."),
  telefon: (el) => (el.value.replace(/\D/g, "").length >= 10 ? "" : "Geçerli bir telefon numarası yazın."),
  eposta: (el) => (/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value.trim()) ? "" : "Geçerli bir e-posta adresi yazın."),
  onay: (el) => (el.checked ? "" : "Devam etmek için onay vermeniz gerekiyor."),
};

function setup(form: HTMLFormElement) {
  const panel = form.parentElement;
  const sent = panel?.querySelector<HTMLElement>("[data-sent]");
  const status = form.querySelector<HTMLElement>("[data-status]");
  if (!sent || !status) return;

  const input = (name: string) => form.elements.namedItem(name) as HTMLInputElement | null;

  const check = (name: string) => {
    const el = input(name);
    const rule = RULES[name];
    if (!el || !rule) return true;
    const message = rule(el);
    const err = document.getElementById(`${el.id}-err`);
    if (err) err.textContent = message;
    if (message) el.setAttribute("aria-invalid", "true");
    else el.removeAttribute("aria-invalid");
    return message === "";
  };

  // Validate a field once the visitor leaves it, then live while they fix it.
  Object.keys(RULES).forEach((name) => {
    const el = input(name);
    if (!el) return;
    el.addEventListener("blur", () => {
      if (el.value || el.type === "checkbox") check(name);
    });
    el.addEventListener("input", () => {
      if (el.hasAttribute("aria-invalid")) check(name);
    });
    el.addEventListener("change", () => {
      if (el.type === "checkbox") check(name);
    });
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    status.textContent = "";
    const results = Object.keys(RULES).map((name) => [name, check(name)] as const);
    const firstBad = results.find(([, ok]) => !ok);
    if (firstBad) {
      status.textContent = "Lütfen işaretli alanları kontrol edin.";
      input(firstBad[0])?.focus();
      return;
    }

    const val = (name: string) => input(name)?.value.trim() ?? "";
    const name = val("ad");
    const text = [
      "Merhaba, web sitenizden başvuru yapıyorum.",
      `Ad Soyad: ${name} ${val("soyad")}`,
      `Telefon: ${val("telefon")}`,
      `E-posta: ${val("eposta")}`,
    ].join("\n");
    const url = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text)}`;

    // Opened straight from the submit so popup blockers allow it; if one still
    // refuses, the "WhatsApp'ı aç" button in the thank-you state does the same.
    window.open(url, "_blank", "noopener");

    const nameSlot = sent.querySelector<HTMLElement>("[data-sent-name]");
    if (nameSlot) nameSlot.textContent = name ? `, ${name}` : "";
    const wa = sent.querySelector<HTMLAnchorElement>("[data-sent-wa]");
    if (wa) wa.href = url;
    form.hidden = true;
    sent.hidden = false;
    sent.querySelector<HTMLElement>(".ivx-sent__title")?.focus();
  });
}

document.querySelectorAll<HTMLFormElement>("form[data-ivx-form]").forEach(setup);
