const nameInput = document.getElementById("name");
const email = document.getElementById("email");
const password = document.getElementById("password");
const form = document.getElementById("registerForm");
const btnRegister = document.getElementById("btnRegister");
const btnLabel = document.getElementById("btnLabel");
const spinner = document.getElementById("registerSpinner");
const state = document.getElementById("state");
const togglePassword = document.getElementById("togglePassword");

const fieldName = document.getElementById("fieldName");
const nameError = document.getElementById("nameError");
const fieldEmail = document.getElementById("fieldEmail");
const emailError = document.getElementById("emailError");
const fieldPassword = document.getElementById("fieldPassword");
const passwordError = document.getElementById("passwordError");

function setInputError(field, errorEl, message) {
    errorEl.textContent = message;
    field.classList.toggle("field--error", message.length > 0);
    const input = field.querySelector("input");
    if (message) {
        input.setAttribute("aria-invalid", "true");
    } else {
        input.removeAttribute("aria-invalid");
    }
}

function showAlert(message) {
    state.textContent = message;
    state.setAttribute("aria-hidden", message ? "false" : "true");
}

function validate(formData) {
    let firstInvalid = null;

    if (!formData.name.trim()) {
        setInputError(fieldName, nameError, "Introduce tu nombre.");
        firstInvalid = firstInvalid || nameInput;
    } else {
        setInputError(fieldName, nameError, "");
    }

    if (!formData.email.trim()) {
        setInputError(fieldEmail, emailError, "Introduce tu correo.");
        firstInvalid = firstInvalid || email;
    } else {
        setInputError(fieldEmail, emailError, "");
    }

    if (!formData.password) {
        setInputError(fieldPassword, passwordError, "Crea una contraseña.");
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
    btnRegister.disabled = isLoading;
    btnLabel.textContent = isLoading ? "Creando cuenta..." : "Crear cuenta";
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

    if (btnRegister.disabled) {
        return;
    }

    showAlert("");

    const user = {
        name: nameInput.value,
        email: email.value,
        password: password.value
    };

    if (!validate(user)) {
        return;
    }

    setLoading(true);

    try {
        const response = await fetch("/registro", {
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
            showAlert(data.message || "Usuario creado correctamente");
            window.location.href = "/app";
            return;
        }

        localStorage.removeItem("token");

        if (response.status === 422 && data.detail) {
            const details = Array.isArray(data.detail) ? data.detail : [data.detail];
            const clean = (m) => String(m || "Dato inválido").replace(/^Value error,\s*/i, "");
            let shown = false;
            details.forEach((err) => {
                const loc = err.loc ? err.loc.join(".") : "";
                const msg = clean(err.msg);
                if (loc.includes("name")) {
                    setInputError(fieldName, nameError, msg);
                    shown = true;
                } else if (loc.includes("email")) {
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

        showAlert(data.message || data.detail || "No se pudo crear la cuenta.");
    } catch (error) {
        console.error(error);
        showAlert("Error al crear el usuario. Inténtalo de nuevo.");
    } finally {
        setLoading(false);
    }
});