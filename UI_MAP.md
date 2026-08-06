# UI_MAP.md
# QueComo UI Map
Version: 1.0

---

## Páginas

| Ruta | Página               | Archivo            | Estado |
|------|----------------------|--------------------|--------|
| `/`   | Landing              | index.html         | exists |
| `/registro` | Registro     | register.html      | exists |
| `/login`    | Login        | login.html         | rework |
| `/app`      | Despensa     | my_pantry.html     | exists |
| `/perfil`   | Perfil        | profile.html       | exists |

---

## Componentes compartidos (base.css)

| Componente  | Clase(s)                                |
|-------------|-----------------------------------------|
| Button      | `.btn` `.btn--primary` `.btn--secondary` `.btn--danger` `.btn--block` `.btn--loading` |
| Input       | `.input-field` `.input`                 |
| Label       | `.label`                                |
| Field       | `.field` `.field--error`                |
| Auth card   | `.auth-card`                            |
| Spinner     | `.spinner`                               |
| Alert       | `.alert` `.alert--error` `.alert--success` `.alert--info` |

---

## Estados de UI

- Loading: botón deshabilitado + `.spinner`
- Error: `.field--error` en inputs + `.alert--error`
- Éxito: `.alert--success`
- Vacío / inicial: card centrada con estado inicial

---

## Flujo Login

1. Usuario ingresa email + contraseña
2. Valida campos no vacíos (foco al primer inválido)
3. POST /login con el token response
4. Guarda `token` en localStorage
5. Redirige a /app

---

## Accesibilidad

- `<label>` asociado con `for`/`id` en cada input
- Errores con `aria-live`
- Toggle contraseña con `aria-pressed` y `aria-label`
- Focus visible en todos los controles