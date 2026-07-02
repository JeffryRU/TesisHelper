

---
[← Referencias bibliográficas](../chapters/15_referencias-bibliográficas.md) | [INDEX](../INDEX.md)
---

# Anexos

## **Anexo 1.** Instrumentos de recolección de datos.

## **I-1: Cuestionario SUS - System Usability Scale**

Descripción: Instrumento universal para medir la usabilidad percibida del OVA de ML por los estudiantes.

Propósito: Evaluar la usabilidad percibida del OVA de Machine Learning por los estudiantes usuarios finales, midiendo la dimensión de Usabilidad conforme a ISO/IEC 25010.

Fuente del instrumento:

- Brooke, J. (1996). SUS: A quick and dirty usability scale.

- En P.W. Jordan et al. (Eds.), Usability Evaluation in Industry (pp. 189-194).

- Taylor & Francis. Los 10 ítems son la escala original sin modificación de contenido; únicamente se sustituye \'\[sistema\]\' por \'el OVA de Machine Learning\', práctica estándar en toda la literatura citada.

  ------------------------------------------------------------------------------------------------------ ---------------------------------------------------------
  Evaluador (usuario final): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Fecha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

  OVA evaluado (nombre/código): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Ciclo/Sección: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ------------------------------------------------------------------------------------------------------ ---------------------------------------------------------

**Instrucciones: Marque con X el número que mejor refleje su acuerdo (1 = Totalmente en desacuerdo → 5 = Totalmente de acuerdo).**

| N° | Ítem | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **1** | Creo que me gustaría usar este OVA de ML con frecuencia. | | | | | |
| **2** | Encontré que el OVA es innecesariamente complejo. | | | | | |
| **3** | Consideré que el OVA es fácil de usar. | | | | | |
| **4** | Creo que necesitaría el apoyo de una persona con conocimientos técnicos para poder usar este OVA. | | | | | |
| **5** | Las diversas funciones del OVA estaban bien integradas entre sí. | | | | | |
| **6** | Consideré que había demasiada inconsistencia en el OVA. | | | | | |
| **7** | La mayoría de personas aprendería a usar este OVA con rapidez. | | | | | |
| **8** | Encontré que el OVA es muy complicado de usar. | | | | | |
| **9** | Me sentí muy seguro/a al usar el OVA. | | | | | |
| **10** | Necesité aprender muchas cosas antes de usar el OVA correctamente. | | | | | |


**Fórmula:**

- **Ítems impares (1,3,5,7,9) = valor − 1**

- **Ítems pares (2,4,6,8,10) = 5 − valor**

- **Puntaje SUS = Σ × 2.5**

  ------------------------------------
               **Rango**

                \> 80.3

               68 -- 80.3

               51 -- 67.9

                 \< 51
  ------------------------------------

##  

## **I-2: Guía de Evaluación Heurística de Nielsen**

Descripción: Instrumento universal de inspección experta de usabilidad. Aplicado por un evaluador experto en UX/UI ajeno al equipo de desarrollo de la aplicación orquestadora, para preservar la independencia del juicio heurístico. Las 10 heurísticas y la escala de severidad 0-4 son exactamente las de Nielsen (1994), sin modificación.

Propósito: Identificar y cuantificar fallos de diseño en la interacción hombre-máquina del OVA, aplicada por un evaluador experto en usabilidad/UX-UI independiente del equipo desarrollador, a fin de garantizar la objetividad del juicio heurístico.

Fuente del instrumento:

- Nielsen, J. (1994). Heuristic evaluation. En J. Nielsen & R.L. Mack (Eds.), Usability Inspection Methods (pp. 25-62). John Wiley & Sons. Aplicación en plataformas e-learning de ingeniería en universidad pública de Trujillo: Apaza Chavez & Agreda Gamboa (2024). Revista Ciencia y Tecnología, 20(1), 11-22. DOI: 10.17268/rev.cyt.2024.01.01 (V de Aiken Ak=0.96-0.98).

  ----------------------------------------------------------------------------------------------------------- -------------------------------------------------
  Evaluador (experto UX/UI externo): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Fecha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

  OVA evaluado: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_                        Plataforma: Canvas LMS --- UPAO:
  ----------------------------------------------------------------------------------------------------------- -------------------------------------------------

## 

## **Escala de severidad de Nielsen:**

+-----------------------------------------------+
| ## **Valor**                                  |
+-----------------------------------------------+
| ## 0                                          |
+-----------------------------------------------+
| ## 1                                          |
+-----------------------------------------------+
| ## 2                                          |
+-----------------------------------------------+
| ## 3                                          |
+-----------------------------------------------+
| ## **4**                                      |
+-----------------------------------------------+

## 

Instrucciones: Para cada heurística, inspeccione el OVA e identifique los problemas de usabilidad. Asigne el valor de severidad 0-4 según la escala y describa brevemente cada problema detectado.

