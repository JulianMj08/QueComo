const email = document.getElementById("email");
const password = document.getElementById("password");
const btnLogin = document.getElementById("btnLogin");
const btnLabel = document.getElementById("btnLabel");
const spinner = document.getElementById("loginSpinner");
const state = document.getElementById("state");
const form = document.getElementById("loginForm");
const togglePassword = document.getElementById("togglePassword");

const fieldEmail = document.getElementById("fieldEmail");
const emailError = document.getElementById("emailError");
const fieldPassword = document.getElementById("fieldPassword");
const passwordError = document.getElementById("passwordError");

function setInputError(field, errorEl, message) {
    errorEl.textContent = message;
    field.classList.toggle("field--error", message.length > 0);
    if (message) {
        field.querySelector("input").setAttribute("aria-invalid", "true");
    } else {
        field.querySelector("input").removeAttribute("aria-invalid");
    }
}

function showAlert(message) {
    state.textContent = message;
    state.setAttribute("aria-hidden", message ? "false" : "true");
}

function validate(formData) {
    let firstInvalid = null;

    if (!formData.email.trim()) {
        setInputError(fieldEmail, emailError, "Introduce tu correo.");
        firstInvalid = firstInvalid || email;
    } else {
        setInputError(fieldEmail, emailError, "");
    }

    if (!formData.password) {
        setInputError(fieldPassword, passwordError, "Introduce tu contraseña.");
        firstInvalid = firstInvalid || password;
    } else {
        setInputError(fieldPassword, passwordError, "");
    }

    if (firstInvalid) {
        firstInvalid.focus();
    }

    return firstInvalid === null;
}

function setLoading(isLoading) {
    btnLogin.disabled = isLoading;
    btnLabel.textContent = isLoading ? "Entrando..." : "Entrar";
    spinner.hidden = !isLoading;
}

togglePassword.addEventListener("click", () => {
    const isHidden = password.type === "password";
    password.type = isHidden ? "text" : "password";
    togglePassword.setAttribute("aria-pressed", String(isHidden));
    togglePassword.setAttribute("aria-label", isHidden ? "Ocultar contraseña" : "Mostrar contraseña");
    password.focus();
});

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    if (btnLogin.disabled) {
        return;
    }

    showAlert("");

    const user = {
        email: email.value,
        password: password.value
    };

    if (!validate(user)) {
        return;
    }

    setLoading(true);

    try {
        const response = await fetch("/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(user)
        });

        let data;
        try {
            data = await response.json();
        } catch {
            data = {};
        }

        if (response.ok && data.success && data.token) {
            localStorage.setItem("token", data.token);
            showAlert("");
            window.location.href = "/app";
            return;
        }

        localStorage.removeItem("token");

        // 422 validación de Pydantic -> mapear a campos
        if (response.status === 422 && data.detail) {
            const details = Array.isArray(data.detail) ? data.detail : [data.detail];
            const clean = (m) => String(m || "Dato inválido").replace(/^Value error,\s*/i, "");
            let shown = false;
            details.forEach((err) => {
                const loc = err.loc ? err.loc.join(".") : "";
                const msg = clean(err.msg);
                if (loc.includes("email")) {
                    setInputError(fieldEmail, emailError, msg);
                    shown = true;
                } else if (loc.includes("password")) {
                    setInputError(fieldPassword, passwordError, msg);
                    shown = true;
                }
            });
            if (!shown) showAlert("Revisa los datos introducidos.");
            return;
        }

        showAlert(data.message || data.detail || "Credenciales incorrectas");
    } catch (error) {
        console.error(error);
        showAlert("Error al iniciar sesión. Inténtalo de nuevo.");
    } finally {
        setLoading(false);
    }
});