# FRONTEND_ARCHITECTURE.md
# QueComo Frontend Architecture
Version: 1.0

---

## Objetivo

Definir una estructura única, ligera y reutilizable para el frontend
(HTML + CSS + Vanilla JS), alineada con AGENTS.md y DESIGN.md.
Solo aplica a archivos dentro de `static/`.

---

## Estructura de carpetas (static/)

static/
  css/
    variables.css   # Tokens del design system
    base.css        # Reset + primitivas reutilizables
    <pagina>.css    # Estilos específicos de una página
  js/
    <funcion>.js    # Script por página / funcionalidad
  <pagina>.html     # Una página por archivo
  index.html        # Landing de la app

---

## Reglas

- Nunca CSS inline ni JavaScript inline (ver AGENTS.md).
- Un alemanho por página, sin código muerto.
- Tokens de diseño SOLO en variables.css.
- Componentes reutilizables SOLO en base.css.
- Stilos de página en su propio `<página>.css`.

---

## Orden de carga CSS

1. `variables.css`  (tokens)
2. `base.css`       (primitivas)
3. `<página>.css`   (estilos de página, tiene la última palabra)

---

## Nivel reutilizable

components:
  - Button
  - Input
  - Label
  - Card
  - Field (agrupa label + input + help/error)
  - Spinner / Loader
  - Alert

priority:
  - Usar un componente existente
  - Usar un componente compartido (base.css)
  - Crear un componente nuevo

nunca:
  - Duplicar CSS
  - Valores hardcodeados
  - Estilos inline

---

## JavaScript

reglas:
  - ES6+
  - async/await + Fetch API
  - Manejo de errores y estados de carga
  - Funciones pequeñas y reutilizables
  - Un archivo por página en static/js/

session:
  - El token se guarda en localStorage con la clave `token`
  - Las rutas protegidas redirigen a /login si no hay token