+-------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H1: Visibilidad del estado del sistema**                                                                                                               | ## **Severidad (0-4)** |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## El sistema siempre debe mantener informados a los usuarios sobre lo que está ocurriendo, a través de retroalimentación apropiada en un tiempo razonable. | ##                     |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                                |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H2: Coincidencia con el mundo real**                                                                                                            | ## **Severidad (0-4)** |
+------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## El sistema debe hablar el idioma del usuario, con palabras, frases y conceptos familiares al usuario, en lugar de términos orientados al sistema. |                        |
+------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                         |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+-------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H3: Control y libertad del usuario**                                                                                                       | ## **Severidad (0-4)** |
+-------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Los usuarios eligen funciones del sistema por error y necesitan una salida de emergencia claramente marcada para dejar el estado no deseado. |                        |
+-------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H4: Consistencia y estándares**                                                                                                                                       | ## **Severidad (0-4)** |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Los usuarios no deben tener que preguntarse si diferentes palabras, situaciones o acciones significan la misma cosa. Se deben seguir las convenciones de la plataforma. |                        |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                                               |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+-------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H5: Prevención de errores**                                                                                  | ## **Severidad (0-4)** |
+-------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Mejor que buenos mensajes de error es un diseño cuidadoso que prevenga que ocurra un problema en primer lugar. |                        |
+-------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                      |
+--------------------------------------------------------------------------------------------------------------------------------------------+

+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H6: Reconocimiento en lugar de recuerdo**                                                                                                                                      | ## **Severidad (0-4)** |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Minimizar la carga de memoria del usuario haciendo visibles los objetos, acciones y opciones. El usuario no debe tener que recordar información de una parte a otra del diálogo. |                        |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                                                        |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H7: Flexibilidad y eficiencia de uso**                                                                                                                                         | ## **Severidad (0-4)** |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Los aceleradores pueden aumentar la velocidad de interacción para el usuario experto de modo que el sistema pueda atender tanto a usuarios sin experiencia como con experiencia. |                        |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                                                        |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H8: Diseño estético y minimalista**                                                                                                                                                    | ## **Severidad (0-4)** |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Los diálogos no deben contener información irrelevante o raramente necesaria. Cada unidad extra de información compite con la información relevante y disminuye su visibilidad relativa. |                        |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                                                                |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

## 

+---------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H9: Ayuda a reconocer, diagnosticar y recuperarse de errores**                                                                               | ## **Severidad (0-4)** |
+---------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Los mensajes de error deben expresarse en lenguaje claro (sin códigos), indicar con precisión el problema y sugerir una solución constructiva. |                        |
+---------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                      |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

## 

+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **H10: Ayuda y documentación**                                                                                                                                                 | ## **Severidad (0-4)** |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## Aunque es mejor si el sistema puede usarse sin documentación, puede ser necesario proveer ayuda. Dicha información debe ser fácil de buscar, enfocada en la tarea del usuario. |                        |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------+
| ## **Observaciones:**                                                                                                                                                                                      |
+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

## 

+-----------------------------------------------+
| ## **RESUMEN**                                |
+-----------------------------------------------+
| ## Total problemas detectados: \_\_\_\_\_\_\_ |
+-----------------------------------------------+
| ## Problemas críticos ( = 4): \_\_\_\_\_\_\_  |
+-----------------------------------------------+

##  

## **I-3: Instrumento de Adecuación Funcional de Recursos Generados - (adaptado de ISO/IEC 25010 Functional Suitability, Black et al. 2025 --- LOEI, y Ruano et al. 2023**

Descripción: Verifica la adecuación funcional de los recursos HTML5/SCORM generados por la aplicación orquestadora en tres componentes: completitud estructural, corrección/fidelidad del contenido pedagógico y lógica de interacción. Este instrumento se adapta a la naturaleza real del sistema: recursos didácticos interactivos (cómics, simuladores, podcasts, escape rooms, mapas mentales, entre otros) que explican conceptos de Machine Learning mediante analogías y narrativas bajo el modelo 5E.

Propósito: Evaluar la calidad técnica y de contenido de los recursos generados, distinguiendo entre verificación estructural automatizable (bajo riesgo de sesgo, auditable por los investigadores) y verificación de fidelidad conceptual (alto riesgo de sesgo, que requiere un evaluador externo con dominio de Machine Learning).

Fuente del instrumento:

- ISO/IEC 25010:2011 --- Functional Suitability sub-characteristics (estructura general FC / FCR / FA).

- Black, A., Francia, G.A., & El-Sheikh, E.M. (2025). Towards the Generation of Learning Objects with Generative Artificial Intelligence. Communications in Computer and Information Science, 2251 CCIS, 343-355 \[Learning Object Evaluation Instrument --- LOEI; ya citado en el marco teórico de la tesis\].

- Ruano, I., Estévez, E., Gámez, J., & Gómez, J. (2023). Standards for the Integration of Online Laboratories With Learning Management Systems. IEEE Access, 11, 125267-125290 \[criterios SCORM aplicados a FC\].

