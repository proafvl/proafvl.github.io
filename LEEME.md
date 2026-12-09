# Visor de profilaxis antibiótica quirúrgica: aplicación web instalable

Esta carpeta contiene el visor listo para publicar como aplicación web instalable (PWA). Cuando se agrega a la pantalla de inicio del celular, aparece con el ícono propio (bisturí y cruz) y el nombre **Profilaxis Qx** (nombre completo dentro de la aplicación: Profilaxis antibiótica prequirúrgica), y se abre a pantalla completa, sin la barra del navegador. Después de abrirlo una vez con conexión, también funciona sin internet.

## Contenido

| Archivo | Para qué sirve |
|---|---|
| `index.html` | El visor |
| `data.json` | Procedimientos, dosis, recomendaciones y matriz de refuerzos |
| `manifest.webmanifest` | Nombre, ícono y colores de la aplicación |
| `sw.js` | Permite el uso sin conexión |
| `icons/` | Íconos en todos los tamaños, sobre fondo blanco |
| `actualizar_datos/generar_datos.py` | Regenera `data.json` desde los archivos de Excel |

## Requisitos para publicarlo

1. Un servidor web que entregue los archivos por **https**. Sin https no se instala ni funciona sin conexión.
2. Publicar **toda la carpeta tal como está**, conservando la estructura.
3. Si se publica en la intranet, confirmar que se puede abrir desde celulares fuera de la red del hospital (datos móviles). Si no, los médicos solo lo podrán abrir dentro de la red.

### Opción A: servidor de la Fundación (Sistemas)
Copiar la carpeta a un directorio del servidor web institucional, por ejemplo `https://<dominio de la Fundación>/profilaxis/`. No requiere base de datos ni programación del lado del servidor: son archivos estáticos.

### Opción B: GitHub Pages (gratuito)
1. Crear una cuenta en github.com, de preferencia institucional, y un repositorio nuevo, por ejemplo `profilaxis-fvl`.
2. Subir todos los archivos de esta carpeta con **Add file → Upload files**.
3. En **Settings → Pages**, elegir la rama `main` y la carpeta `/ (root)`, y guardar.
4. En uno o dos minutos queda en `https://proafvl.github.io/`.

El contenido queda público. No contiene datos de pacientes, pero conviene que la Fundación apruebe publicar ahí la guía.

## Cómo instalarlo en el celular

- **iPhone (Safari):** abrir el enlace → botón Compartir → **Agregar a pantalla de inicio** → Agregar.
- **Android (Chrome):** abrir el enlace → menú ⋮ → **Instalar aplicación** o **Agregar a la pantalla principal**.

## Cómo actualizar la información

Cuando cambie la matriz de refuerzos o la base de procedimientos:

1. Ejecutar, con Python y `openpyxl` instalados:
   `python generar_datos.py Matriz_profilaxis_refuerzos.xlsx BD_ISO.xlsx`
2. Reemplazar `data.json` en el servidor por el nuevo.
3. Abrir `sw.js` y cambiar la fecha de `VERSION`, por ejemplo `"profilaxis-2027-03-15"`. Así los celulares descartan la copia guardada.

Los archivos de Excel deben conservar la misma estructura: las mismas hojas, columnas y encabezados `Profilaxis: …`.

## Control documental (JCI)

Se recomienda registrar el visor como herramienta de apoyo vinculada a la *Guía para la prevención de infección del sitio operatorio*, con su versión, fecha de vigencia y responsable de actualización (PROA). Cada actualización de `data.json` debe corresponder a una versión aprobada de la matriz.

## Licencia del ícono

El ícono proviene de Flaticon. Con la licencia gratuita, Flaticon exige atribuir al autor: el pie del visor dice "Ícono de la aplicación: Flaticon"; complételo con el nombre del autor que aparece en la página de descarga del ícono (por ejemplo, "Ícono de [autor] - Flaticon"). Con una suscripción Premium, la atribución no es obligatoria.
