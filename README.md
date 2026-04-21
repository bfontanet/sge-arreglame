# SGE-Arréglame

Práctica de Odoo 19 para reparar módulos con errores de configuración y desarrollo.
<img src="assets/img/minion_bailando.gif" width="150" alt="Venga, tú puedes">

## Enunciado

Dispones de 5 módulos de Odoo 19 con pequeños errores:

- ArreglameA
- ArreglameB
- ArreglameC
- ArreglameD
- ArreglameE

Tu tarea consiste en corregirlos para que puedan instalarse y funcionar correctamente en Odoo 19.

### Objetivo

Debes reparar los cinco módulos y dejar cada uno operativo.

### Qué debe conseguirse

1. En ArreglameA, ArreglameB, ArreglameC y ArreglameD debe poder verse:
	- El listado de exámenes.
	- La ficha de cada examen.
2. En ArreglameE debe poder visualizarse el JSON en:
	- http://odoo.local:8069/api/examenes
3. En la vista formulario debe mostrarse correctamente el nombre del alumno en el encabezado o título de la ficha.

	<img src="assets/img/captura_nombre_alumno_form.jpg" width="500" alt="Ejemplo: nombre del alumno en el formulario">

4. Los cinco módulos deben poder convivir instalados a la vez en la misma instancia de Odoo 19.
   > **Nota:** cada módulo tiene su propio nombre técnico y modelo. No copies código de un módulo a otro, cada uno se resuelve de forma independiente.

## Instrucciones de entrega (Git)

La entrega se hace en una rama propia del alumno, con 5 commits: uno por cada módulo.

### 1) Clonar el repositorio dentro de tu carpeta de trabajo de Odoo

Los módulos deben estar accesibles por Odoo, **no** dentro de `custom_addons`.
El truco es clonar el repo directamente en tu carpeta de trabajo (por ejemplo `OdooDev/`)
y añadir su ruta al `addons_path` de `odoo.conf`:

```bash
# Desde tu carpeta OdooDev (o donde tengas Odoo instalado)
git clone https://github.com/bfontanet/sge-arreglame.git
```

Esto crea la carpeta `sge-arreglame/` con los módulos directamente en su raíz, que es lo que Odoo necesita.

### 2) Añadir la ruta al addons_path

Edita tu `odoo.conf` y añade la carpeta del repo al `addons_path`:

```ini
addons_path = ...,C:/Users/TU_USUARIO/OdooDev/sge-arreglame
```

> Reinicia Odoo y ya deberían aparecer los módulos ArreglameA-E en la lista de apps.

### 3) Crear tu rama de trabajo

```bash
cd sge-arreglame
git checkout -b alumno-tu_nombre_apellido
```

### 4) Reparar y commitear módulo a módulo (5 commits)

Importante:

- Haz exactamente **1 commit por módulo**.
- No mezcles cambios de varios módulos en un mismo commit.
- Prueba que el módulo se instala correctamente antes de hacer el commit.

#### Commit 1: ArreglameA

```bash
git add ArreglameA
git commit -m "Fix ArreglameA"
```

#### Commit 2: ArreglameB

```bash
git add ArreglameB
git commit -m "Fix ArreglameB"
```

#### Commit 3: ArreglameC

```bash
git add ArreglameC
git commit -m "Fix ArreglameC"
```

#### Commit 4: ArreglameD

```bash
git add ArreglameD
git commit -m "Fix ArreglameD"
```

#### Commit 5: ArreglameE

```bash
git add ArreglameE
git commit -m "Fix ArreglameE"
```

### 5) Comprobar historial limpio

Debe verse un historial corto con los 5 commits de corrección:

```bash
git log --oneline --decorate -n 10
```

### 6) Subir tu rama al remoto

```bash
git push -u origin alumno-tu_nombre_apellido
```

### 7) Abrir Pull Request

1. Ve a https://github.com/bfontanet/sge-arreglame
2. Verás un aviso amarillo con tu rama y el botón **"Compare & pull request"** — haz clic.
3. Comprueba que la base es `main` y la rama de comparación es la tuya.
4. En el título pon tu nombre y apellido, por ejemplo: `Entrega - Bego Fontanet`.
5. Haz clic en **"Create pull request"**.

## Recomendaciones

- No cambies nombres de carpetas de módulos.
- No borres archivos sin justificación.
- Mantén los cambios mínimos necesarios para arreglar cada módulo.
- Verifica instalación y funcionamiento antes de cada commit.