- Especificación técnica del sistema GenOVA (Anexo 6, módulo de validación html_validator.py).

  --------------------------------------------------------------------------- ----------------------------------------------------
  Auditor: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Fecha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

  Algoritmo (Tema) ML del OVA: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_         OVA auditado: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  --------------------------------------------------------------------------- ----------------------------------------------------

+:---------------:+:-------------------------------------------------------------------------------------------------------------------------------------------------------------+:---------------------------------:+:---------------------------------------------:+:---------------:+
| **ID**          | **Criterio de verificación**                                                                                                                                 | **Aplicado por**                  | **Fuente**                                    | **Resultado**   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| **FC - Completitud Estructural (bajo riesgo de sesgo, auto-auditoría)**                                                                                                                                                                                                              |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FC1***       | *El recurso renderiza completamente sin errores de consola y cumple estructura HTML5 válida (DOCTYPE, etiquetas balanceadas).*                               | *Investigadores*                  | *html_validator.py (Anexo 6)*                 | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FC2***       | *El recurso dispara correctamente los callbacks SCORM requeridos para su tipo (inicialización, finalización, registro de estado de lección).*                | *Investigadores*                  | *Ruano et al. (2023), Tabla III*              | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FC3***       | *Todos los elementos multimedia referenciados (imágenes, audio, video) cargan sin enlaces rotos y el recurso no depende de CDNs externos no autorizados.*    | *Investigadores*                  | *html_validator.py (Anexo 6)*                 | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| **FCR - Corrección de Contenido (alto riesgo de sesgo, evaluador externo)**                                                                                                                                                                                                          |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FCR1***      | La analogía, guion narrativo o mecánica del recurso representa correctamente el concepto de Machine Learning que pretende enseñar, sin errores conceptuales. | Evaluador externo (docente de ML) | **Black et al. (2025) - LOEI**                | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FCR2***      | El contenido está libre de alucinaciones algorítmicas verificables (afirmaciones falsas, fórmulas o terminología técnica incorrecta).                        | Evaluador externo (docente de ML) | **Black et al. (2025) - LOEI**                | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FCR3***      | El nivel de profundidad del contenido es apropiado para el nivel educativo y la fase del modelo 5E declarados.                                               | Evaluador externo (docente de ML) | **Black et al. (2025) - LOEI**                | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| **FA - Lógica de Interacción (riesgo bajo-medio, caja negra)**                                                                                                                                                                                                                       |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FA1***       | La lógica de "respuesta correcta" definida en la configuración del recurso se refleja fielmente en el feedback mostrado al usuario.                          | Investigadores (caja negra)       | **Especificación funcional GenOVA (Anexo 6)** | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FA2***       | Los elementos interactivos (simuladores, sliders, drag&drop, quizzes) responden según el comportamiento y tiempo especificados en su diseño.                 | Investigadores (caja negra)       | **Especificación funcional GenOVA (Anexo 6)** | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+
| ***FA3***       | La navegación entre recursos/fases del modelo 5E es coherente, sin bloqueos funcionales.                                                                     | Investigadores (caja negra)       | **Especificación funcional GenOVA (Anexo 6)** | (1: Cumple /    |
|                 |                                                                                                                                                              |                                   |                                               |                 |
|                 |                                                                                                                                                              |                                   |                                               | 0: No Cumple)   |
+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------------------+-----------------------------------------------+-----------------+

  ------------------------------------------- --------------------------------
  **CRITERIOS CUMPLIDOS: \_\_\_\_\_\_ / 9**   **PORCENTAJE: \_\_\_\_\_\_ %**
  ------------------------------------------- --------------------------------

  ------------------- ---------------- ---------------------------------- ----------------------------------
   **Puntaje Total**   **Porcentaje**   **Nivel Functional Suitability**   **Relación con hipótesis (H1b)**
          9-9               100%                   **Plena**               **Cumple H1b (Ko & Kang, 2025)**
         7-8/9            78%-89%                     Alta                  Aceptable con mejoras menores
         5-6/9            56%-67%                   Parcial                 Requiere corrección del código
        \< 5/9             \< 56%               **Insuficiente**                  **No cumple H1b**
  ------------------- ---------------- ---------------------------------- ----------------------------------

  ---------------------------------------------------------------------------------------
  **Observaciones generales del auditor:**
  Firma: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ---------------------------------------------------------------------------------------

##  

## **I-4: Checklist de Interoperabilidad SCORM / Canvas LMS**

Descripción: Verifica el cumplimiento técnico del paquete SCORM y su integración funcional con Canvas LMS - UPAO. Criterios derivados directamente de Ruano et al. (2023). Aplicada por los investigadores.

Propósito: Verificar el cumplimiento técnico del empaquetado SCORM y la integración funcional con Canvas LMS-UPAO, mediante verificación dicotómica (Cumple / No Cumple) aplicada por los investigadores.

Fuente del instrumento:

