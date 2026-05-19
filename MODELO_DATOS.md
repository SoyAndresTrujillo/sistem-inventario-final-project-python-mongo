# Modelo de Datos · Sistema de Inventario

Base: MongoDB `sistema_inventario` (Django + djongo).

Las flechas representan referencias por `_id` (FK en Django).
Las colecciones del prefijo `auth_` y `django_` son nativas del framework.

## Diagrama ER

```mermaid
erDiagram
    %% ───── INVENTARIO ─────
    inventario_categoria ||--o{ inventario_producto : "categoria_id"
    inventario_producto  ||--o{ inventario_movimientoinventario : "producto_id"

    inventario_categoria {
        ObjectId _id PK
        string   nombre
        string   descripcion
        datetime creado
    }
    inventario_producto {
        ObjectId _id PK
        string   nombre
        string   descripcion
        decimal  precio
        int      stock
        int      stock_minimo
        ObjectId categoria_id FK
        datetime creado
        datetime actualizado
    }
    inventario_movimientoinventario {
        ObjectId _id PK
        ObjectId producto_id FK
        string   tipo "entrada|salida"
        int      cantidad
        string   observaciones
        datetime fecha
    }

    %% ───── PERMISOS ─────
    permisos_rol           ||--o{ permisos_rol_permisos : "rol_id"
    permisos_permiso       ||--o{ permisos_rol_permisos : "permiso_id"
    permisos_rol           ||--o{ permisos_usuariorol   : "rol_id"
    auth_user              ||--|| permisos_usuariorol   : "usuario_id (1:1)"

    permisos_permiso {
        ObjectId _id PK
        string   nombre
        string   codigo UK
        string   descripcion
    }
    permisos_rol {
        ObjectId _id PK
        string   nombre UK
        string   descripcion
    }
    permisos_rol_permisos {
        ObjectId _id PK
        ObjectId rol_id FK
        ObjectId permiso_id FK
    }
    permisos_usuariorol {
        ObjectId _id PK
        ObjectId usuario_id FK "OneToOne"
        ObjectId rol_id FK
    }

    %% ───── AUTH (Django built-in) ─────
    auth_user ||--o{ auth_user_groups            : ""
    auth_user ||--o{ auth_user_user_permissions  : ""
    auth_group ||--o{ auth_user_groups           : ""
    auth_group ||--o{ auth_group_permissions     : ""
    auth_permission ||--o{ auth_user_user_permissions : ""
    auth_permission ||--o{ auth_group_permissions     : ""

    auth_user {
        ObjectId _id PK
        string   username UK
        string   password
        string   email
        bool     is_staff
        bool     is_superuser
        bool     is_active
        datetime date_joined
        datetime last_login
    }
    auth_group {
        ObjectId _id PK
        string   name UK
    }
    auth_permission {
        ObjectId _id PK
        string   name
        string   codename
        ObjectId content_type_id FK
    }
```

## Relaciones por módulo

### Inventario
| Origen | Destino | Tipo | Campo FK |
|---|---|---|---|
| Producto | Categoría | N:1 | `categoria_id` (SET_NULL) |
| MovimientoInventario | Producto | N:1 | `producto_id` (CASCADE) |

### Permisos
| Origen | Destino | Tipo | Campo FK |
|---|---|---|---|
| Rol | Permiso | M:N | tabla `permisos_rol_permisos` |
| UsuarioRol | User (auth_user) | 1:1 | `usuario_id` (CASCADE) |
| UsuarioRol | Rol | N:1 | `rol_id` (SET_NULL) |

### Auth (Django)
| Origen | Destino | Tipo |
|---|---|---|
| User | Group | M:N (`auth_user_groups`) |
| User | Permission | M:N (`auth_user_user_permissions`) |
| Group | Permission | M:N (`auth_group_permissions`) |
| Permission | ContentType | N:1 |

## Vista jerárquica

```
auth_user (Django)
└── permisos_usuariorol (1:1)
    └── permisos_rol
        └── permisos_rol_permisos (M:N)
            └── permisos_permiso

inventario_categoria
└── inventario_producto (1:N)
    └── inventario_movimientoinventario (1:N)
```

## Cómo visualizarlo

- **GitHub**: el bloque ` ```mermaid ` se renderiza automático al abrir el archivo.
- **VS Code**: instala la extensión *Markdown Preview Mermaid Support* y abre el preview (`⌘ ⇧ V`).
- **Online**: pega el contenido del bloque `mermaid` en https://mermaid.live
