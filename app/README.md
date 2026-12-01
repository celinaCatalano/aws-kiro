# API — aws-kiro Notes

Backend FastAPI + MongoDB Atlas. Deploy en Railway (gratis).

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Health check |
| GET | `/notes` | Listar notas |
| POST | `/notes` | Crear nota `{title, content}` |
| DELETE | `/notes/{id}` | Eliminar nota |

## Deploy en Railway (gratis)

1. Creá cuenta en [railway.app](https://railway.app)
2. New Project → Deploy from GitHub repo → `aws-kiro`
3. Root directory: `app`
4. Agregá variable de entorno: `MONGODB_URI` = tu connection string de Atlas
5. Railway detecta el `Procfile` y lanza `uvicorn` automáticamente

## MongoDB Atlas gratis

1. [mongodb.com/atlas](https://www.mongodb.com/cloud/atlas/register) → Free tier (M0)
2. Creá cluster → Connect → Drivers → copiá el URI
3. Pegalo como `MONGODB_URI` en Railway

## Frontend

El HTML en `docs/index.html` se publica en GitHub Pages automáticamente.
Para apuntarlo a tu API de Railway, abrí la consola del navegador y ejecutá:

```js
localStorage.setItem('apiUrl', 'https://TU-APP.up.railway.app')
```