- Ruano, I., Estevez, E., Gamez, J. & Gomez, J. (2023). Standards for the Integration of Online Laboratories With Learning Management Systems. IEEE Access, 11, 125267-125290. DOI: 10.1109/ACCESS.2023.3330666. Validación de integración Canvas LMS via LTI+API: Mzwri & Turcsanyi-Szabo (2025). Education Sciences, 15(2), 199. DOI: 10.3390/educsci15020199.

  ----------------------------------------------------------- -----------------------------------------------------------------------------------
  Auditor: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Fecha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  OVA evaluado: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_          Versión SCORM:
  Plataforma LMS: Canvas LMS - UPAO                           Navegador de prueba: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ----------------------------------------------------------- -----------------------------------------------------------------------------------

Instrucciones: Para cada criterio de verificación, marque con X en la columna correspondiente. En caso de No Cumple, registre observaciones.

+:------------------:+-----------------------------------------------------------------------------------------------------------------------------+:------------------:+:------------------:+
| **ID**             | **CAT-1: Estructura del paquete**                                                                                           | **Cumple**         | **No Cumple**      |
+--------------------+-----------------------------------------------------------------------------------------------------------------------------+--------------------+--------------------+
| S01                | El OVA está empaquetado como archivo .zip conforme a SCORM 1.2 o SCORM 2004.                                                | ☐                  | ☐                  |
+--------------------+-----------------------------------------------------------------------------------------------------------------------------+--------------------+--------------------+
| S02                | El archivo imsmanifest.xml se encuentra en el directorio raíz del paquete .zip.                                             | ☐                  | ☐                  |
+--------------------+-----------------------------------------------------------------------------------------------------------------------------+--------------------+--------------------+
| S03                | El imsmanifest.xml declara correctamente los elementos \<organizations\>, \<resources\> y al menos un \<ítem\> de tipo SCO. | ☐                  | ☐                  |
+--------------------+-----------------------------------------------------------------------------------------------------------------------------+--------------------+--------------------+
| S04                | Todos los archivos referenciados en imsmanifest.xml existen físicamente dentro del paquete .zip.                            | ☐                  | ☐                  |
+--------------------+-----------------------------------------------------------------------------------------------------------------------------+--------------------+--------------------+
| Fuente: Ruano et al. (2023), Sec. III - SCORM packaging requirements.                                                                                                                      |
|                                                                                                                                                                                            |
| DOI: 10.1109/ACCESS.2023.3330666                                                                                                                                                           |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+:-----------------:+---------------------------------------------------------------------------------------------------+:-----------------:+:-----------------:+
| **ID**            | **CAT-2: Comunicación SCORM API con el LMS**                                                      | **Cumple**        | **No Cumple**     |
+-------------------+---------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S05               | El OVA invoca LMSInitialize() / Initialize() correctamente al cargarse en Canvas LMS.             | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S06               | El OVA invoca LMSFinish() / Terminate() correctamente al cerrarse o completarse.                  | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S07               | La consola del navegador no registra errores de comunicación SCORM API durante la sesión del OVA. | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S08               | El OVA maneja el caso de SCORM API no disponible sin bloquear al usuario (graceful degradation).  | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------+-------------------+-------------------+
| Fuente: Ruano et al. (2023), Tabla III --- SCORM API required calls.                                                                                          |
|                                                                                                                                                               |
| DOI: 10.1109/ACCESS.2023.3330666                                                                                                                              |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------+

+:----------------------:+------------------------------------------------------------------------------------------------------------------+:----------------------:+:----------------------:+
| **ID**                 | **CAT-3: Variables de seguimiento y trazabilidad**                                                               | **Cumple**             | **No Cumple**          |
+------------------------+------------------------------------------------------------------------------------------------------------------+------------------------+------------------------+
| S09                    | El OVA registra el estado de completitud: cmi.core.lesson_status = \'passed\' o \'completed\'.                   | ☐                      | ☐                      |
+------------------------+------------------------------------------------------------------------------------------------------------------+------------------------+------------------------+
| S10                    | El OVA registra la puntuación obtenida: cmi.core.score.raw en rango \[0-100\].                                   | ☐                      | ☐                      |
+------------------------+------------------------------------------------------------------------------------------------------------------+------------------------+------------------------+
| S11                    | El OVA registra el tiempo de sesión: cmi.core.session_time en formato HH:MM:SS.                                  | ☐                      | ☐                      |
+------------------------+------------------------------------------------------------------------------------------------------------------+------------------------+------------------------+
| S12                    | Los datos de progreso persisten entre sesiones: al reabrir el OVA el estudiante retoma desde su última posición. | ☐                      | ☐                      |
+------------------------+------------------------------------------------------------------------------------------------------------------+------------------------+------------------------+
| Fuente: Ruano et al. (2023), Sec. IV-B - tracking variables for LMS compliance.                                                                                                             |
|                                                                                                                                                                                             |
| DOI: 10.1109/ACCESS.2023.3330666                                                                                                                                                            |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+:-----------------:+---------------------------------------------------------------------------------------------------------+:-----------------:+:-----------------:+
| **ID**            | **CAT-4: Integración Funcional con Canvas LMS (UPAO)**                                                  | **Cumple**        | **No Cumple**     |
+-------------------+---------------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S13               | El paquete SCORM se importa en Canvas LMS sin errores de validación.                                    | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S14               | El OVA se visualiza y ejecuta correctamente en Canvas LMS (sin pantalla en blanco ni errores de carga). | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S15               | El estado de completitud se refleja correctamente en el gradebook de Canvas.                            | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------------+-------------------+-------------------+
| S16               | La puntuación (score) del OVA es visible en el gradebook de Canvas tras la sesión del estudiante.       | ☐                 | ☐                 |
+-------------------+---------------------------------------------------------------------------------------------------------+-------------------+-------------------+
| Fuente: Ruano et al. (2023), Sec. V - LMS integration testing.                                                                                                      |
|                                                                                                                                                                     |
| Mzwri & Turcsanyi-Szabo (2025), Fig. 1-2 - Canvas LTI/API.                                                                                                          |
|                                                                                                                                                                     |
| DOI: 10.3390/educsci15020199                                                                                                                                        |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+

  -------------------------------------------- --------------------------------
  **CRITERIOS CUMPLIDOS: \_\_\_\_\_\_ / 16**   **PORCENTAJE: \_\_\_\_\_\_ %**
  -------------------------------------------- --------------------------------

  -------------------------------
      **Criterios Cumplidos**

               16/16

             13-15/16

             10-12/16

             \< 10/16
  -------------------------------

  ---------------------------------------------------------------------------------------
  **Observaciones generales del auditor:**
  Firma: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ---------------------------------------------------------------------------------------

