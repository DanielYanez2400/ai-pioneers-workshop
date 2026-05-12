# Workshop AI Pioneers - Databricks AI Features

Workshop interactivo que cubre las funcionalidades de inteligencia artificial de Databricks aplicadas a un escenario de **Retail Analytics**.

## Contenido del Workshop

| # | Notebook | Tema | SDK / API | Duración |
|---|----------|------|-----------|----------|
| 00 | `00_setup_datos` | Configuración y generación de datos sintéticos | PySpark | 10 min |
| 01 | `01_ai_functions` | AI Functions en SQL (sentimiento, clasificación, extracción) | SQL nativo | 30 min |
| 02 | `02_genie_spaces` | Genie: consultas en lenguaje natural sobre datos | `w.genie` SDK | 25 min |
| 03 | `03_knowledge_assistant` | Agent Bricks: Knowledge Assistant con RAG | `w.knowledge_assistants` SDK | 25 min |
| 04 | `04_supervisor_multiagente` | Supervisor Multi-Agente (orquestación) | UI + Responses API | 25 min |

## Arquitectura

```
                    ┌─────────────────────┐
                    │   Supervisor Agent   │
                    └──────┬────┬─────────┘
                           │    │
              ┌────────────┘    └────────────┐
              ▼                               ▼
    ┌─────────────────┐            ┌─────────────────┐
    │  Genie Space    │            │ Knowledge Asst. │
    │  (SQL + datos)  │            │ (RAG + docs)    │
    └────────┬────────┘            └────────┬────────┘
             │                               │
    ┌────────┴────────┐            ┌────────┴────────┐
    │ Unity Catalog   │            │ Volumes         │
    │ - stores        │            │ - Políticas     │
    │ - sales         │            │ - Manuales      │
    │ - products      │            │ - Procedimientos│
    │ - inventory     │            │ - Guías         │
    │ + AI Functions  │            │                 │
    └─────────────────┘            └─────────────────┘
```

## Prerequisitos

- Workspace de Databricks con **Unity Catalog** habilitado
- **SQL Warehouse Serverless** (requerido para AI Functions y Genie Spaces)
- Permisos de `CREATE CATALOG` o `CREATE SCHEMA` en el catálogo objetivo
- [Databricks CLI](https://docs.databricks.com/dev-tools/cli/install.html) v0.230+ instalado
- Perfil de autenticación configurado (`databricks configure`)

## Instalación y Despliegue

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd ai_pioneers
```

### 2. Configurar el perfil de Databricks

Si aún no tienes un perfil configurado:

```bash
databricks configure --profile DEFAULT
```

### 3. Personalizar variables (opcional)

Edita `databricks.yml` para cambiar el catálogo, esquema o perfil:

```yaml
variables:
  catalog:
    default: "mi_catalogo"      # Cambia al catálogo deseado
  schema:
    default: "mi_esquema"       # Cambia al esquema deseado

targets:
  dev:
    workspace:
      profile: MI_PERFIL        # Cambia al nombre de tu perfil
```

### 4. Validar y desplegar

```bash
# Validar la configuración
databricks bundle validate

# Desplegar notebooks, job y archivos
databricks bundle deploy
```

### 5. Generar los datos

Opción A - Ejecutar el job de setup:

```bash
databricks bundle run setup_workshop
```

Opción B - Ejecutar el notebook manualmente:
1. Abre el notebook `00_setup_datos` en tu workspace de Databricks
2. Configura los widgets de `catalog` y `schema`
3. Ejecuta todas las celdas

### 6. Seguir el workshop

Abre los notebooks en orden (01 → 04) en el workspace de Databricks y sigue las instrucciones en cada uno.

## Estructura del Proyecto

```
ai_pioneers/
├── databricks.yml              # Configuración principal de DABs
├── resources/
│   └── workshop_job.yml        # Job para generación de datos
├── src/
│   ├── notebooks/
│   │   ├── 00_setup_datos.ipynb
│   │   ├── 01_ai_functions.ipynb
│   │   ├── 02_genie_spaces.ipynb
│   │   ├── 03_knowledge_assistant.ipynb
│   │   └── 04_supervisor_multiagente.ipynb
│   ├── docs/                   # Documentos para el Knowledge Assistant
│   │   ├── politica_devoluciones.txt
│   │   ├── manual_empleados.txt
│   │   ├── guia_productos.txt
│   │   └── procedimientos_inventario.txt
│   ├── images/                 # Capturas de pantalla para NB04
│   │   ├── 01_UI_Databricks.png
│   │   ├── 02_Create_Agent.png
│   │   ├── 03_Create_Supervisor_Agent.png
│   │   ├── 04_Filling_Form.png
│   │   ├── 05_Filling_Form.png
│   │   ├── 06_MAS_UI.png
│   │   └── 07_Endpoint.png
│   └── utils/
│       └── workshop_config.py  # Helper de configuración
├── README.md
└── .gitignore
```

## Datos Sintéticos

El notebook 00 genera las siguientes tablas en Unity Catalog:

| Tabla | Filas | Descripción |
|-------|------:|-------------|
| `stores` | 500 | Tiendas de RetailCorp por región de México |
| `employees` | 2,000 | Empleados con roles, departamentos y salarios |
| `products` | 1,000 | Catálogo con 6 categorías y descripciones en español |
| `sales` | 50,000 | Transacciones de venta del último año |
| `customer_reviews` | 5,000 | Reseñas de clientes en español |
| `support_tickets` | 3,000 | Tickets de soporte con descripciones en español |
| `inventory` | 10,000 | Niveles de inventario por tienda y producto |

## Limpieza

Para eliminar todos los recursos desplegados:

```bash
databricks bundle destroy
```

Para eliminar también el esquema y datos en Unity Catalog, ejecuta la celda de limpieza en el notebook 04.

## Notas Técnicas

- **Notebooks 02 y 03** usan `%pip install --upgrade databricks-sdk` + `dbutils.library.restartPython()` al inicio para garantizar la versión más reciente del SDK
- **Notebook 02** (Genie) requiere un `warehouse_id` de un SQL Warehouse Serverless, ingresado via widget
- **Notebook 03** (KA) usa el SDK con el flujo: crear KA → crear Knowledge Source (FilesSpec) → sincronizar
- **Notebook 04** (Supervisor) se crea desde la UI de Databricks; el notebook incluye una guía paso a paso con capturas de pantalla
- Los endpoints de Agent Bricks usan la **Responses API** (campo `input`), no la Chat Completions API (`messages`)

## Solución de Problemas

| Problema | Solución |
|----------|----------|
| `AI Functions no disponibles` | Verificar que el SQL Warehouse es Serverless |
| `No se pueden crear tablas` | Verificar permisos de CREATE SCHEMA/CATALOG |
| `Genie Space no responde` | Esperar 1-2 min después de la creación; verificar warehouse |
| `KA endpoint PROVISIONING` | Esperar 2-5 min; verificar Volume con documentos |
| `'messages' field is not supported` | Usar `input` en vez de `messages` (Responses API) |
| `TABLE_OR_VIEW_NOT_FOUND` en SQL | Verificar que `USE CATALOG/SCHEMA` se ejecute en celda `%sql` |
| `Bundle validate falla` | Verificar Databricks CLI v0.230+ y perfil configurado |
