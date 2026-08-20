const token = localStorage.getItem("token");

if (token) {
    ["navbarAuth", "heroAuth", "ctaAuth"].forEach(id => {
        const el = document.getElementById(id);
        if (el) {
            el.hidden = true;
        }
    });

    ["navbarDashboard", "heroDashboard", "ctaDashboard"].forEach(id => {
        const el = document.getElementById(id);
        if (el) {
            el.hidden = false;
        }
    });
}