## **I-5: Cuestionario TAM --- Modelo de Aceptación Tecnológica**

Descripción: 15 ítems en 3 constructos para medir la aceptación tecnológica del OVA por estudiantes. Complementa al SUS con la dimensión de percepción de utilidad y facilidad de uso.

Propósito: Medir la Utilidad Percibida (UP), la Facilidad de Uso Percibida (FUP) y la Intención de Uso (IU) del OVA de Machine Learning por parte de los estudiantes usuarios finales, como complemento al SUS en la dimensión de Usabilidad.

Fuentes del instrumento:

- UP y FUP (12 items): Davis, F.D. (1989). Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology. MIS Quarterly, 13(3), 319-340. DOI: 10.2307/249008.

- Ítems originales sin modificación de contenido. IU (3 items): Bai & Wang (2025), items LO1-LO3 validados (Cronbach alfa=0.888, AVE=0.723). DOI: 10.1038/s41598-025-08697-6.

- Aplicación en contexto IAG+Canvas LMS: Mzwri & Turcsanyi-Szabo (2025). DOI: 10.3390/educsci15020199.

  ------------------------------------------------------------------------------------- ---------------------------------------------
  Evaluador (usuario final): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Fecha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  OVA evaluado (nombre/código): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_            Ciclo/Sección: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ------------------------------------------------------------------------------------- ---------------------------------------------

Instrucciones: Para cada enunciado, marque con X el número que mejor refleje su percepción, en una escala del 1 al 5:

1 = Totalmente en desacuerdo ; 2 = En desacuerdo ; 3 = Neutro ; 4 = De acuerdo ; 5 = Totalmente de acuerdo

| N° | Constructo | Ítem | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|
| **1** | UP | Usar el OVA de Machine Learning me permitirá completar las tareas del curso más rápidamente. | | | | | |
| **2** | UP | Usar el OVA mejoraría mi desempeño en el aprendizaje de Machine Learning. | | | | | |
| **3** | UP | Usar el OVA en el curso incrementa mi productividad. | | | | | |
| **4** | UP | Usar el OVA potenciaría mi efectividad en las actividades de Machine Learning en la UPAO. | | | | | |
| **5** | UP | El OVA facilita el desarrollo de las actividades del curso de Machine Learning. | | | | | |
| **6** | UP | En general, el OVA sería útil para el aprendizaje de Machine Learning. | | | | | |
| **7** | FUP | Aprender a usar el OVA de Machine Learning sería fácil para mí. | | | | | |
| **8** | FUP | Me resulta fácil lograr que el OVA haga lo que necesito. | | | | | |
| **9** | FUP | Mi interacción con el OVA sería clara y comprensible. | | | | | |
| **10** | FUP | El OVA sería flexible para interactuar con él. | | | | | |
| **11** | FUP | Sería fácil para mí volverme hábil en el uso del OVA. | | | | | |
| **12** | FUP | En general, el OVA de Machine Learning sería fácil de usar. | | | | | |
| **13** | IU | Usar el OVA de ML ha mejorado mi aprendizaje en el curso. | | | | | |
| **14** | IU | El OVA me apoya para continuar aprendiendo Machine Learning. | | | | | |
| **15** | IU | El OVA me apoya para aprender más contenidos del curso. | | | | | |

