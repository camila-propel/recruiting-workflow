# Recruiting workflow automatizado

Plantilla para armar un proceso de recruiting con agentes de IA que hacen lo repetitivo. Las decisiones las sigue tomando una persona.

Conecta **Ashby** (ATS), **Calendly**, **Google Calendar**, **Metaview** (transcripciones), **Gmail** y **Slack** con **Claude**, usando tareas programadas.

## El recorrido de un candidato

| Paso | Qué pasa | Quién lo hace |
| --- | --- | --- |
| 1. Sourcing | Busca candidatos, los puntúa y prepara campañas personalizadas | [Agente 01](agentes/01-sourcing.md), sale con tu OK |
| 2. Respuestas | Clasifica cada respuesta y contesta o deja un borrador | [Agente 02](agentes/02-respuestas.md) |
| 3. Agenda | Copia a Ashby lo que se reservó por Calendly | [Agente 03](agentes/03-calendly-a-ashby.md) |
| 4. Recordatorios | Avisa al candidato el mismo día de la entrevista | [Agente 04](agentes/04-recordatorios.md) |
| 5. Entrevista | La hacés vos, con Metaview grabando | Vos |
| 6. Después de la entrevista | Thank you, feedback y sugerencia de avanzar o no | [Agente 05](agentes/05-post-entrevista.md) |
| 7. Decisión | Ponés el puntaje | Vos |
| 8. Carga | Pasa el feedback al formulario de Ashby | [Agente 06](agentes/06-feedback-en-ashby.md) |
| 9. Cierre | Mails a quienes aplican y a los rechazados | [Agente 07](agentes/07-aplicantes-y-rechazos.md) |
| 10. Limpieza | Archiva a quien nunca respondió | [Agente 08](agentes/08-archivar-sin-respuesta.md) |

## Qué necesitás

- Una cuenta de Claude que permita tareas programadas y conectores.
- Los conectores de Ashby, Google Calendar, Gmail, Metaview y Slack, cada uno con **tu propia cuenta**.
- La extensión Claude in Chrome, para los agentes 01, 03 y 06. Tu computadora tiene que estar prendida y con Chrome abierto cuando corren.

## Cómo armarlo

1. Completá tus datos siguiendo [config/variables.md](config/variables.md). Guardalos en un documento privado, nunca en este repo.
2. Abrí el archivo del agente y copiá el bloque del prompt.
3. Reemplazá todo lo que está entre `{{llaves dobles}}` con tus datos.
4. Pegalo en Claude y pedile: "Creá una tarea programada con este prompt y este horario".
5. Probalo primero en **una sola búsqueda** y en modo borrador. Mirá los resultados varios días.
6. Cuando confíes en lo que hace, dale permiso para enviar solo.

**Orden recomendado:** 04, 03, 05, 06, 07, 02, 08 y 01. Empezás por lo más simple y dejás el sourcing para el final.

## Reglas de oro

1. Lo repetitivo va solo. Las campañas, los puntajes y todo lo que va al cliente pasan por una persona.
2. Un porcentaje de match nunca es una decisión.
3. A un rechazado nunca se le explica el motivo por mail.
4. Cada recruiter manda desde su propia casilla.
5. Antes de cada envío, el agente revisa que no se haya mandado ya.
6. Si el agente no está seguro, no manda: deja un borrador y avisa.

Más detalle en [docs/buenas-practicas.md](docs/buenas-practicas.md).

## Plantillas

- [Mails](plantillas/mails.md)
- [Scorecard para el cliente](plantillas/scorecard.md)
- [Feedback de entrevista](plantillas/feedback.md)

## Este repo es público

No subas nombres de clientes ni de candidatos, CVs, transcripciones, salarios, mails, teléfonos, links privados, IDs ni contraseñas.
