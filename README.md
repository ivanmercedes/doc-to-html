# Doc Extract - Conversor de Word a HTML

Este proyecto proporciona herramientas para convertir documentos de Microsoft Word (`.docx`) a formato HTML limpio y estructurado.

## Estructura del Proyecto

*   **`converter.py`**: Módulo principal que contiene la lógica de conversión utilizando `mammoth`.
*   **`api.py`**: API REST construida con FastAPI para convertir archivos mediante peticiones HTTP.
*   **`main.py`**: Interfaz gráfica de usuario (GUI) basada en `tkinter` y `ttkbootstrap` para uso en escritorio.
*   **`test_conversion.py`**: Script de pruebas básicas para verificar la conversión.
*   **`Dockerfile`**: Configuración para desplegar la API en un contenedor Docker.

## Requisitos

*   Python 3.11+
*   Dependencias listadas en `requirements.txt`:
    *   `mammoth`
    *   `fastapi`
    *   `uvicorn`
    *   `python-multipart`
    *   `ttkbootstrap`

## Instalación

1.  Clona el repositorio o descarga los archivos.
2.  Crea un entorno virtual (opcional pero recomendado):
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # En Linux/Mac
    # .venv\Scripts\activate  # En Windows
    ```
3.  Instala las dependencias:
    ```bash
    pip install -r requirements.txt
    ```

## Uso

### Interfaz Gráfica (GUI)

Para ejecutar la aplicación de escritorio:

```bash
python main.py
```

Esto abrirá una ventana donde podrás seleccionar un archivo `.docx` y ver el HTML generado.

### API REST

Para iniciar el servidor API:

```bash
uvicorn api:app --reload
```
o
```bash
python api.py
```

El servidor se iniciará en `http://localhost:8000`. Puedes probar los endpoints interactivos en `http://localhost:8000/docs` (Swagger UI).

### Pruebas

Para ejecutar las pruebas básicas con un archivo `example.docx`:

```bash
python test_conversion.py
```

## Docker

Para construir y ejecutar la imagen Docker:

1.  Construir la imagen:
    ```bash
    docker build -t doc-extract .
    ```
2.  Ejecutar el contenedor:
    ```bash
    docker run -p 8000:8000 doc-extract
    ```
La API estará disponible en `http://localhost:8000`.
