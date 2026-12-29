# Checklist para empezar

## 1. Preparar

- [ ] Elegí **una** rec y avisale al equipo que la automatizás vos.
- [ ] Creá un documento privado con tus [variables](../config/variables.md).
- [ ] Conectá en Claude tus cuentas de Google Calendar, Gmail, Ashby, Metaview y Slack.
- [ ] Pedí la clave de API de Ashby y la de SalesQL, y guardalas como variables de entorno.
- [ ] Permití los dominios `api.ashbyhq.com` y `api-public.salesql.com`.
- [ ] En Ashby, creá la source "Claude" si no existe, una secuencia vinculada a la rec y un formulario de feedback con [estos campos](../plantillas/feedback.md).
- [ ] Revisá que Metaview entre a las llamadas del calendario con el que se entrevista.
- [ ] Si entrevista otra persona, pedile que te [comparta su calendario](../workflow/03-agenda.md#si-las-entrevistas-las-hace-otra-persona).

## 2. Probar sin riesgo

- [ ] Agregá esta línea al final de cada prompt:

```text
TRIAL MODE: never use --apply. Do not send, archive or change anything. Show me what you would have done.
```

- [ ] Cargá en Ashby a una compañera como candidata de prueba y pasala por los seis pasos.
- [ ] Confirmá que, al registrar su entrevista por API, **no le llegue ningún aviso** de Ashby.
- [ ] Confirmá que Credited To y Source hayan quedado bien.

## 3. Activar

- [ ] Creá una tarea programada por paso, con el horario de la [portada](../README.md#las-tareas).
- [ ] Borrá la línea de TRIAL MODE de a un paso por vez.
- [ ] Pasá al siguiente cuando el anterior haya funcionado varios días.
- [ ] Para frenar algo, pedile a Claude: "pausá esta tarea programada".
