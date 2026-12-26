// US-303 / Q-012: keep one editable list across months. Calendar dates are
// wall dates, so browser time-zone offsets must never shift a selected day.
const calendar = document.querySelector("#calendar");
const dates = document.querySelector("#id_dates");
const grid = calendar.querySelector(".days");
const conflicts = new Set(JSON.parse(document.querySelector("#conflicts").textContent));
const monthLabel = new Intl.DateTimeFormat("nl-BE", {month: "long", year: "numeric", timeZone: "UTC"});
const today = new Intl.DateTimeFormat("sv-SE", {timeZone: "Europe/Brussels"}).format(new Date());
let monthStart = new Date(today.slice(0, 7) + "-01T00:00:00Z");
const selectedDates = () => new Set(dates.value.split(",").map(value => value.trim()).filter(Boolean));

function displayMonth() {
  const selected = selectedDates();
  calendar.querySelector("strong").textContent = monthLabel.format(monthStart);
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
    button.textContent = day.getUTCDate();
    button.style.gridColumn = (day.getUTCDay() + 6) % 7 + 1;
    button.setAttribute("aria-label", value + (conflicts.has(value) ? " · controleer datum" : ""));
    if (iso === today) button.setAttribute("aria-current", "date");
    function refresh() {
      button.setAttribute("aria-pressed", selected.has(value));
      button.classList.toggle("conflict", conflicts.has(value) && selected.has(value));
    }
    refresh();
    button.addEventListener("click", () => {
      if (selected.has(value)) selected.delete(value);
      else selected.add(value);
      dates.value = [...selected].join(", ");
      dates.dispatchEvent(new Event("input", {bubbles: true}));
      refresh();
    });
    grid.append(button);
    day.setUTCDate(day.getUTCDate() + 1);
  }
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
    monthStart.setUTCMonth(monthStart.getUTCMonth() + (index ? 1 : -1));
    displayMonth();
  });
});
dates.addEventListener("change", showSelection);
showSelection();
calendar.hidden = false;
