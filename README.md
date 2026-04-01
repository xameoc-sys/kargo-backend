# Kargo Backend API

Backend ligero construido con FastAPI para la landing page de Kargo.

## Stack

- **FastAPI** - Framework web moderno y rápido
- **SQLite + aiosqlite** - Base de datos ligera con soporte async
- **SQLAlchemy 2.0** - ORM con soporte async completo
- **Pydantic** - Validación de datos
- **Uvicorn** - Servidor ASGI de alto rendimiento

## Instalación

```bash
cd kargo-backend
pip install -r requirements.txt
```

## Ejecutar

```bash
# Modo desarrollo (con hot-reload)
python main.py

# O con uvicorn directamente
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El servidor estará disponible en: `http://localhost:8000`

## Documentación automática

FastAPI genera documentación interactiva automáticamente:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Health
- `GET /health` - Health check

### Leads (Solicitudes de demo)
- `POST /api/leads` - Crear nuevo lead
- `GET /api/leads` - Listar todos los leads
- `GET /api/leads/{id}` - Obtener lead por ID
- `DELETE /api/leads/{id}` - Eliminar lead

### Contact
- `POST /api/contact` - Crear mensaje de contacto
- `GET /api/contact` - Listar mensajes de contacto

### Stats
- `GET /api/stats` - Estadísticas generales

## Ejemplo de uso

### Crear un lead (POST)
```bash
curl -X POST http://localhost:8000/api/leads \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "email": "juan@empresa.com",
    "company": "TechCorp",
    "employees": "11-50"
  }'
```

### Listar leads
```bash
curl http://localhost:8000/api/leads
```

## Producción

Para producción, usa:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

Considera:
- Cambiar `allow_origins=["*"]` en CORS por tu dominio específico
- Usar una base de datos más robusta (PostgreSQL)
- Agregar autenticación a los endpoints de admin
- Configurar un reverse proxy (nginx) con HTTPS
