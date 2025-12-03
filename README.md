# Gemini RAG System

Sistema RAG completo con Gemini, Supabase, FastAPI y Next.js.

## Requisitos Previos

1.  **Python 3.10+**
2.  **Node.js 18+**
3.  **Cuenta en Supabase** (con proyecto creado)
4.  **API Key de Google Gemini**

## Configuración

### 1. Base de Datos (Supabase)

1.  Ve al SQL Editor de tu proyecto en Supabase.
2.  Copia y ejecuta el contenido de `supabase_schema.sql`.

### 2. Backend (FastAPI)

1.  Navega a la carpeta `backend`:
    ```bash
    cd backend
    ```
2.  Crea un entorno virtual e instala dependencias:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt
    ```
3.  Configura las variables de entorno:
    Crea un archivo `.env` en `backend/` con:
    ```env
    SUPABASE_URL="tu_supabase_url"
    SUPABASE_KEY="tu_supabase_anon_key"
    GEMINI_API_KEY="tu_gemini_api_key"
    ```
4.  Corre el servidor:
    ```bash
    uvicorn app.main:app --reload
    ```
    El backend correrá en `http://localhost:8000`.

### 3. Frontend (Next.js)

1.  Navega a la carpeta `frontend`:
    ```bash
    cd frontend
    ```
2.  Instala dependencias (si no lo has hecho):
    ```bash
    npm install
    ```
3.  Corre el servidor de desarrollo:
    ```bash
    npm run dev
    ```
    El frontend correrá en `http://localhost:3000`.

## Uso

1.  Abre `http://localhost:3000`.
2.  Sube un archivo Markdown (.md) usando el panel de la izquierda.
3.  Espera a que se procese (verás los chunks aparecer abajo).
4.  Usa el chat a la derecha para preguntar sobre el contenido.

## Estructura del Proyecto

-   `backend/`: API FastAPI, lógica RAG, servicios.
-   `frontend/`: UI Next.js, componentes React.
-   `supabase_schema.sql`: Script SQL para la BD.
