// Q-016: retain only edited months, together with the original signed value.
function monthlyLimits(editor, changed) {
  const panel = editor.querySelector("#monthly-limit");
  const pending = new Map();
  let request;
  const month = () => editor.elements.month.value;
  const valid = value => value === null || /^[0-9]+$/.test(value);

  function render() {
    const input = panel.querySelector("#profile-days");
    if (!input) return;
    const draft = pending.get(month());
    const value = draft ? draft.days ?? "" : input.defaultValue;
    if (input.value !== value) input.value = value;
    input.disabled = draft?.days === null;
    const remove = panel.querySelector("[data-remove-limit]");
    if (remove) remove.textContent = input.disabled ? "Verwijdering ongedaan maken" : "Maandlimiet verwijderen";
    const invalid = !!draft && !valid(draft.days);
    input.setAttribute("aria-invalid", String(invalid));
    panel.querySelector("[data-limit-error]").hidden = !invalid;
  }

  function edit(days) {
    const input = panel.querySelector("#profile-days");
    if (days === input.defaultValue) pending.delete(month());
    else pending.set(month(), {days, baseline: pending.get(month())?.baseline ?? input.dataset.baseline});
    render();
    changed();
  }

  async function load() {
    request?.abort();
    request = new AbortController();
    const {signal} = request;
    const key = month();
    panel.textContent = "Maandlimiet laden…";
    try {
      const response = await fetch("?fragment=limit&month=" + key, {signal});
      if (signal.aborted) return;
      if (response.redirected || [403, 404].includes(response.status)) {
        dirty = false;
        document.body.replaceChildren();
        location.replace(response.redirected ? response.url : location.href);
        return;
      }
      if (!response.ok) throw new Error();
      const html = await response.text();
      if (signal.aborted) return;
      const fragment = new DOMParser().parseFromString(html, "text/html").body.firstElementChild;
      if (fragment?.dataset.month !== key) throw new Error();
      panel.replaceChildren(fragment);
      render();
    } catch {
      if (signal.aborted) return;
      panel.textContent = "Maandlimiet niet beschikbaar. ";
      const retry = document.createElement("button");
      retry.type = "button";
      retry.dataset.refreshLimit = "";
      retry.textContent = "Probeer opnieuw";
      panel.append(retry);
    }
  }

  editor.addEventListener("monthchange", load);
  panel.addEventListener("input", event => {
    if (event.target.id === "profile-days") edit(event.target.value);
  });
  panel.addEventListener("click", event => {
    if (event.target.matches("[data-refresh-limit]")) load();
    if (!event.target.matches("[data-remove-limit]")) return;
    const input = panel.querySelector("#profile-days");
    if (input.disabled) edit(input.defaultValue);
    else if (confirm(event.target.dataset.question)) edit(null);
  });

  return {
    reset() { pending.clear(); render(); },
    summary() {
      editor.elements.changes.value = JSON.stringify(Object.fromEntries(pending));
      return [...pending].map(([key, {days}]) => {
        const label = monthLabel.format(new Date(key + "-01T00:00:00Z"));
        const value = days === null ? "verwijderen" : valid(days) ? days : "ongeldig";
        return "Maandlimiet " + label + " · " + value;
      });
    },
    validate() {
      for (const [key, draft] of pending) {
        if (valid(draft.days)) continue;
        if (key !== month()) {
          monthStart = new Date(key + "-01T00:00:00Z");
          displayMonth();
        }
        panel.querySelector("input")?.focus();
        return false;
      }
      return true;
    }
  };
}
