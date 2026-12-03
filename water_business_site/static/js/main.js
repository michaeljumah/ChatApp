document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "✕" : "☰";
    });
  }
  const year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  const form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const data = new FormData(form);
      const message = [
        "Hello, I would like to make an enquiry.",
        `Name: ${data.get("name")}`,
        `Phone: ${data.get("phone")}`,
        `Interested in: ${data.get("interest")}`,
        `Message: ${data.get("message") || "Please contact me."}`
      ].join("\n");
      // Update this number in app.py (BUSINESS.phone_link) as well.
      const number = document.body.dataset.whatsapp || "";
      // WhatsApp link is generated from the configured number embedded below.
      const link = document.querySelector(".whatsapp-float");
      const configured = link ? new URL(link.href).pathname.split("/").filter(Boolean)[0] : "";
      if (!configured) {
        alert("Please configure your WhatsApp number in app.py first.");
        return;
      }
      window.open(`https://wa.me/${configured}?text=${encodeURIComponent(message)}`, "_blank", "noopener");
    });
  }
});