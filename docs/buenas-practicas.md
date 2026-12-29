# Buenas prácticas

## Privacidad

- Cada persona conecta **sus propias cuentas**. No se comparten contraseñas ni claves.
- Las claves de API van en [Network secrets](../config/variables.md#claves-de-api). Nunca en el repo, en un prompt ni en un chat.
- Si alguien comparte su calendario, se usan solo los datos de los candidatos que agendaron.
- Los datos de clientes y candidatos viven en Ashby, Metaview y Gmail. Nunca en este repo.
- Avisá al candidato que la llamada se graba y pedile su OK.

## Trato justo

- Se evalúa solo lo profesional, contra los requisitos del JD.
- El agente sugiere y una persona decide. Revisá siempre a quienes quedaron abajo en el ranking.
- No uses un tope máximo de años de experiencia para descartar. En California puede considerarse discriminación por edad. Evaluá lo que la persona sabe hacer.
- Hay lugares con reglas propias para el uso de IA en selección. Consultá con un abogado antes de extenderlo a todas las búsquedas.

## LinkedIn

No automatices LinkedIn. Las invitaciones y los mensajes se mandan a mano, porque un bot te puede costar la cuenta.

## Cómo sumar confianza de a poco

1. **Borrador:** el agente prepara y vos mandás.
2. **Con OK:** el agente te muestra y manda cuando le decís que sí.
3. **Solo:** manda sin preguntar, únicamente mails simples y repetidos, como los recordatorios.

## Si algo falla

| Problema | Qué revisar |
| --- | --- |
| No hay thank you ni feedback | Que Metaview haya grabado, con la cuenta correcta |
| Error de conexión con Ashby o SalesQL | Que la dirección esté permitida y la clave siga activa |
| Aparece `dry_run` y no cambia nada | Falta `--apply`: es el modo de prueba |
| Llegó un mail repetido | Que no haya dos agentes haciendo lo mismo |
| Un candidato no se mueve de etapa | Que la secuencia esté vinculada al job |
| Un conector dejó de andar | Reconectarlo en la configuración de Claude |
