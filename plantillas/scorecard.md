# Scorecard para el cliente

Un PDF de 2 páginas por candidato. Lo revisa una persona antes de que salga.

## Estructura

1. **Encabezado:** nombre, rol y tu logo.
2. **Datos clave:** rol actual, ubicación, formación, presencialidad, disponibilidad, compensación y LinkedIn.
3. **Nuestra recomendación:** 3 o 4 líneas, con lo mejor primero y lo que haya que acordar.
4. **Overview:** su recorrido en 2 o 3 oraciones.
5. **Assessment:** puntaje de 1 a 10 por área, con una razón corta en cada una, y el promedio.
6. **Career path:** los hitos, en 2 o 3 párrafos.
7. **Strengths:** 3 o 4 fortalezas, cada una con una prueba concreta.
8. **Why this role:** qué lo motiva.
9. **Suggested questions:** 3 preguntas para la primera charla del cliente.

## Áreas sugeridas

Conocimiento de la industria, construcción de negocio, partnerships, perfil emprendedor, experiencia con IA, comunicación, logística y encaje con el rol. Cambialas según el JD.

## Reglas

- Cada número y cada dato tienen que salir de la entrevista o del CV.
- El promedio tiene que coincidir con el orden en que recomendás a los candidatos.
- Lo que el cliente necesita para decidir se dice, con buen tono. No se esconde.
- Afuera: edad, familia, salud, nacionalidad, información confidencial de otras empresas y su sueldo actual.

## Prompt

```text
Using this transcript and resume, write a client scorecard with the structure above. Lead with strengths and prove each one with a concrete fact. Score each area from 1 to 10 with a one-line reason and calculate the average in code. Never invent: if something is missing, list it for me instead of writing it in the scorecard. Then review it as if you were the client and tell me any red flag, wrong number or confidential detail before I send it.
```
