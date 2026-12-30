// UX-602. Only the reload credential survives the active document, in this tab.
(() => {
  const root = document.querySelector("[data-ready]");
  const find = name => root.querySelector("[data-" + name + "]");
  const loading = find("loading"), available = find("available"), missing = find("missing");
  const preview = find("preview"), download = find("download"), frame = root.querySelector("#preview");
  const error = find("error"), feedback = find("feedback");
  const csrf = root.querySelector("[name=csrfmiddlewaretoken]").value;
  const key = "winkelwelkom.report";
  const api = action => root.dataset.api.replace(/status\/$/, action + "/");
  const body = token => new URLSearchParams({token, csrfmiddlewaretoken: csrf});
  let token = root.dataset.token, filename, previewUrl, retry, pending = false, ended = false;
  delete root.dataset.token;

  function closePreview() {
    frame.replaceChildren();
    frame.hidden = true;
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    previewUrl = null;
    preview.textContent = "Voorbeeld bekijken";
    preview.setAttribute("aria-expanded", "false");
  }

  function unavailable() {
    ended = true;
    closePreview();
    sessionStorage.removeItem(key);
    loading.hidden = available.hidden = error.hidden = true;
    feedback.textContent = "";
    missing.hidden = false;
    missing.querySelector("h2").focus();
  }

  async function request(action, credential) {
    const response = await fetch(api(action), {method: "POST", body: body(credential), cache: "no-store"});
    if (ended) return;
    if (response.redirected || response.status === 403) {
      unavailable();
      document.body.replaceChildren();
      location.replace(response.redirected ? "/" : "/overview/");
      return;
    }
    if (response.status === 410) {
      unavailable();
      return;
    }
    if (!response.ok) throw new Error();
    return response;
  }

  async function run(action) {
    if (pending || ended) return;
    pending = true;
    error.hidden = true;
    preview.disabled = download.disabled = true;
    feedback.textContent = action === "download" ? "Downloaden…" : action === "preview" ? "Voorbeeld laden…" : "";
    try {
      const result = await request(action, action === "resume" ? sessionStorage.getItem(key) : token);
      if (!result) return;
      if (action === "resume" || action === "status") {
        const meta = await result.json();
        if (ended) return;
        token = meta.token;
        filename = meta.filename;
        sessionStorage.setItem(key, meta.resume);
        find("stamp").textContent = meta.stamp;
        loading.hidden = true;
        available.hidden = false;
        available.querySelector("h2").focus();
        return;
      }
      const blob = await result.blob();
      if (ended) return;
      if (blob.type !== "application/pdf" || !blob.size) throw new Error();
      const url = URL.createObjectURL(blob);
      if (action === "download") {
        const link = document.createElement("a");
        link.href = url;
        link.download = filename;
        link.click();
        setTimeout(() => URL.revokeObjectURL(url), 30000);
        feedback.textContent = "De download is gestart.";
      } else {
        if (navigator.pdfViewerEnabled === false) {
          URL.revokeObjectURL(url);
          throw new Error();
        }
        previewUrl = url;
        const viewer = document.createElement("iframe");
        viewer.title = "Voorbeeld van het planningsrapport";
        viewer.src = url;
        frame.replaceChildren(viewer);
        frame.hidden = false;
        preview.textContent = "Voorbeeld sluiten";
        preview.setAttribute("aria-expanded", "true");
        feedback.textContent = "";
      }
    } catch {
      if (ended) return;
      retry = action;
      feedback.textContent = "";
      loading.hidden = true;
      error.hidden = false;
      error.querySelector("span").textContent = action === "download" ?
        "Het downloaden is mislukt. Probeer het opnieuw." : action === "preview" ?
        "Het voorbeeld laden is mislukt. Probeer het opnieuw." : "Het rapport laden is mislukt. Probeer het opnieuw.";
    } finally {
      pending = false;
      preview.disabled = download.disabled = false;
    }
  }

  preview.onclick = () => previewUrl ? closePreview() : run("preview");
  download.onclick = () => run("download");
  error.querySelector("button").onclick = () => run(retry);

  // Release the active token even on tab close. A real reload obtains a new
  // token from the one-use credential, independent of beacon arrival order.
  let leaving = false;
  window.navigation?.addEventListener("navigate", event => {
    if (!event.downloadRequest && !event.destination.sameDocument) leaving = event.navigationType !== "reload";
  });
  document.addEventListener("click", event => {
    if (event.target.closest("a[href]") && !event.ctrlKey && !event.metaKey) leaving = true;
  });
  window.addEventListener("pagehide", () => {
    if (ended) return;
    ended = true;
    closePreview();
    available.hidden = true;
    if (leaving) sessionStorage.removeItem(key);
    if (token) navigator.sendBeacon(api(leaving ? "leave" : "suspend"), body(token));
  });
  window.addEventListener("pageshow", event => { if (event.persisted) unavailable(); });
  if (token) {
    history.replaceState(null, "", root.dataset.ready);
    run("status");
  } else if (performance.getEntriesByType("navigation")[0]?.type === "reload" && sessionStorage.getItem(key)) {
    run("resume");
  } else {
    unavailable();
  }
  // Anonymisation can invalidate a PDF without changing this user's roles.
  setInterval(() => {
    if (!ended && !pending && token) request("status", token).catch(() => {});
  }, 2000);
})();