*Nota de fuentes bibliográficas de los constructos:*
- **Constructos UP (ítems 1-6) y FUP (ítems 7-12):** Adaptados de Davis (1989) (*Perceived Usefulness and Perceived Ease of Use*, DOI: 10.2307/249008), adaptando únicamente '[sistema]' por 'el OVA de ML', práctica validada por Mzwri & Turcsányi-Szabó (2025) (DOI: 10.3390/educsci15020199).
- **Constructo IU (ítems 13-15):** Adaptado de los ítems de resultados de aprendizaje (LO1-LO3) validados por Bai & Wang (2025) (DOI: 10.1038/s41598-025-08697-6).

## 

## **Cálculo de puntuaciones por constructo:**

Para cada constructo:

Media = Suma de puntajes de los ítems del constructo ÷ Número de ítems del constructo.

Umbral de aceptación: Media ≥ 3.5 en cada constructo (Davis, 1989).

  ---------------------------------------- ------------- -------------------- ------------------------- -------------------------------------
  **Leyenda de Constructos**                 **Items**    **Media obtenida**   **Umbral Davis (1989)**  **Interpretación**
  **UP --- Utilidad Percibida**              UP1 - UP6      \_\_\_\_\_ / 5             \>= 3.5          Alta utilidad percibida del OVA
  **FUP --- Facilidad de Uso Percibida**    FUP1 - FUP6     \_\_\_\_\_ / 5             \>= 3.5          OVA percibido como fácil de usar
  **IU --- Intención de Uso**                IU1 - IU3      \_\_\_\_\_ / 5             \>= 3.5          Aceptación tecnológica confirmada
  **MEDIA GLOBAL TAM**                      **1 - 15**    **\_\_\_\_\_ / 5**         **\>= 3.5**        **Cumple umbral H1a (Davis, 1989)**
  ---------------------------------------- ------------- -------------------- ------------------------- -------------------------------------

  ---------------------------------------------------------------------------------------------------
  **Observaciones generales del evaluador:**
  Firma del auditor: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ---------------------------------------------------------------------------------------------------

##  

## **Anexo 2.** Evidencias de la ejecución de la investigación.

Este anexo documenta las evidencias físicas y digitales recolectadas durante las fases de desarrollo e implementación (Fases 2 y 3) y la evaluación técnica (Fase 4) de la investigación. Cada evidencia debe ser adjuntada como archivo digital (PDF, imagen o enlace) referenciado en la columna \'Referencia\'.

  ---------------------------------------------------------------------------------------- ------------------------------------------
  Investigadores: Carranza Jacinto, J.D. / Romero Uriol, J.A.                              Asesor: Cueva Chavez, W.M.
  Periodo de recolección: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ al \_\_\_\_\_\_\_\_\_\_\_\_\_\_   Semestre: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  ---------------------------------------------------------------------------------------- ------------------------------------------

  -------- ----------------------------------------------------------------------------------------------------------------------------------- ------------- ----------------
   **ID**  **EV-1: Capturas de pantalla de la aplicación orquestadora**                                                                         **Adjunto**   **Referencia**
    EV1    Pantalla principal de la app mostrando el formulario de prompt paramétrico (Modelo 5E).                                               ☐ Sí ☐ No   
    EV2    Demostración de generación de código ML: entrada del prompt → respuesta del LLM.                                                      ☐ Sí ☐ No   
    EV3    Interfaz de previsualización del OVA antes del empaquetado SCORM.                                                                     ☐ Sí ☐ No   
    EV4    Pantalla de exportación/empaquetado del OVA en formato .zip SCORM.                                                                    ☐ Sí ☐ No   
    EV5    Log de errores (si los hubiera) durante el proceso de generación.                                                                     ☐ Sí ☐ No   
   **ID**  **EV-2: Evidencias de integración con Canvas LMS - UPAO**                                                                            **Adjunto**   **Referencia**
    EV1    Captura de importación exitosa del paquete SCORM en Canvas LMS.                                                                       ☐ Sí ☐ No   
    EV2    Vista del OVA publicado y visible dentro del módulo del curso de ML.                                                                  ☐ Sí ☐ No   
    EV3    Gradebook de Canvas mostrando registro de puntuación y estado de completitud.                                                         ☐ Sí ☐ No   
    EV4    Captura de la comunicación SCORM API en consola del navegador (0 errores).                                                            ☐ Sí ☐ No   
    EV5    Evidencia de seguimiento de tiempo de sesión registrado en el LMS.                                                                    ☐ Sí ☐ No   
   **ID**  **EV-3: Evidencias de los OVAs generados**                                                                                           **Adjunto**   **Referencia**
    EV1    Archivos .zip de los OVAs generados durante la intervención (almacenados en repositorio).                                             ☐ Sí ☐ No   
    EV2    Capturas de los OVAs en ejecución dentro del Canvas LMS (visualización e interacción).                                                ☐ Sí ☐ No   
    EV3    Notebooks (.ipynb) o scripts (.py) del código ML generado por la aplicación.                                                          ☐ Sí ☐ No   
    EV4    Enlace al repositorio de los OVAs: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     ☐ Sí ☐ No   
    EV5    Evidencia del funcionamiento de las simulaciones de ML (gráficas, métricas, outputs).                                                 ☐ Sí ☐ No   
   **ID**  **EV-4: Evidencias de aplicación de instrumentos**                                                                                   **Adjunto**   **Referencia**
    EV1    Formulario de Google Forms o similar con respuestas del cuestionario SUS (exportado en .xlsx).                                        ☐ Sí ☐ No   
    EV2    Formulario de Google Forms con respuestas del cuestionario TAM (exportado en .xlsx).                                                  ☐ Sí ☐ No   
    EV3    Rúbricas de auditoría de código completadas por los investigadores (PDF o .docx).                                                     ☐ Sí ☐ No   
    EV4    Checklist SCORM completado con resultado de cada OVA auditado.                                                                        ☐ Sí ☐ No   
    EV5    Captura del proceso de evaluación heurística de Nielsen aplicada al OVA.                                                              ☐ Sí ☐ No   
  -------- ----------------------------------------------------------------------------------------------------------------------------------- ------------- ----------------

