# Desarrollo de una API REST en el dominio de gestión de préstamos

Estás trabajando en una plataforma de gestión de préstamos donde los usuarios pueden solicitar préstamos y los administradores pueden aprobar o rechazar estas solicitudes. La plataforma debe manejar múltiples solicitudes simultáneas y garantizar la integridad de los datos. Tu tarea es desarrollar una API REST que permita a los usuarios enviar solicitudes de préstamo y a los administradores gestionar estas solicitudes. La API debe validar las solicitudes, persistir los datos y manejar errores de forma idónea.

## Informacion General

| Campo | Valor |
|-------|-------|
| **Tema** | Python FastAPI |
| **Nivel** | junior-l1 |
| **Tipo** | practical |
| **Tiempo estimado** | 8 horas |

## Fases del Reto

### Fase 0: Configuración del Proyecto

**Objetivo:** Obtener el proyecto base funcional enviando el Código Base a un asistente de IA, que lo analizará, corregirá errores y generará un ZIP listo para usar.

**Tiempo estimado:** 15-30 minutos

**Instrucciones:**

- Asegúrate de tener instalado para ejecutar el proyecto: Un IDE o editor de código.
- Copia todo el contenido del campo **Código Base** de este reto — incluyendo el texto de instrucciones que aparece al inicio.
- Abre un asistente de IA (Claude en claude.ai, ChatGPT o Gemini — se recomienda Claude), pega el contenido copiado en el chat y envíalo.
- El asistente analizará los archivos, corregirá errores y generará un archivo ZIP descargable. Descárgalo y extráelo en la carpeta donde quieras trabajar.
- Verifica que el proyecto arranca sin errores.

**Entregable:** El proyecto compila/arranca sin errores.

<details>
<summary>Pistas de conocimiento</summary>

- Copia el Código Base completo incluyendo el texto de instrucciones al inicio — esas instrucciones le indican al asistente exactamente qué hacer con los archivos.
- Si el asistente no genera el ZIP automáticamente al terminar el análisis, escríbele: "genera el ZIP ahora".
- Si el proyecto tiene errores al arrancar, comparte el mensaje de error con el mismo asistente para que lo corrija.

</details>

### Fase 1: Creación de la estructura básica de la API

**Objetivo:** Configurar y desplegar una API REST básica que acepte solicitudes de préstamo.

**Tiempo estimado:** 2 horas

**Instrucciones:**

- Diseña la estructura de la API para aceptar solicitudes de préstamo con los campos: monto, plazo y tipo de préstamo.
- Implementa la validación básica de los campos de la solicitud.
- Persiste las solicitudes válidas en una base de datos simulada.

**Entregable:** API REST básica con endpoints para enviar solicitudes de préstamo y persistirlas.

<details>
<summary>Pistas de conocimiento</summary>

- Considera los tipos de datos adecuados para cada campo de la solicitud.
- Piensa en cómo manejarías una solicitud con campos faltantes o incorrectos.

</details>

### Fase 2: Implementación de la gestión de solicitudes por parte de los administradores

**Objetivo:** Extender la API para permitir a los administradores aprobar o rechazar solicitudes de préstamo.

**Tiempo estimado:** 3 horas

**Instrucciones:**

- Agrega endpoints para que los administradores puedan aprobar o rechazar solicitudes.
- Implementa la lógica para actualizar el estado de las solicitudes en la base de datos.
- Asegura que la API maneje correctamente los errores durante la actualización del estado de las solicitudes.

**Entregable:** API extendida con endpoints para aprobar o rechazar solicitudes de préstamo y actualizar su estado.

<details>
<summary>Pistas de conocimiento</summary>

- Considera cómo garantizarías la consistencia de los datos durante la actualización del estado de las solicitudes.
- Piensa en posibles errores que podrían ocurrir y cómo los manejarías.

</details>

### Fase 3: Optimización y manejo de errores

**Objetivo:** Optimizar la API y mejorar el manejo de errores para garantizar una experiencia de usuario fluida.

**Tiempo estimado:** 3 horas

**Instrucciones:**

- Optimiza la API para manejar un mayor número de solicitudes simultáneas.
- Implementa un sistema de logging para registrar las acciones realizadas en la API.
- Mejora el manejo de errores para proporcionar mensajes de error claros y útiles a los usuarios.

**Entregable:** API optimizada con logging y manejo de errores mejorado.

<details>
<summary>Pistas de conocimiento</summary>

- Considera técnicas de optimización como el uso de caché o la paralelización de tareas.
- Piensa en cómo podrías categorizar los errores para proporcionar información más específica a los usuarios.

</details>

## Dimensiones Evaluadas

- **queEs**: ¿Qué es una API REST y cuáles son sus componentes principales?
- **paraQueSirve**: ¿Para qué sirve la validación de datos en una API REST?
- **comoSeUsa**: ¿Cómo se usa un sistema de logging para mejorar la trazabilidad de una API?
- **erroresComunes**: ¿Cuáles son los errores comunes que pueden ocurrir al gestionar solicitudes en una API y cómo se pueden manejar?
- **queDecisionesImplica**: ¿Qué decisiones implica la optimización de una API para manejar un mayor número de solicitudes simultáneas?

## Criterios de Evaluacion

- Implementación de una API REST básica que acepte y persista solicitudes de préstamo.
- Extensión de la API para permitir la gestión de solicitudes por parte de los administradores.
- Optimización de la API y mejora del manejo de errores.

---

*Reto generado automaticamente por Challenge Generator - Pragma*
