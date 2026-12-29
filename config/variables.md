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

Van como variables de entorno donde corren las tareas. Nunca en un prompt, en un chat ni en este repo.

| Variable de entorno | De dónde sale | Permisos |
| --- | --- | --- |
| `ASHBY_API_KEY` | La crea quien administra Ashby | Escritura en Candidates, Interviews y Sourcing. Lectura en Jobs, Organization y Hiring Process |
| `SALESQL_API_KEY` | SalesQL, Settings, API Access | Hace falta un plan pago |

Las tareas también tienen que poder conectarse a `api.ashbyhq.com` y `api-public.salesql.com`. En Claude, los dominios permitidos se agregan en Settings, Capabilities.
