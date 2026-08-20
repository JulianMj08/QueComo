const token = localStorage.getItem("token");

const greetingWord = document.getElementById("greetingWord");
const userName = document.getElementById("userName");
const inputFactura = document.getElementById("factura");
const btnAnalizar = document.getElementById("btnAnalizar");
const analyzeSpinner = document.getElementById("analyzeSpinner");
const btnLabel = document.getElementById("btnLabel");
const estado = document.getElementById("estado");
const btnDespensa = document.getElementById("btnDespensa");
const btnDespensaQuick = document.getElementById("btnDespensaQuick");
const pantrySpinner = document.getElementById("pantrySpinner");
const pantryBtnLabel = document.getElementById("pantryBtnLabel");
const despensa = document.getElementById("despensa");
const logout = document.getElementById("logout");
const dropzone = document.getElementById("dropzone");
const dropzoneTitle = document.getElementById("dropzoneTitle");

if (!token) {
    window.location.href = "/login";
}

function redirectLogin() {
    localStorage.removeItem("token");
    window.location.href = "/login";
}

/* ————— Saludo al usuario ————— */
function updateGreeting() {
    if (localStorage.getItem("qcomo:visited") && greetingWord) {
        greetingWord.textContent = "Bienvenido de nuevo";
    }
    localStorage.setItem("qcomo:visited", "1");
}

async function loadUserName() {
    try {
        const res = await fetch("/api/perfil", {
            headers: {
                Authorization: `Bearer ${token}`
            }
        });

        if (!res.ok) {
            redirectLogin();
            return;
        }

        const data = await res.json();
        userName.textContent = data.name;
    } catch (error) {
        console.error(error);
    }
}

updateGreeting();
loadUserName();

/* ————— Cerrar sesión ————— */
logout.addEventListener("click", () => {
    localStorage.removeItem("token");
    window.location.href = "/";
});

/* ————— Despensa ————— */
function setPantryLoading(isLoading) {
    btnDespensa.disabled = isLoading;
    if (btnDespensaQuick) {
        btnDespensaQuick.disabled = isLoading;
    }
    pantryBtnLabel.textContent = isLoading ? "Cargando..." : "Cargar despensa";
    pantrySpinner.hidden = !isLoading;
}

function renderPantry(productos) {
    despensa.innerHTML = "";

    if (productos.length === 0) {
        despensa.innerHTML = `<p class="empty-state">Aún no hay productos. Sube tu primera factura.</p>`;
        return;
    }

    productos.forEach(producto => {
        const tarjeta = document.createElement("div");
        tarjeta.className = "producto-despensa";
        tarjeta.innerHTML = `
            <span>🛒 ${producto.nombre || "Producto"}</span>
            <strong>${producto.precio || ""}</strong>
        `;
        despensa.appendChild(tarjeta);
    });
}

async function loadPantry() {
    setPantryLoading(true);

    try {
        const res = await fetch("/despensa", {
            headers: {
                Authorization: `Bearer ${token}`
            }
        });

        if (res.status === 401) {
            redirectLogin();
            return;
        }

        const data = await res.json();
        renderPantry(data.productos || []);
    } catch (error) {
        console.error(error);
        despensa.innerHTML = `<p class="empty-state">No se pudo cargar la despensa.</p>`;
    } finally {
        setPantryLoading(false);
    }
}

btnDespensa.addEventListener("click", loadPantry);
if (btnDespensaQuick) {
    btnDespensaQuick.addEventListener("click", () => {
        loadPantry();
        despensa.scrollIntoView({ behavior: "smooth", block: "center" });
    });
}

/* ————— Análisis de factura ————— */
function setAnalyzing(isLoading) {
    btnAnalizar.disabled = isLoading;
    btnLabel.textContent = isLoading ? "Procesando..." : "Analizar factura";
    analyzeSpinner.hidden = !isLoading;
}

function renderProducts(productos) {
    const contenedor = document.getElementById("productos");
    contenedor.innerHTML = "";

    if (productos.length === 0) {
        contenedor.innerHTML = `<p class="empty-state">La factura no tenía productos reconocibles.</p>`;
        return;
    }

    productos.forEach(producto => {
        const tarjeta = document.createElement("div");
        tarjeta.className = "producto";
        tarjeta.innerHTML = `
            <div class="producto-info">
                <div class="producto-nombre">🛒 ${producto.nombre || "Producto"}</div>
            </div>
            <div class="producto-precio">${producto.precio || ""}</div>
        `;
        contenedor.appendChild(tarjeta);
    });
}

async function analizarFactura() {
    if (inputFactura.files.length === 0) {
        estado.textContent = "Selecciona una factura.";
        return;
    }

    const archivo = inputFactura.files[0];
    const formData = new FormData();
    formData.append("img", archivo);

    estado.textContent = "Procesando factura...";
    setAnalyzing(true);

    try {
        const respuesta = await fetch("/facturas", {
            method: "POST",
            headers: {
                Authorization: `Bearer ${token}`
            },
            body: formData
        });

        if (respuesta.status === 401) {
            redirectLogin();
            return;
        }

        const datos = await respuesta.json();
        const factura = datos.resultado;

        document.getElementById("empresa").textContent = factura.empresa || "—";
        document.getElementById("fecha").textContent = factura.fecha || "—";
        document.getElementById("total").textContent = factura.total || "—";

        renderProducts(factura.productos || []);

        document.getElementById("resultado").hidden = false;
        estado.textContent = "✅ Factura procesada correctamente.";
    } catch (error) {
        console.error(error);
        estado.textContent = "❌ Error al procesar la factura.";
    } finally {
        setAnalyzing(false);
    }
}

btnAnalizar.addEventListener("click", analizarFactura);

/* ————— Drag & Drop ————— */
function setDropzoneTitle(text) {
    if (dropzoneTitle) {
        dropzoneTitle.textContent = text;
    }
}

function setupDropzone() {
    ["dragenter", "dragover"].forEach(eventName => {
        dropzone.addEventListener(eventName, event => {
            event.preventDefault();
            dropzone.classList.add("dropzone--dragover");
        });
    });

    ["dragleave", "drop"].forEach(eventName => {
        dropzone.addEventListener(eventName, event => {
            event.preventDefault();
            dropzone.classList.remove("dropzone--dragover");
        });
    });

    dropzone.addEventListener("drop", event => {
        const file = event.dataTransfer.files[0];
        if (!file) {
            return;
        }
        inputFactura.files = event.dataTransfer.files;
        setDropzoneTitle(file.name);
    });

    dropzone.addEventListener("keydown", event => {
        if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            inputFactura.click();
        }
    });

    inputFactura.addEventListener("change", () => {
        const file = inputFactura.files[0];
        setDropzoneTitle(file ? file.name : "Arrastra tu factura aquí");
    });
}

setupDropzone();