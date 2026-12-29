# Variables

Copiá esta tabla a un documento **privado**, completala ahí y usala para reemplazar las `{{llaves}}` de cada prompt. No completes este archivo en el repo.

## Tus datos

| Variable | Qué poner |
| --- | --- |
| `{{RECRUITER_NAME}}` | Tu nombre completo |
| `{{RECRUITER_FIRST_NAME}}` | Cómo firmás los mails |
| `{{RECRUITER_EMAIL}}` | Tu mail de trabajo |
| `{{COMPANY}}` | Tu empresa |
| `{{CALENDLY_LINK}}` | El link de Calendly de quien entrevista |
| `{{BOOKING_CALENDARS}}` | Los calendarios donde caen las entrevistas: el tuyo y los que te hayan compartido |
| `{{SLACK_SELF_DM}}` | El ID de tu chat con vos misma en Slack |
| `{{SLACK_USER_ID}}` | Tu ID de usuario en Slack |
| `{{REPO_URL}}` | El link de este repo |

## La búsqueda

| Variable | Qué poner |
| --- | --- |
| `{{JOBS_IN_SCOPE}}` | Las recs incluidas, con nombre e ID. Empezá con una sola |
| `{{DAILY_TARGET_PER_REQ}}` | Perfiles nuevos por día y por rec. Mínimo 10 |
| `{{SALESQL_DAILY_CREDITS}}` | Tope de créditos por día. Con 10 perfiles por rec, calculá unos 10 créditos por rec |
| `{{ROLE_REQUIREMENTS}}` | Los requisitos reales del rol, según el JD |
| `{{LOCATION}}` | Ubicación y modalidad |
| `{{CANDIDATE_TIME_ZONE}}` | Zona horaria por defecto de los candidatos |
| `{{EXCLUSION_LIST}}` | Dónde está la lista de personas que no hay que contactar |

## IDs de Ashby

| Variable | Cómo encontrarlo |
| --- | --- |
| `{{CREDITED_TO_USER_ID}}` | `python3 scripts/ashby.py list users` y buscá tu nombre |
| `{{CLAUDE_SOURCE_ID}}` | `python3 scripts/ashby.py list sources` y buscá "Claude". Si no existe, creala en Ashby |
| `{{NO_RESPONSE_REASON_ID}}` | `python3 scripts/ashby.py list archive-reasons` |

## Claves de API

Se guardan como **Network secrets** de un entorno de Claude. Claude puede usar la clave, pero no aparece en sus variables ni en el prompt. Nunca la pegues en un chat ni en este repo.

1. Entrá a [tus tareas programadas](https://claude.ai/code/routines) y abrí **New**, **Set up manually**.
2. En **Cloud environment**, elegí **Add cloud environment**. Ponele un nombre, por ejemplo "Recruiting API", y guardalo.
3. Volvé a abrir el entorno con el ícono de configuración, entrá a **Network secrets** y agregá estas dos claves:

| Sitio | Tipo de clave | Qué poner |
| --- | --- | --- |
| `api.ashbyhq.com` | Usuario y contraseña (Basic) | La clave como usuario y la contraseña vacía |
| `api-public.salesql.com` | Bearer | La clave como valor |

Al guardar la clave de un sitio, las tareas de ese entorno ya pueden conectarse a él. No hace falta habilitarlo aparte.

| Clave | De dónde sale | Permisos |
| --- | --- | --- |
| Ashby | Admin, Integrations, API Credentials | Lectura y escritura en Candidates, Interviews y Sourcing. Solo lectura en Jobs, Organization, Hiring Process Metadata y Feedback Form Definitions |
| SalesQL | Settings, API Access | Hace falta un plan pago |

Cada persona usa su propia clave de Ashby, así se puede dar de baja una sin frenar a las demás.