Nota: Las evidencias de Anexo 2 deben almacenarse en un repositorio digital (Google Drive o repositorio institucional de la UPAO) con acceso compartido al asesor. El enlace del repositorio debe registrarse aquí:

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Enlace al repositorio de evidencias: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## **Anexo 3.** Resolución de aprobación del proyecto de investigación.

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
                                                                                                                                                                             **UNIVERSIDAD PRIVADA ANTENOR ORREGO**
                                                                                                                                                                **FACULTAD DE INGENIERÍA --- ESCUELA DE INGENIERÍA DE SISTEMAS**
                                                                                                                                                                   **RESOLUCIÓN N° \_\_\_\_\_\_\_\_\_\_\_-2026-UPAO-FI-EIS**
                                                                                                                                                              Trujillo, \_\_\_\_\_ de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ de 2026
   VISTO: El expediente presentado por los estudiantes Carranza Jacinto, Juan Diego y Romero Uriol, Jeffry Anderson, mediante el cual solicitan la aprobación del proyecto de investigación titulado: \"Efectividad de la IAG en la calidad técnica de Objetos de Aprendizaje para la asignatura de Machine Learning en la UPAO-2026\", asesorado por el Dr./Mg. Cueva Chavez, Walter Manuel.
                                                                                                                     CONSIDERANDO: Que el proyecto cumple con los requisitos establecidos en el Reglamento de Grados y Títulos de la Universidad Privada Antenor Orrego\...
                                                                                SE RESUELVE: Artículo 1°: APROBAR el proyecto de investigación referido en el visto. Artículo 2°: DESIGNAR como asesor al Dr./Mg. Cueva Chavez, Walter Manuel. Artículo 3°: NOTIFICAR la presente Resolución a los interesados.
                                                                                                                                                                             Decano(a) de la Facultad de Ingeniería
                                                                                                                                                                   Firma: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## **Anexo 4.** Constancia de autorización y asentimiento de la organización.

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
                                                                                                                                                                                                                     **CONSTANCIA DE AUTORIZACIÓN INSTITUCIONAL**
                                                                                                                                                                                                         Trujillo, \_\_\_\_\_ de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ de 2026
                                                                                                                                                                           La Dirección de la Escuela de Ingeniería de Sistemas de la Universidad Privada Antenor Orrego, por medio del presente documento:
   HACE CONSTAR Y AUTORIZA que los estudiantes Carranza Jacinto, Juan Diego (DNI: \_\_\_\_\_\_\_\_\_\_\_) y Romero Uriol, Jeffry Anderson (DNI: \_\_\_\_\_\_\_\_\_\_\_), pueden realizar la investigación titulada \"Efectividad de la IAG en la calidad técnica de Objetos de Aprendizaje para la asignatura de Machine Learning en la UPAO-2026\" en las instalaciones de esta institución, con acceso al LMS Canvas institucional para fines de la fase experimental del estudio.
                                                        Esta autorización implica: • Acceso al Canvas LMS de la UPAO para importar y probar el paquete SCORM generado. • Permiso para solicitar la participación voluntaria de los estudiantes matriculados en la asignatura de Machine Learning (periodo 2026). • Tratamiento de los datos recolectados bajo estricta confidencialidad y con fines exclusivamente académicos.
                                                                                                                                                                                                                  Director(a) de la Escuela de Ingeniería de Sistemas
                                                                                                                                                                                                               Sello: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## **Anexo 5.** Constancia del asesor.

+:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------:+
| **CONSTANCIA DE ASESORAMIENTO DE TESIS**                                                                                                                                                                                                                           |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Trujillo, \_\_\_\_\_ de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ de 2026                                                                                                                                                                                               |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Yo, Cueva Chavez, Walter Manuel, con código ORCID https://orcid.org/0000-0001-9660-6354, docente de la Facultad de Ingeniería de la Universidad Privada Antenor Orrego, por medio del presente:                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| HAGO CONSTAR que he asesorado el proceso de elaboración del trabajo de investigación titulado **\"Efectividad de la IAG en la calidad técnica de Objetos de Aprendizaje para la asignatura de Machine Learning en la UPAO-2026\"**, realizado por los estudiantes: |
|                                                                                                                                                                                                                                                                    |
| - Carranza Jacinto, Juan Diego                                                                                                                                                                                                                                     |
|                                                                                                                                                                                                                                                                    |
| - Romero Uriol, Jeffry Anderson                                                                                                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Certifico que el trabajo cumple con los criterios de rigor científico, relevancia académica y pertinencia metodológica exigidos por la Facultad de Ingeniería de la UPAO para optar el Título Profesional de Ingeniería.                                           |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                                                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Cueva Chavez, Walter Manuel Docente                                                                                                                                                                                                                                |
|                                                                                                                                                                                                                                                                    |
| Asesor --- Facultad de Ingeniería --- UPAO                                                                                                                                                                                                                         |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Firma: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_                                                                                                                                                                                                          |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

## **Anexo 6.** Metodología de desarrollo de software.

### **6.1 Enfoque metodológico: Scrum Adaptado para IAG**

El desarrollo de la aplicación orquestadora basada en IAG para la generación de OVAs de Machine Learning se realizó bajo un enfoque ágil basado en Scrum adaptado a proyectos de software educativo con componentes de Inteligencia Artificial. Esta metodología permite iteraciones cortas con entregables funcionales, adecuada para proyectos donde los requisitos evolucionan conforme se experimenta con las capacidades de los LLMs.

  -------------------- -------------------------------------------------------------------------------------------- ------------------
  **Elemento**         **Adaptación al Proyecto**                                                                   **Duración**
  Sprint               Iteración de desarrollo con entregable funcional                                             2 semanas
  Product Backlog      Funcionalidades del orquestador y métricas de calidad                                        Continuo
  Sprint Review        Evaluación técnica con asesor (Cueva Chavez)                                                 Fin de c/sprint
  Definition of Done   Código ejecutable + OVA SCORM funcional en Canvas                                            Por sprint
  Roles                Juan Diego Carranza: Dev - Jeffry Romero: Scrum Master + Dev - Walter Cueva: Product Owner   Todo el proyecto
  -------------------- -------------------------------------------------------------------------------------------- ------------------

### 

### **6.2 Planificación de Sprints**

  --------------------------------------
  **Sprint**

  S1

  S2

  S3

  S4

  S5

  S6
  --------------------------------------

### **6.3 Stack Tecnológico**

  ----------------------------------
  **Capa**

  LLM Backend

  Orquestación

  Frontend

  Empaquetado SCORM

  LMS Destino

  Análisis de datos

  Control de versiones
  ----------------------------------

### **6.4 Arquitectura del Sistema Orquestador**

La arquitectura del sistema sigue un patrón de capas orientado a la orquestación de LLMs:

1.  Capa de Presentación (Frontend): Interfaz de usuario en React.js con formularios parametrizados para capturar los inputs del Modelo 5E (tema de ML, nivel educativo, tipo de algoritmo, idioma).

2.  Capa de Orquestación (Backend): Motor de prompts en Python/LangChain que construye dinámicamente los prompts según los parámetros del usuario y gestiona las llamadas a la API del LLM. Incluye el módulo de validación de alucinaciones.

3.  Capa de Generación LLM: Integración con la API de OpenAI (GPT-4o) o Anthropic (Claude) para la síntesis del código ML y el contenido instruccional del OVA.

4.  Capa de Empaquetado SCORM: Módulo de exportación que genera el imsmanifest.xml, integra la SCORM API JavaScript, empaqueta el OVA como .zip y lo valida contra las especificaciones del estándar.

5.  Capa de Despliegue LMS: El paquete SCORM es importado en Canvas LMS-UPAO, donde se monitorea la comunicación bidireccional para el registro de trazabilidad.

### **6.5 Criterios de Aceptación del Software**

  ---------------------------------
               **ID**

                 CA1

                 CA2

                 CA3

                 CA4

                 CA5

                 CA6
  ---------------------------------

**Pestaña 3**

- **RSL TESIS:** [[https://notebooklm.google.com/notebook/cc698eac-4963-4907-b248-7a4d8b280492?authuser=1]{.underline}](https://notebooklm.google.com/notebook/cc698eac-4963-4907-b248-7a4d8b280492?authuser=1)

<!-- -->

- **FORMULARIO I-1( Cuestionario SUS - System Usability Scale) e I-5 ( Cuestionario TAM --- Modelo de Aceptación Tecnológica):** [[https://docs.google.com/forms/d/e/1FAIpQLSefE_TMyYg2qtL-EmhJACdESy-yviVoy0cNGDHU_BEVu_msHA/viewform?usp=sharing&ouid=100331781787435474467]{.underline}](https://docs.google.com/forms/d/e/1FAIpQLSefE_TMyYg2qtL-EmhJACdESy-yviVoy0cNGDHU_BEVu_msHA/viewform?usp=sharing&ouid=100331781787435474467)

---
[← Referencias bibliográficas](../chapters/15_referencias-bibliográficas.md) | [INDEX](../INDEX.md)
---

