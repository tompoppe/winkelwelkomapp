// US-112: exchange the fragment without logging it or retaining it in history.
const exchange = document.querySelector("#exchange");
if (exchange) {
  exchange.elements.token.value = location.hash.slice(1);
  history.replaceState(null, "", location.pathname);
  exchange.submit();
}

const menu = document.querySelector("#menu");
menu?.addEventListener("click", () => {
  menu.setAttribute("aria-expanded", menu.getAttribute("aria-expanded") !== "true");
});
const active = {personal: "profile", assist: "volunteers", registrations: "users"};
const path = location.pathname.split("/")[1];
document.querySelector('#tabs a[href="/' + (active[path] || path) + '/"]')
  ?.setAttribute("aria-current", "page");
document.querySelector('[aria-invalid="true"], form [role="alert"]:has(.nonfield) + div input')?.focus();

let dirty = false;
document.querySelector("[data-edit]")?.addEventListener("input", () => { dirty = true; });
window.addEventListener("beforeunload", event => {
  if (dirty) {
    event.preventDefault();
    event.returnValue = true;
  }
});
document.addEventListener("submit", event => {
  const form = event.target;
  if (form.ariaBusy === "true" || !navigator.onLine) {
    event.preventDefault();
    document.querySelector("#offline").hidden = navigator.onLine;
    return;
  }
  dirty = false;
  form.ariaBusy = "true";
  document.querySelector("#busy").hidden = false;
});
document.querySelector("#q")?.addEventListener("search", event => {
  if (!event.target.value) event.target.form.requestSubmit();
});

// US-111: the server enforces each request. Refresh open tabs after a role change.
const version = document.body.dataset.access;
async function checkAccess() {
  if (!version) return;
  try {
    const response = await fetch("/access/", {cache: "no-store"});
    if (response.redirected || !response.ok || await response.text() !== version) {
      dirty = false;
      document.body.replaceChildren();
      location.replace(response.redirected ? "/" : "/overview/");
    }
  } catch {
    document.querySelector("#offline").hidden = false;
  }
}
if (version) {
  setInterval(checkAccess, 2000);
  window.addEventListener("focus", checkAccess);
}
window.addEventListener("pageshow", event => {
  if (event.persisted) {
    document.querySelectorAll("form").forEach(form => form.ariaBusy = "false");
    document.querySelector("#busy").hidden = true;
    checkAccess();
  }
});
