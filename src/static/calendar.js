// US-303 / Q-012: keep one editable list across months. Calendar dates are
// wall dates, so browser time-zone offsets must never shift a selected day.
const calendar = document.querySelector("#calendar");
const range = calendar.closest(".range");
const report = calendar.closest("[data-report]");
let dates = range?.querySelector("[name=start]") || document.querySelector("#id_dates");
const grid = calendar.querySelector(".days");
const editor = calendar.closest("[data-availability]");
const conflicts = new Set(JSON.parse(document.querySelector("#conflicts")?.textContent || "[]"));
const monthLabel = new Intl.DateTimeFormat("nl-BE", {month: "long", year: "numeric", timeZone: "UTC"});
const dateLabel = new Intl.DateTimeFormat("nl-BE", {dateStyle: "full", timeZone: "UTC"});
let today = editor?.dataset.today || new Intl.DateTimeFormat("sv-SE", {timeZone: "Europe/Brussels"}).format(new Date());
let monthStart = new Date(today.slice(0, 7) + "-01T00:00:00Z");
function selectedDates() {
  const value = range ? dates.value.split("-").reverse().join("/") : dates.value;
  return new Set(value.split(",").map(item => item.trim()).filter(Boolean));
}

function displayMonth() {
  if (editor) {
    const current = monthStart.toISOString().slice(0, 7);
    if (editor.elements.month.value !== current) {
      editor.elements.month.value = current;
      editor.dispatchEvent(new Event("monthchange"));
    }
    document.querySelectorAll('[data-sections] a, #tabs [data-planning][href*="/assist/"], #tabs a[href*="/profile/"]').forEach(link => {
      if (link.pathname !== "/overview/") link.search = "?month=" + current;
    });
  }
  const selected = selectedDates();
  const prefix = range ? (dates.name === "start" ? "Begindatum · " : "Einddatum · ") : "";
  calendar.querySelector("strong").textContent = prefix + monthLabel.format(monthStart);
  grid.replaceChildren();
  for (const weekday of ["ma", "di", "wo", "do", "vr", "za", "zo"]) {
    const label = document.createElement("span");
    label.textContent = weekday;
    grid.append(label);
  }
  const day = new Date(monthStart);
  while (day.getUTCMonth() === monthStart.getUTCMonth()) {
    const iso = day.toISOString().slice(0, 10);
    const value = iso.split("-").reverse().join("/");
    const button = document.createElement("button");
    button.type = "button";
    button.disabled = !!editor && iso < today;
    button.textContent = day.getUTCDate();
    button.style.gridColumn = (day.getUTCDay() + 6) % 7 + 1;
    const label = editor || report ? dateLabel.format(day) : value;
    button.setAttribute("aria-label", label + (button.disabled ? " · verleden" : "") +
      (conflicts.has(value) ? " · controleer datum" : ""));
    if (iso === today) button.setAttribute("aria-current", "date");
    function refresh() {
      button.setAttribute("aria-pressed", selected.has(value));
      button.classList.toggle("conflict", conflicts.has(value) && selected.has(value));
    }
    refresh();
    button.addEventListener("click", () => {
      if (range) {
        dates.value = iso;
        dates.dispatchEvent(new Event("input", {bubbles: true}));
        const next = dates.name === "start" ? range.querySelector("[name=end]") : range.closest("form").querySelector(".show-review");
        displayMonth();
        (report ? dates : next).focus();
        return;
      }
      if (selected.has(value)) selected.delete(value);
      else selected.add(value);
      dates.value = [...selected].join(", ");
      refresh();
      dates.dispatchEvent(new Event("input", {bubbles: true}));
    });
    grid.append(button);
    day.setUTCDate(day.getUTCDate() + 1);
  }
  if (editor) showMonthState();
}

function showMonthState() {
  const count = grid.querySelectorAll('[aria-pressed="true"]').length;
  document.querySelector("#month-state").textContent = count
    ? count + (count === 1 ? " datum" : " datums") + " geselecteerd in " + monthLabel.format(monthStart) + "."
    : "Geen beschikbare datums geselecteerd in " + monthLabel.format(monthStart) + ".";
}

function showSelection() {
  const first = conflicts.values().next().value || selectedDates().values().next().value;
  if (first && /^\d{2}\/\d{2}\/\d{4}$/.test(first)) {
    const candidate = new Date(first.slice(6) + "-" + first.slice(3, 5) + "-01T00:00:00Z");
    if (Number.isFinite(candidate.getTime())) monthStart = candidate;
  }
  displayMonth();
}

