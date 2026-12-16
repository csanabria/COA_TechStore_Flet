# Techstore con Flet

Aplicación de tienda de tecnología construida con Python y Flet.

## Estructura

```text
assets/       Recursos estáticos de Flet
backend/      Modelos y lógica de catálogo Python integrada
frontend/     Interfaz de usuario Flet
main.py       Punto de entrada
```

El backend es un módulo Python dentro de la aplicación Flet; no inicia un
servidor API separado.

## Requisitos

- Python 3.10 o superior
- pip
- Flet 1.1.4, fijado en `requirements.txt`

## Instalación

Desde la carpeta del proyecto, instala las dependencias:

```powershell
python -m pip install -r requirements.txt
```

## Ejecutar

```powershell
python main.py
```

La aplicación incluye un carrusel de promociones, búsqueda de demostración,
un carrusel horizontal de 13 categorías y un catálogo de 20 productos que se
filtra al seleccionar una categoría. Las tarjetas utilizan ilustraciones
locales. El botón del encabezado permite alternar entre el modo claro y el
modo oscuro. También permite cambiar entre español e inglés; las traducciones
de la interfaz se mantienen en `frontend/strings.resx`. El logotipo compartido
se encuentra en `assets/techstore-logo.png` y se carga desde
`frontend/branding.py`; `assets/favicon.png` usa esa imagen. El recurso
`assets/icons/loading-animation.png` permanece transparente para ocultar el
loader estático de Flet y dejar visible el loader animado de la aplicación.
El loader inicial anima el logotipo y se desvanece hacia la página principal.
Su duración mínima se configura en `LOADER_MIN_DISPLAY_SECONDS`.
Los archivos `index.html`, `styles.css` y `app.js` corresponden al prototipo web
estático original; para iniciar la aplicación Flet usa `main.py`.