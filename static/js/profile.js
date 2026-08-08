const nameEl = document.getElementById("name");
const emailEl = document.getElementById("email");
const avatarInitials = document.getElementById("avatarInitials");
const accountName = document.getElementById("accountName");
const accountEmail = document.getElementById("accountEmail");
const accountId = document.getElementById("accountId");
const profileError = document.getElementById("profileError");
const logout = document.getElementById("logout");

const token = localStorage.getItem("token");

function initialsOf(name) {
    return name
        .trim()
        .split(/\s+/)
        .slice(0, 2)
        .map(word => word.charAt(0))
        .join("")
        .toUpperCase();
}

function renderProfile(data) {
    nameEl.textContent = data.name;
    emailEl.textContent = data.email;
    avatarInitials.textContent = initialsOf(data.name);
    accountName.textContent = data.name;
    accountEmail.textContent = data.email;
    accountId.textContent = data.id;
}

function showError() {
    profileError.hidden = false;
    profileError.textContent = "No se pudo cargar tu perfil. Inténtalo de nuevo.";
}

document.addEventListener("DOMContentLoaded", async () => {
    if (!token) {
        window.location.href = "/login";
        return;
    }

    try {
        const res = await fetch("/api/perfil", {
            headers: {
                Authorization: `Bearer ${token}`
            }
        });

        if (!res.ok) {
            localStorage.removeItem("token");
            window.location.href = "/login";
            return;
        }

        renderProfile(await res.json());
    } catch (error) {
        console.error(error);
        showError();
    }
});

logout.addEventListener("click", () => {
    localStorage.removeItem("token");
    window.location.href = "/login";
});