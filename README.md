# Recruiting workflow automatizado

Desde buscar candidatos hasta cargar la scorecard, con agentes de Claude que corren solos cada hora. Todo por API, sin depender de que haya una computadora prendida.

Conecta **Ashby**, **SalesQL**, **Calendly**, **Google Calendar**, **Metaview**, **Gmail** y **Slack**.

**¿Primera vez acá?** Andá directo a la [checklist para empezar](docs/checklist.md).

## El recorrido

```mermaid
flowchart TD
    A["1. Sourcing: 10 perfiles por rec"] --> B["2. Campaña personalizada"]
    B --> C{"¿Das el OK?"}
    C -- Sí --> D["Se envía"]
    D --> E{"3 y 4. ¿Qué responde?"}
    E -- Agenda --> F["Recruiter Screen"]
    E -- Pregunta --> G["Borrador con respuestas"]
    E -- Duda --> H["Borrador para convencerlo"]
    E -- No le interesa --> I["Archivado con motivo"]
    G -- Lo aprobás --> E
    H -- Lo aprobás --> E
    F --> J["Entrevista con Metaview"]
    J --> K["5. Scorecard y thank you"]
    K --> L{"Ponés el puntaje"}
    L --> M["6. Scorecard en Ashby"]
```

## Las tareas

| Paso | Qué hace | Cuándo corre | Qué decidís vos |
| --- | --- | --- | --- |
| [1. Sourcing](workflow/01-sourcing.md) | Busca 10 perfiles o más por rec, consigue el mail en SalesQL y los carga | Cada hora, minuto 05 | |
| [2. Campañas](workflow/02-campanas.md) | Prepara y envía campañas personalizadas | Cada hora, minuto 20 | El OK para enviar |
| [3. Agenda](workflow/03-agenda.md) | Lee Calendly y el calendario, y pasa a Recruiter Screen | Cada hora, minuto 30 | |
| [4. Respuestas](workflow/04-respuestas.md) | Clasifica, deja borradores o archiva con motivo | Cada hora, minuto 40 | Qué borradores se mandan |
| [5. Post entrevista](workflow/05-post-entrevista.md) | Arma la scorecard y manda el thank you | Cada hora, minuto 50 | El puntaje |
| [6. Scorecard en Ashby](workflow/06-scorecard-en-ashby.md) | Carga la scorecard con tu puntaje | Cada hora, minuto 58 | |

Todas son tareas programadas y recurrentes, de lunes a viernes en horario laboral. Los minutos son distintos para que no se pisen.

**Extras, cuando lo anterior ya funcione:** [recordatorios de entrevista](extras/recordatorios.md), [mails a aplicantes y rechazados](extras/aplicantes-y-rechazos.md) y [archivar a quien nunca respondió](extras/archivar-sin-respuesta.md).

## Reglas de oro

1. **Atribución:** todo candidato de sourcing lleva en Credited To a la recruiter dueña y en Source, "Claude".
2. **Mails:** siempre se buscan en SalesQL. Solo personales y verificados.
3. **Campañas:** ninguna sale sin tu OK.
4. **Preguntas y dudas:** siempre quedan en borrador.
5. **Archivo:** siempre con un motivo que ya existe. Si ninguno encaja, Other con una nota.
6. **Puntaje:** lo pone una persona. El porcentaje de match es solo una sugerencia.
7. **Rechazos:** nunca se explica el motivo por mail.
8. **Una rec, una sola persona a cargo de sus agentes.** Si dos corren lo mismo, el candidato recibe todo repetido.

## Cómo armarlo

1. Completá tus [variables](config/variables.md) en un documento privado.
2. Abrí cada paso, copiá el prompt y reemplazá lo que está entre `{{llaves}}`.
3. Pedile a Claude: "Creá una tarea programada con este prompt y este horario".
4. Probá primero en modo TRIAL, como explica la [checklist](docs/checklist.md).

## Qué hay en el repo

| Carpeta | Contenido |
| --- | --- |
| `workflow/` | Los seis pasos, en orden |
| `extras/` | Tres agentes opcionales |
| `scripts/` | La conexión con las API de Ashby y SalesQL |
| `plantillas/` | [Mails](plantillas/mails.md), [scorecard para el cliente](plantillas/scorecard.md) y [formulario de feedback](plantillas/feedback.md) |
| `docs/` | [Checklist](docs/checklist.md) y [buenas prácticas](docs/buenas-practicas.md) |
| `tests/` | Pruebas de los scripts, sin conexión |

Los scripts solo muestran lo que harían hasta que se les agrega `--apply`.

## Este repo es público

No subas nombres de clientes ni de candidatos, CVs, transcripciones, salarios, mails, teléfonos, links privados, IDs, claves ni contraseñas.
