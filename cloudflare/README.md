# Publicación en Cloudflare Pages

| Proyecto | Carpeta publicada | Dirección |
|---|---|---|
| `museo-de-cera-tijuana` | `museo-de-cera-tijuana/preview` | https://museo-de-cera-tijuana.pages.dev |
| `level-wireless` | `level-wireless/build/_artifact` (se regenera con `generar_preview.py`) | https://level-wireless.pages.dev |

Si el nombre `*.pages.dev` ya está ocupado por otra cuenta, Cloudflare agrega un sufijo y la dirección final aparece al terminar el despliegue.

## Opción A: automática (todos los proyectos)

```bash
CLOUDFLARE_ACCOUNT_ID=<id de cuenta> CLOUDFLARE_API_TOKEN=<token> bash cloudflare/desplegar.sh
```

Para publicar solo uno: `bash cloudflare/desplegar.sh level-wireless`.
Para agregar un proyecto nuevo, añade una línea a `cloudflare/proyectos.txt`.

El token necesita estos permisos:
- **Cuenta → Cloudflare Pages → Editar**
- **Cuenta → Configuración de la cuenta → Leer**
- **Recursos de la cuenta:** Incluir → Todas las cuentas

## Opción B: manual (sin token)

1. Genera los ZIP: `bash cloudflare/desplegar.sh --solo-zip`. Quedan en `cloudflare/zips/`.
2. En Cloudflare entra a **Workers y Pages → Crear → Pages → Subir recursos** (*Upload assets*).
3. Escribe el nombre del proyecto (ej. `level-wireless`), arrastra su ZIP y pulsa **Implementar sitio** (*Deploy site*).
4. Repite con cada proyecto.

Para una nueva versión de un proyecto ya creado: **Workers y Pages → el proyecto → Crear implementación** (*Create deployment*) y sube el ZIP nuevo.

> Son vistas previas estáticas: los formularios no envían datos. Los sitios definitivos van en WordPress (ver el README de cada proyecto).