calendar.querySelectorAll(".month-nav button").forEach((button, index) => {
  button.addEventListener("click", () => {
    if (monthStart.getUTCFullYear() === (index ? 9999 : 1) &&
        monthStart.getUTCMonth() === (index ? 11 : 0)) return;
    monthStart.setUTCMonth(monthStart.getUTCMonth() + (index ? 1 : -1));
    displayMonth();
  });
});
if (range) {
  if (report) {
    // app.js may have already focused the invalid endpoint.
    dates = range.querySelector("input:focus") || dates;
    report.addEventListener("input", () => {
      document.querySelector("[data-report-results]").hidden = true;
    });
  }
  for (const field of range.querySelectorAll("input")) {
    field.addEventListener("focus", () => {
      dates = field;
      showSelection();
    });
    field.addEventListener("change", showSelection);
  }
} else {
  dates.addEventListener("change", showSelection);
}
if (editor) {
  monthStart = new Date(editor.elements.month.value + "-01T00:00:00Z");
  displayMonth();
  setupAvailability();
} else {
  showSelection();
}
calendar.hidden = false;

function setupAvailability() {
  const saved = JSON.parse(document.querySelector("#saved-dates").textContent);
  const original = new Set(saved.split(", ").filter(Boolean));
  const save = editor.querySelector("[data-save]");
  const retry = editor.querySelector("[data-retry]");
  const reload = editor.querySelector("[data-reload]");
  const error = editor.querySelector("#calendar-error");
  const busy = document.querySelector("#busy");

  const limits = monthlyLimits(editor, updateDraft);

  function changeCount(count, action) {
    return count && count + (count === 1 ? " datum " : " datums ") + action;
  }

  function updateDraft() {
    showMonthState();
    const chosen = selectedDates();
    const added = [...chosen].filter(day => !original.has(day)).length;
    const removed = [...original].filter(day => !chosen.has(day)).length;
    const limitChanges = limits.summary();
    dirty = added + removed + limitChanges.length > 0;
    save.disabled = !dirty;
    retry.disabled = !dirty;
    document.querySelector("#changes").textContent = dirty
      ? [changeCount(added, "toegevoegd"), changeCount(removed, "ingetrokken"), ...limitChanges, "nog niet opgeslagen"]
        .filter(Boolean).join(" · ")
      : chosen.size ? "" : "Er zijn geen beschikbare datums opgeslagen.";
  }
  dates.addEventListener("input", () => {
    error.hidden = true;
    updateDraft();
  });
  editor.querySelector("[data-cancel]").addEventListener("click", () => {
    dates.value = saved;
    limits.reset();
    error.hidden = true;
    updateDraft();
    displayMonth();
  });
  document.querySelectorAll("[data-stop], [data-switch]").forEach(link => {
    link.addEventListener("click", event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      if (dirty && link.hasAttribute("data-switch") &&
          !confirm("Niet-opgeslagen wijzigingen verwerpen?")) {
        event.preventDefault();
        link.focus();
        return;
      }
      dirty = false;
    });
  });
  updateDraft();

  // Keep the draft in this page on a failed request. The server verifies the
  // signed original selection against current dates on every attempt.
  editor.addEventListener("submit", async event => {
    event.preventDefault();
    event.stopPropagation();
    if (busy.hidden === false || !dirty || !limits.validate()) return;
    busy.hidden = false;
    editor.inert = true;
    editor.ariaBusy = "true";
    error.hidden = true;
    retry.hidden = true;
    reload.hidden = true;
    try {
      const response = await fetch(location.href, {
        method: "POST", body: new FormData(editor), headers: {Accept: "application/json"}
      });
      if (response.redirected || [403, 404].includes(response.status)) {
        dirty = false;
        document.body.replaceChildren();
        location.replace(response.redirected ? response.url : location.href);
        return;
      }
      const result = await response.json();
      if (response.ok && result.location) {
        dirty = false;
        location.replace(result.location);
        return;
      }
      if (!result.error) throw new Error();
      if (result.today && result.today !== today) {
        today = result.today;
        // A midnight rollover can invalidate part of a cross-month draft.
        const chosen = selectedDates();
        for (const day of new Set([...original, ...chosen])) {
          if (day.split("/").reverse().join("-") < today) {
            if (original.has(day)) chosen.add(day);
            else chosen.delete(day);
          }
        }
        dates.value = [...chosen].join(", ");
        displayMonth();
        updateDraft();
      }
      error.querySelector("div").textContent = result.error;
      reload.search = "?month=" + editor.elements.month.value;
      reload.hidden = false;
    } catch {
      error.querySelector("div").textContent = "Opslaan niet gelukt. Je wijzigingen blijven hier bewaard.";
      retry.hidden = false;
    }
    error.hidden = false;
    busy.hidden = true;
    editor.inert = false;
    editor.ariaBusy = "false";
    (retry.hidden ? reload : retry).focus();
  });
}
