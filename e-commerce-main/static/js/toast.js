(function () {
  function ensureContainer() {
    var el = document.getElementById("toast-container");
    if (!el) {
      el = document.createElement("div");
      el.id = "toast-container";
      el.className = "toast-container";
      el.setAttribute("aria-live", "polite");
      el.setAttribute("aria-relevant", "additions");
      document.body.appendChild(el);
    }
    return el;
  }

  /**
   * @param {string} message
   * @param {{ variant?: 'success'|'error'|'info', duration?: number }} [opts]
   */
  window.showToast = function (message, opts) {
    opts = opts || {};
    var variant = opts.variant || "info";
    var duration = opts.duration != null ? opts.duration : 3400;

    var container = ensureContainer();
    var toast = document.createElement("div");
    toast.className = "toast toast--" + variant;
    toast.setAttribute("role", "status");
    toast.textContent = message;
    container.appendChild(toast);

    requestAnimationFrame(function () {
      toast.classList.add("toast--visible");
    });

    setTimeout(function () {
      toast.classList.remove("toast--visible");
      toast.classList.add("toast--out");
      setTimeout(function () {
        toast.remove();
        if (container.children.length === 0) {
          container.remove();
        }
      }, 280);
    }, duration);
  };
})();
