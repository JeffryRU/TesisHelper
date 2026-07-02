

---
[← Hipótesis y variables](../chapters/12_hipótesis-y-variables.md) | [INDEX](../INDEX.md) | [Presentación de resultados →](../chapters/14_presentación-de-resultados.md)
---

# Marco metodológico

## Tipo de investigación:

Cuantitativo - Explicativo - Investigación Aplicada

La investigación es de tipo aplicada porque busca resolver un problema práctico e inmediato: la baja calidad técnica y la falta de estructura de los recursos digitales en la asignatura de Machine Learning mediante el uso de IAG [(Vallejo Ballestero et al., 2025)](https://www.zotero.org/google-docs/?NObMWv). Posee un enfoque cuantitativo, debido a que utiliza la recolección de datos y métricas de ingeniería de software para probar hipótesis basadas en mediciones numéricas. Asimismo, se sitúa en un nivel explicativo, pues pretende determinar cómo la intervención con una aplicación orquestadora de IAG influye directamente en la calidad técnica de los artefactos generados.

## Nivel de madurez tecnológica:

Nivel 4

De acuerdo con la escala adaptada para software, la presente investigación se sitúa en un TRL 4 (Validación de componentes en entorno de laboratorio). El estudio integra la arquitectura de orquestación de Modelos de Lenguaje Extenso (LLMs) con la plataforma institucional Canvas LMS para verificar la operatividad técnica y la precisión de los algoritmos de Machine Learning generados. La validación se considera exitosa al demostrar que los componentes funcionan de manera conjunta bajo condiciones controladas de laboratorio.

## Método de investigación:

Hipotético-Deductivo

> La investigación sigue la ruta cuantitativa, utilizando el método hipotético-deductivo, partiendo de las premisas teóricas de la norma ISO/IEC 25010 y el modelo 5E para formular hipótesis sobre la calidad técnica, específicamente los indicadores específicos de usabilidad, funcionalidad e interoperabilidad, los cuales serán contrastados mediante la recolección de datos empíricos en la fase experimental del estudio.

## Diseño del estudio:

Diseño Pre-experimental

El estudio emplea un diseño pre-experimental con un solo grupo y post-prueba únicamente. Según [(Hernández Sampieri & Mendoza Torres, 2018)](https://www.zotero.org/google-docs/?KwoFu1), este diseño es el idóneo dada la inexistencia de un proceso previo de construcción de OVAs manuales o herramientas base en la asignatura, lo que imposibilita una comparación basal (pre-test) significativa. El rigor científico se centra en la evaluación técnica de los productos resultantes frente a estándares de excelencia. El esquema se representa de la siguiente manera:

##### Figura 1. Esquema del diseño preexperimental con posprueba únicamente.

$G:\  \times \rightarrow \ O$

Fuente: [(Hernández Sampieri & Mendoza Torres, 2018)](https://www.zotero.org/google-docs/?xB0yXr)

Donde:

$G$ = Grupo de estudiantes de la asignatura de Machine Learning (2026).

$X$ = Intervención mediante la aplicación basada en IAG para la generación de OVAs.

$O$ = Medición de la calidad técnica (post-test) de los productos finales.

## Población y muestra

Unidad de análisis: Facultad de Ingeniería - Escuela de Ingeniería de Sistemas - Estudiantes de la asignatura de Machine Learning - Periodo 26.

Población: Todos los recursos educativos digitales producidos en la Facultad de Ingeniería de la UPAO durante el año 2026.

Muestra: Se utilizará una muestra censal, abarcando el 100% de los OVAs producidos mediante la aplicación orquestadora en la asignatura de Machine Learning. Debido al tamaño accesible y finito de la unidad de análisis, no se requiere la aplicación de fórmulas probabilísticas [(Hernández Sampieri & Mendoza Torres, 2018)](https://www.zotero.org/google-docs/?MzSHB2).

Participantes evaluadores: Los estudiantes matriculados del curso de ML actúan como usuarios finales para la evaluación perceptual de la Usabilidad (Escala SUS y Cuestionario TAM), dado que son quienes interactúan directamente con la interfaz del OVA.

La evaluación heurística de usabilidad (I-2, Nielsen) es aplicada por un evaluador experto en UX/UI ajeno al equipo de desarrollo de la aplicación orquestadora, con el fin de evitar que los propios creadores del sistema evalúen su propio diseño de interfaz, riesgo de sesgo documentado en la literatura de usabilidad (Nielsen, 1994) y en el marco de evaluación de software ISO/IEC 25040.

La verificación de fidelidad de contenido pedagógico (I-3, subdimensión FCR) es aplicada por un evaluador externo con dominio disciplinar en Machine Learning, distinto de los investigadores y, de ser posible, distinto del asesor de tesis, para garantizar un juicio independiente sobre la exactitud conceptual de los recursos generados.

Los investigadores aplican, en calidad de auto-auditoría técnica de bajo riesgo de sesgo, la verificación estructural y de lógica de interacción del instrumento I-3 (subdimensiones FC y FA) y el Checklist de Interoperabilidad SCORM/Canvas (I-4), dado que estos criterios son mayoritariamente verificaciones binarias y deterministas sobre el cumplimiento técnico del empaquetado, no juicios subjetivos sobre la calidad del propio trabajo.

## Técnicas e instrumentos de recolección de datos

Se emplearán dos técnicas principales alineadas a las dimensiones de la variable dependiente:

- Escala de Usabilidad de Sistemas (SUS): Cuestionario de 10 ítems (escala Likert de 5 puntos) validado internacionalmente para medir la percepción técnica del usuario sobre la interfaz y la carga cognitiva [(Andreasen et al., 2022)](https://www.zotero.org/google-docs/?7kGABU).

- Guía de Evaluación Heurística (Nielsen): Lista de verificación aplicada por expertos (autores) para identificar fallos de diseño en la interacción hombre-máquina [(Apaza Chávez & Agreda Gamboa, 2024)](https://www.zotero.org/google-docs/?L0kVQ1).

- Cuestionario TAM (Modelo de Aceptación Tecnológica): Instrumento de 15 ítems (escala Likert de 5 puntos) validado en contextos de e-learning para medir la Utilidad Percibida (UP, 6 ítems), la Facilidad de Uso Percibida (FUP, 6 ítems) y la Intención de Uso (IU, 3 ítems) del OVA por parte de los estudiantes [(Davis, 1989; Mzwri & Turcsányi-Szabo, 2025)](https://www.zotero.org/google-docs/?QPdVgg).

- Instrumento de Adecuación Funcional de Recursos Generados (ISO/IEC 25010 adaptado + Black et al., 2025): instrumento de tres subdimensiones para verificar la completitud estructural y el cumplimiento de callbacks SCORM (auto-auditado por los investigadores), la fidelidad conceptual del contenido pedagógico frente a alucinaciones algorítmicas (aplicado por un evaluador externo con dominio de Machine Learning), y la coherencia de la lógica de interacción definida en cada recurso (verificación de caja negra por los investigadores) [[(Dietrich et al., 2025; Sunday et al., 2023)](https://www.zotero.org/google-docs/?JQGZc4).]{.mark}

- Checklist de Interoperabilidad SCORM: Matriz técnica para validar el empaquetado y la sincronización de datos con el LMS Canvas [(Ruano et al., 2023a)](https://www.zotero.org/google-docs/?cUnClL).

## Procedimientos de ejecución del estudio

Los datos recolectados se procesarán mediante el lenguaje de programación Python. Se realizará en las siguientes fases:

Fase 1: Investigación Metodológica: Identificación de estándares ISO/IEC 25010 y métricas idóneas para Machine Learning mediante revisión sistemática de literatura (OE1).

Fase 2: Desarrollo e Implementación Tecnológica: Construcción de la aplicación orquestadora, definición de la arquitectura de prompt engineering y estructuración del modelo 5E dentro del sistema. Se genera la documentación técnica del software.

Fase 3: Despliegue y Aplicación Experimental: Los estudiantes utilizan la herramienta orquestadora para la generación de sus OVAs de Machine Learning siguiendo el flujo automatizado de prompts.

Fase 4: Evaluación Técnica y Auditoría: Recolección de los artefactos generados y aplicación de los instrumentos (SUS, rúbricas de código y checklist SCORM) para determinar el nivel de calidad técnica alcanzado (OE2, OE3, OE4).

## Técnicas de procesamiento y análisis de datos

Los datos recolectados se procesarán mediante el lenguaje de programación Python (haciendo uso de las librerías `pandas`, `numpy` y `scipy.stats`). Se aplicará estadística descriptiva para todos los indicadores y análisis inferencial mediante pruebas paramétricas t de Student para una muestra para contrastar las medias observadas frente a los estándares de excelencia técnica definidos por la industria para cada uno de los cinco instrumentos:

- **Dimensión Usabilidad (OE2):**
  1. *Cuestionario SUS (I-1):* Puntuación media de usabilidad global **SUS > 80.0** (usabilidad calificada como "Excelente" en la escala estándar de Brooke, 1996).
  2. *Guía de Evaluación Heurística de Nielsen (I-2):* Puntuación de **severidad promedio general < 1.0** (presencia de fallos cosméticos únicamente) y cero errores catastróficos.
  3. *Cuestionario TAM (I-5):* Puntuación media en los constructos clave de Utilidad Percibida (**UP > 3.5**) y Facilidad de Uso Percibida (**FUP > 3.5**) sobre una escala de 5 puntos (Davis, 1989).

- **Dimensión Funcionalidad (OE3):**
  4. *Ficha de Adecuación Funcional (I-3):* Tasa de cumplimiento o éxito del código generado **>= 95.0%** (cumplimiento de al menos 9 de los 9 criterios del instrumento, representando nivel de adecuación funcional alta o plena).

- **Dimensión Interoperabilidad (OE4):**
  5. *Checklist SCORM/Canvas (I-4):* Tasa de conformidad de interoperabilidad y sincronización con el LMS del **100.0%** (cumplimiento obligatorio de los 16 criterios binarios del estándar para garantizar despliegue estable).

Se aplicará:

- **Análisis descriptivo:** Cálculo de frecuencias, medias y desviaciones estándar para cada constructo e ítem de calidad técnica, evaluando el grado de consistencia mediante el coeficiente Alfa de Cronbach.

- **Análisis inferencial:** Debido a que el diseño es pre-experimental de grupo único con post-test únicamente, se empleará la prueba t de Student para una muestra (de una cola) para contrastar las puntuaciones medias de SUS, TAM (UP y FUP) y la adecuación funcional del código contra sus respectivos puntos de corte paramétricos de excelencia técnica, evaluando si el efecto de la Inteligencia Artificial Generativa es estadísticamente significativo (con un nivel de significancia de $\alpha = 0.05$ y un $p\text{-valor} < 0.05$ para rechazar la hipótesis nula). En el caso de SCORM (I-4), al tratarse de conformidad técnica binaria y determinista, el análisis se realizará de forma descriptiva de tasa de cumplimiento absoluto.

---
[← Hipótesis y variables](../chapters/12_hipótesis-y-variables.md) | [INDEX](../INDEX.md) | [Presentación de resultados →](../chapters/14_presentación-de-resultados.md)
---

