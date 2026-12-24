(() => {
  const $ = (id) => document.getElementById(id);
  const alertBox = $("authAlert");
  const pwInput = $("loginPassword");
  const pwToggle = $("pwToggle");

  function showError(msg) {
    if (!msg) {
      alertBox.classList.add("hidden");
      return;
    }
    alertBox.textContent = msg;
    alertBox.classList.remove("hidden");
  }

  pwToggle.addEventListener("click", () => {
    const isPw = pwInput.type === "password";
    pwInput.type = isPw ? "text" : "password";
    pwToggle.textContent = isPw ? "Hide" : "Show";
  });

  $("loginForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const user_id = $("loginUserId").value.trim();
    const password = pwInput.value;

    showError("");
    const btn = $("loginSubmitBtn");
    btn.disabled = true;
    btn.textContent = "Logging in...";

    try {
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_id, password, remember: true }),
      });
      const data = await res.json();
      if (!res.ok || !data.ok) {
        throw new Error(data.error || "Invalid BC TID or password.");
      }
      window.location.href = data.redirect || "/profile";
    } catch (err) {
      showError(err.message);
      btn.disabled = false;
      btn.textContent = "Login";
    }
  });
})();
