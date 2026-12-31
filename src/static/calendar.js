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
// US-303, US-401, US-402, US-403, US-503, US-601 — Normalise the focused ISO range endpoint or
// the full comma-separated selection to the grid's local date labels.
function selectedDates() {
  const value = range ? dates.value.split("-").reverse().join("/") : dates.value;
  // US-303, US-401, US-402, US-403, US-503, US-601 — Ignore whitespace between typed dates when
  // comparing grid selections.
  return new Set(value.split(",").map(item => item.trim()).filter(Boolean));
}

// US-202, US-303, US-401, US-402, US-403, US-503, US-601 — Redraw only the visible grid. The
// input retains off-screen selections and monthchange tells the profile panel to fetch the
// corresponding limit.
function displayMonth() {
  if (editor) {
    const current = monthStart.toISOString().slice(0, 7);
    if (editor.elements.month.value !== current) {
      editor.elements.month.value = current;
      editor.dispatchEvent(new Event("monthchange"));
    }
    // US-106, US-110, US-201, US-202, US-403 — Carry the visible month to sibling tabs while
    // leaving the overview link unfiltered.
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
    // US-303, US-401, US-402, US-403, US-503, US-601 — A rejected date stays marked only while it
    // remains selected.
    function refresh() {
      button.setAttribute("aria-pressed", selected.has(value));
      button.classList.toggle("conflict", conflicts.has(value) && selected.has(value));
    }
    refresh();
    // US-303, US-401, US-402, US-403, US-503, US-601 — A range click sets one endpoint. A
    // multi-date click toggles membership across months.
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

// US-401, US-402, US-403 — Count only the visible month here. The draft summary covers changes
// across all months.
function showMonthState() {
  const count = grid.querySelectorAll('[aria-pressed="true"]').length;
  document.querySelector("#month-state").textContent = count
    ? count + (count === 1 ? " datum" : " datums") + " geselecteerd in " + monthLabel.format(monthStart) + "."
    : "Geen beschikbare datums geselecteerd in " + monthLabel.format(monthStart) + ".";
}

// US-303, US-503, US-601 — Prioritise the first rejected date so the user can correct a batch
// without hunting through months.
function showSelection() {
  const first = conflicts.values().next().value || selectedDates().values().next().value;
  if (first && /^\d{2}\/\d{2}\/\d{4}$/.test(first)) {
    const candidate = new Date(first.slice(6) + "-" + first.slice(3, 5) + "-01T00:00:00Z");
    if (Number.isFinite(candidate.getTime())) monthStart = candidate;
  }
  displayMonth();
}

// US-303, US-401, US-402, US-403, US-503, US-601 — Share month controls between range and
// multi-date selection.
calendar.querySelectorAll(".month-nav button").forEach((button, index) => {
  // US-303, US-401, US-402, US-403, US-503, US-601 — Keep navigation within the years accepted by
  // the server.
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
    // US-601 — Editing either endpoint invalidates the displayed report review.
    report.addEventListener("input", () => {
      document.querySelector("[data-report-results]").hidden = true;
    });
  }
  for (const field of range.querySelectorAll("input")) {
    // US-503, US-601 — Route the next calendar click to the focused range endpoint.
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

// US-110, US-202, US-401, US-402, US-403 — Keep one original selection for cancellation and
// retry, even while the user edits several months.
function setupAvailability() {
  const saved = JSON.parse(document.querySelector("#saved-dates").textContent);
  const original = new Set(saved.split(", ").filter(Boolean));
  const save = editor.querySelector("[data-save]");
  const retry = editor.querySelector("[data-retry]");
  const reload = editor.querySelector("[data-reload]");
  const error = editor.querySelector("#calendar-error");
  const busy = document.querySelector("#busy");

  const limits = monthlyLimits(editor, updateDraft);

  // US-401, US-402, US-403 — Omit empty categories from the summary and pluralise each change
  // count.
  function changeCount(count, action) {
    return count && count + (count === 1 ? " datum " : " datums ") + action;
  }

  // US-202, US-401, US-402, US-403 — Compare sets so changing click order alone cannot enable
  // saving. The limit summary also serialises pending edits.
  function updateDraft() {
    showMonthState();
    const chosen = selectedDates();
    // US-401, US-403 — Count newly selected days across all months.
    const added = [...chosen].filter(day => !original.has(day)).length;
    // US-402, US-403 — Count withdrawals against the saved selection.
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
  // US-401, US-402, US-403 — Clear the previous submission error when the user revises the
  // selection.
  dates.addEventListener("input", () => {
    error.hidden = true;
    updateDraft();
  });
  // US-202, US-401, US-402, US-403 — Q-016 discards pending dates and limits together across
  // every month.
  editor.querySelector("[data-cancel]").addEventListener("click", () => {
    dates.value = saved;
    limits.reset();
    error.hidden = true;
    updateDraft();
    displayMonth();
  });
  // US-110, US-202, US-401, US-402, US-403 — Handle leaving assistance separately from switching
  // editor tabs.
  document.querySelectorAll("[data-stop], [data-switch]").forEach(link => {
    // US-110, US-202, US-401, US-402, US-403 — Opening a separate tab leaves this draft intact.
    // Confirm before discarding it here.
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

  // US-110, US-202, US-401, US-402, US-403 — Retry the signed batch in place and restore only
  // dates that have crossed into the past.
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
