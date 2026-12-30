// UX-307: leave account and navigation disclosures alone.
const occurrences = [...document.querySelectorAll("details.occurrence")];
for (const action of ["fold", "unfold"]) {
  document.querySelector("[data-" + action + "-all]")?.addEventListener("click", () => {
    for (const row of occurrences) row.open = action === "unfold";
  });
}

const review = document.querySelector("[data-review]");
const fields = review.elements;
function showScope() {
  const scope = fields.scope?.value || "month";
  review.querySelector(".show-review").hidden = scope !== "range";
  for (const [selector, value] of [[".month-controls", "month"], [".choice", "activity"], [".range", "range"]]) {
    const group = review.querySelector(selector);
    if (group) group.hidden = scope !== value;
  }
}
// Do not show the previous scope's results while a new selection is incomplete.
const initialScope = fields.scope?.value;
function pendingScope() {
  const changedRange = fields.scope.value === "range" &&
    [fields.start, fields.end].some(field => field.value !== field.defaultValue);
  review.toggleAttribute("data-pending", fields.scope.value !== initialScope || changedRange ||
    (initialScope === "activity" && !fields.occurrence.value));
}
for (const date of [fields.start, fields.end]) date?.addEventListener("input", pendingScope);
fields.scope?.addEventListener("change", () => {
  showScope();
  if (fields.scope.value === "month") review.requestSubmit();
  if (fields.scope.value === "range") fields.start.focus();
  if (fields.scope.value === "activity") {
    fields.occurrence.value = "";
    fields.occurrence.focus();
  }
  pendingScope();
});
showScope();
review.querySelectorAll("[data-month]").forEach(button => {
  button.addEventListener("click", () => { fields.month.value = button.dataset.month; });
});
for (const field of [fields.month, fields.kind, fields.open, fields.warnings, fields.occurrence]) {
  field?.addEventListener("change", () => review.requestSubmit());
}
review.addEventListener("formdata", event => {
  const data = event.formData;
  // Vandaag can reposition the same personal month without changing the full tab.
  if (review.dataset.previousScope) {
    const previous = new URLSearchParams(review.dataset.previousScope);
    if (previous.get("month") === data.get("month")) {
      for (const [key, value] of previous) data.set(key, value);
    }
  }
  if (data.get("scope") !== "range") {
    data.delete("start");
    data.delete("end");
  }
  if (data.get("scope") !== "activity") data.delete("occurrence");
  if (data.get("scope") === "month") data.delete("scope");
  if (!data.get("kind")) data.delete("kind");
});

// The URL restores filters and period. Scroll and disclosure state belong
// to this tab, and are only applied on an explicit return from management.
const scrollKey = "planning:" + document.body.dataset.access;
document.querySelectorAll("[data-manage]").forEach(link => {
  link.addEventListener("click", () => {
    const expanded = occurrences.filter(row => row.open).map(row => row.firstElementChild.id);
    const task = link.closest("tr")?.id;
    sessionStorage.setItem(scrollKey, JSON.stringify({expanded, y: scrollY, task, trigger: link.id}));
  });
});
if (location.hash === "#return") {
  const previous = JSON.parse(sessionStorage.getItem(scrollKey) || "null");
  if (previous) {
    for (const row of occurrences) row.open = previous.expanded?.includes(row.firstElementChild.id) ?? false;
    document.fonts.ready.then(() => {
      const row = document.getElementById(previous.task);
      const result = document.querySelector("[data-assignment-result]");
      if (previous.task && !row) {
        document.querySelector("#planning").focus();
        if (result) result.scrollIntoView({block: "nearest", behavior: "instant"});
        return;
      }
      if (row && result) row.closest(".activity-body").prepend(result);
      (row || document.getElementById(previous.trigger) || document.querySelector("#planning"))?.focus({preventScroll: true});
      window.scrollTo({top: previous.y, behavior: "instant"});
      if (row && result) result.scrollIntoView({block: "nearest", behavior: "instant"});
    });
    sessionStorage.removeItem(scrollKey);
  }
  history.replaceState(null, "", location.pathname + location.search);
} else if (!location.hash) {
  const position = document.querySelector("[data-position]");
  if (position && position !== document.querySelector(".occurrence summary, .personal-group summary")) {
    document.fonts.ready.then(() => position.scrollIntoView({block: "start", behavior: "instant"}));
  }
}
