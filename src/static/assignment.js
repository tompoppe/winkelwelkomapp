// UX-501/502: keep the original assignment until the Coordinator confirms.
const assignmentForm = document.querySelector("[data-assignment]");
const swap = assignmentForm.querySelector(".swap");
// US-502 — Echo the proposed incoming volunteer in the confirmation while the outgoing placement
// remains visible.
function showReplacement() {
  const selected = assignmentForm.querySelector("input:checked");
  swap.hidden = !selected;
  swap.querySelector("[data-incoming]").textContent = selected?.dataset.name || "";
  assignmentForm.querySelector("button").disabled = !selected;
}
if (swap) {
  assignmentForm.addEventListener("change", showReplacement);
  showReplacement();
}

// An interrupted response may follow a committed change. Require a fresh
// read before offering another submission.
// US-501, US-502 — The form stays inert until navigation. Include the operation explicitly
// because FormData(form) omits the submit button.
assignmentForm.addEventListener("submit", async event => {
  event.preventDefault();
  event.stopPropagation();
  if (assignmentForm.ariaBusy === "true") return;
  const data = new FormData(assignmentForm);
  data.set("confirm", assignmentForm.querySelector("button").value);
  assignmentForm.ariaBusy = "true";
  assignmentForm.inert = true;
  document.querySelector("#busy").hidden = false;
  const failure = document.querySelector("[data-failure]");
  try {
    const response = await fetch(location.href, {
      method: "POST", body: data, headers: {Accept: "application/json"}
    });
    if (response.redirected || [403, 404].includes(response.status)) {
      document.body.replaceChildren();
      location.replace(response.redirected ? response.url : location.href);
      return;
    }
    const result = await response.json();
    if (result.location) {
      location.replace(result.location);
      return;
    }
    if (!result.error) throw new Error();
    failure.querySelector("p").textContent = result.error;
  } catch {
    failure.querySelector("p").textContent = "Het resultaat is onbekend. Controleer de huidige toewijzingen.";
  }
  document.querySelector("#busy").hidden = true;
  failure.hidden = false;
  failure.querySelector("a").focus();
});
// US-501, US-502 — A restored confirmation may describe a placement that has already changed.
window.addEventListener("pageshow", event => {
  if (event.persisted) location.reload();
});
