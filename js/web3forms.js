/**
 * Gym Twins contact form: mailto handler.
 * Opens the visitor's email client addressed to the Gym Twins support inbox.
 * No backend and no third-party service (keeps messages going straight to us).
 */
(function () {
  "use strict";

  var SUPPORT_EMAIL = "apputopiacy@gmail.com";

  /* i18n-defaults:start */
  var DEFAULTS = {
    "form.missing": "Please fill in your name, email, and message.",
    "form.subject": "Gym Twins website message from {name}",
    "form.bodyName": "Name",
    "form.bodyEmail": "Email",
    "form.opening": "Opening your email app... If nothing happens, write to {email}."
  };
  /* i18n-defaults:end */
  var STRINGS = {};
  try { STRINGS = JSON.parse((document.getElementById("gt-i18n") || {}).textContent || "{}"); } catch (_) { STRINGS = {}; }
  function t(key, vars) {
    var raw = STRINGS[key] || DEFAULTS[key] || key;
    return raw.replace(/\{(\w+)\}/g, function (_, k) { return vars && k in vars ? String(vars[k]) : ""; });
  }
  var form = document.getElementById("contactForm");
  if (!form) return;

  var statusDiv = document.getElementById("formStatus");
  function setStatus(msg, ok) {
    if (!statusDiv) return;
    statusDiv.textContent = msg;
    statusDiv.className = "form-status " + (ok ? "success" : "error");
    statusDiv.style.display = "block";
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();

    // Honeypot: bots tick the hidden checkbox, so silently drop.
    var bot = form.querySelector('[name="botcheck"]');
    if (bot && bot.checked) return;

    var name = (form.querySelector('[name="name"]') || {}).value || "";
    var email = (form.querySelector('[name="email"]') || {}).value || "";
    var message = (form.querySelector('[name="message"]') || {}).value || "";

    if (!name.trim() || !email.trim() || !message.trim()) {
      setStatus(t("form.missing"), false);
      return;
    }

    var subject = t("form.subject", { name: name });
    var body = t("form.bodyName") + ": " + name + "\n" + t("form.bodyEmail") + ": " + email + "\n\n" + message;
    var href =
      "mailto:" + SUPPORT_EMAIL +
      "?subject=" + encodeURIComponent(subject) +
      "&body=" + encodeURIComponent(body);

    window.location.href = href;
    setStatus(t("form.opening", { email: SUPPORT_EMAIL }), true);
  });
})();
