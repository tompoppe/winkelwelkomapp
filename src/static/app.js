// US-112: exchange the fragment without logging it or retaining it in history.
const exchange = document.querySelector("#exchange");
if (exchange) {
  exchange.elements.token.value = location.hash.slice(1);
  history.replaceState(null, "", location.pathname);
  exchange.submit();
}

const menu = document.querySelector("#menu");
// US-111 — Keep the compact navigation's expanded state in sync with its toggle.
menu?.addEventListener("click", () => {
  menu.setAttribute("aria-expanded", menu.getAttribute("aria-expanded") !== "true");
});
const active = {personal: "profile", assist: "volunteers", registrations: "users"};
const path = document.querySelector("[data-review], .check-results") ? "planning" : location.pathname.split("/")[1];
document.querySelector(path === "planning" ? "#tabs [data-planning]" :
  '#tabs a[href="/' + (active[path] || path) + '/"]')
  ?.setAttribute("aria-current", "page");
document.querySelector('[aria-invalid="true"], form [role="alert"]:has(.nonfield) + div input')?.focus();

// US-107, US-202, US-203 — Hide comparison values as soon as the displayed month differs from
// the server response.
const period = document.querySelector("[data-period]");
const month = period?.elements.month;
const values = document.querySelector("[data-month-values]");
// US-107, US-202, US-203 — Load saved values for the newly selected month.
month?.addEventListener("change", () => period.requestSubmit());
// US-107, US-202, US-203 — Hide the old figures while the browser is still editing the month.
month?.addEventListener("input", () => {
  if (values) values.hidden = month.value !== month.defaultValue;
});
// US-201, US-202, US-401, US-402, US-403 — Ordinary forms track input. The calendar computes its
// own dirty state because toggling a date twice can undo an edit.
let dirty = !!document.querySelector("[data-edit] [role=alert]");
// US-201, US-202, US-301, US-303, US-304, US-306 — Track unsaved edits for ordinary forms that do
// not compute their own change set.
document.querySelector("[data-edit]:not([data-availability])")?.addEventListener("input", () => { dirty = true; });
// US-201, US-202, US-301, US-303, US-304, US-306, US-401, US-402, US-403 — Warn before abandoning
// an unsaved draft through browser navigation.
window.addEventListener("beforeunload", event => {
  if (dirty) {
    event.preventDefault();
    event.returnValue = true;
  }
});
// US-101, US-102, US-103, US-104, US-105, US-107, US-111, US-112, US-201, US-202, US-301, US-303,
// US-304, US-306, US-308, US-503, US-601 — Guard ordinary form submissions against duplicate
// requests and cancelled confirmations.
document.addEventListener("submit", event => {
  const form = event.target;
  if (form.ariaBusy === "true" || !navigator.onLine) {
    event.preventDefault();
    document.querySelector("#offline").hidden = navigator.onLine;
    return;
  }
  if (form === period) {
    if (dirty && !confirm("Niet-opgeslagen wijzigingen verwerpen?")) {
      event.preventDefault();
      month.value = month.defaultValue;
      if (values) values.hidden = false;
      return;
    }
    if (values) values.hidden = true;
  }
  const prompt = event.submitter?.dataset.confirm;
  if (prompt && !confirm(prompt)) {
    event.preventDefault();
    return;
  }
  dirty = false;
  form.ariaBusy = "true";
  const busy = document.querySelector("#busy");
  if (form.hasAttribute("data-generate")) busy.textContent = "Rapport aanmaken…";
  busy.hidden = false;
});
// US-107 — Clearing the search field restores the full directory.
document.querySelector("#q")?.addEventListener("search", event => {
  if (!event.target.value) event.target.form.requestSubmit();
});

// US-111: the server enforces each request. Refresh open tabs after a role change.
const version = document.body.dataset.access;
const assisted = document.querySelector("[data-assist]")?.dataset.assist;
const accessUrl = assisted ? "/access/?assist=" + assisted : "/access/";
// US-105, US-110, US-111 — Discard stale private content when access changes. A temporary outage
// leaves the draft in place and shows an offline notice.
async function checkAccess() {
  if (!version) return;
  try {
    const response = await fetch(accessUrl, {cache: "no-store"});
    if (response.status >= 500) throw new Error("Access check unavailable");
    document.querySelector("#offline").hidden = true;
    if (response.redirected || !response.ok || await response.text() !== version) {
      dirty = false;
      document.body.replaceChildren();
      if (assisted && response.status === 403) location.replace(location.pathname);
      else location.replace(response.redirected ? "/" : "/overview/");
    }
  } catch {
    document.querySelector("#offline").hidden = false;
  }
}
if (version) {
  setInterval(checkAccess, 2000);
  window.addEventListener("focus", checkAccess);
}
// US-105, US-107, US-110, US-111, US-202, US-203, US-307, US-503, US-504, US-505, US-603, US-604
// — Revalidate private state after browser history restores a cached document.
window.addEventListener("pageshow", event => {
  if (event.persisted) {
    if (period || document.querySelector("[data-availability], [data-readonly-profile], .check-results, [data-review]")) {
      dirty = false;
      location.reload();
      return;
    }
    // US-111 — Release stale submission indicators before checking whether the session still
    // applies.
    document.querySelectorAll("form").forEach(form => form.ariaBusy = "false");
    document.querySelector("#busy").hidden = true;
    checkAccess();
  }
});

// US-306: preview the shortage. The server rechecks assignments when saving.
const remaining = document.querySelector("#remaining");
if (remaining) {
  const required = document.querySelector("#id_required");
  // US-306 — Show the projected vacancy count only for a valid requirement that covers existing
  // placements.
  const showRemaining = () => {
    const count = required.valueAsNumber;
    remaining.value = Number.isInteger(count) && count > 0 && count >= Number(remaining.dataset.filled)
      ? count - Number(remaining.dataset.filled) : "—";
  };
  required.addEventListener("input", showRemaining);
  showRemaining();
}
