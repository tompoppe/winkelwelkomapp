// US-307: only toggle activity rows, leaving the account menu alone.
function setActivitiesOpen(open) {
  for (const activity of document.querySelectorAll("details.occurrence")) {
    activity.open = open;
  }
}

document.querySelector("[data-fold-all]").addEventListener("click", () => setActivitiesOpen(false));
document.querySelector("[data-unfold-all]").addEventListener("click", () => setActivitiesOpen(true));
