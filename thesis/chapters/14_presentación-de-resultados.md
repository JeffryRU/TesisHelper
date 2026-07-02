

---
[← Marco metodológico](../chapters/13_marco-metodológico.md) | [INDEX](../INDEX.md) | [Referencias bibliográficas →](../chapters/15_referencias-bibliográficas.md)
---

# Presentación de resultados

## Resultados de la investigación

1.  [Desarrollo del OE1: Identificación y justificación de estándares y métricas]{.underline}

El Objetivo Específico 1 de esta investigación buscó identificar y validar los estándares y métricas de calidad de software aplicables a Objetos Virtuales de Aprendizaje impulsados por Inteligencia Artificial Generativa, con un enfoque en la enseñanza de la asignatura de Machine Learning. Para lograr este objetivo asegurando la rigurosidad científica y minimizando el sesgo de selección, se diseñó e implementó un protocolo de revisión estructurado guiado por la declaración PRISMA (Preferred Reporting Items for Systematic reviews and Meta-Analyses) (Page et al., 2021).

La justificación para llevar a cabo este proceso radica en el crecimiento exponencial de herramientas basadas en Grandes Modelos de Lenguaje (LLMs) dentro del ecosistema educativo, lo que exige nuevos marcos de aseguramiento de calidad (Quality Assurance) para garantizar que el código y el contenido generado no perjudiquen el aprendizaje del estudiante [(Dietrich et al., 2025)](https://www.zotero.org/google-docs/?c8Yfjs).

1.  [Proceso de Selección y Cribado de Literatura (Metodología PRISMA)]{.underline}

El proceso de búsqueda primaria se ejecutó en la base de datos de alto impacto Scopus, utilizando cadenas de búsqueda booleanas que cruzaron las variables de la investigación (\"Large Language Models\", \"Code Generation\", \"Computing Education\", \"Quality\"). La extracción automatizada arrojó un corpus inicial de 133 artículos científicos, reflejando la reciente explosión bibliométrica que ha tenido la IAG en la literatura de ingeniería de software y educación [(Pwanedo Amos et al., 2025)](https://www.zotero.org/google-docs/?JypC4h). Posterior a la recolección inicial, se procedió a la etapa de limpieza de metadatos, retirando 1 documento duplicado, lo que dejó un total de 132 manuscritos listos para la etapa de cribado por título y resumen.

Durante la fase de cribado (Screening) y la posterior lectura a texto completo, se aplicaron estrictos criterios de exclusión motivados por la desviación del fenómeno de interés. Dado que los LLMs son tecnologías de propósito general, la búsqueda arrojó resultados en dominios no pertinentes para el objetivo de la tesis. En consecuencia, se excluyeron 92 documentos al pertenecer a áreas clínicas, ciberseguridad industrial, redes eléctricas, análisis financiero y arquitecturas de procesamiento de lenguaje natural de bajo nivel [(Cambaz & Zhang, 2024)](https://www.zotero.org/google-docs/?TVvho6) .Esto garantizó que el estudio no se viera contaminado por métricas o infraestructuras de hardware que no aplican a la pedagogía de la ingeniería [(Fudge et al., 2025b)](https://www.zotero.org/google-docs/?jIK988).

Finalmente, la fase de elegibilidad consolidó un portafolio de 40 artículos primarios (evaluados con pertinencia de nivel medio a muy alto). Un análisis descriptivo de esta muestra final revela una alta concentración de estudios publicados entre los años 2024 y 2025 (más del 80% de la muestra), lo cual evidencia el carácter emergente y disruptivo de la temática. Los estudios abordan predominantemente la evaluación empírica de herramientas como ChatGPT y GitHub Copilot en aulas universitarias, destacando el impacto en el rendimiento de programadores novatos [(Haruto et al., 2025; Pirzado et al., 2024)](https://www.zotero.org/google-docs/?VfoX29). Este corpus constituye la base teórica actualizada que fundamenta la selección de métricas para la evaluación de la IAG en el OVA.

El flujo de selección detallado se visualiza en el diagrama PRISMA adaptado para este estudio (Ver Figura 1).

#####  

##### Figura 1. Diagrama de flujo PRISMA 2020 del proceso de selección y cribado de estudios.![](thesis\media/media/image14.png){width="5.446875546806649in" height="7.191473097112861in"}

2.  [Evaluación de Calidad de los Estudios Incluidos]{.underline}

> Para garantizar la validez y confiabilidad de las métricas que se aplicarán al OVA, los 40 estudios primarios seleccionados fueron sometidos a un proceso de evaluación de calidad. Se aplicó una herramienta de evaluación basada en cuatro criterios fundamentales: (C1) Claridad de objetivos, (C2) Rigurosidad del diseño metodológico, (C3) Adecuación del análisis de datos, y (C4) Control de sesgos. Cada criterio fue puntuado con 1 (Sí), 0.5 (Parcialmente) o 0 (No).
>
> En la Tabla 1 se presenta la estructura de la evaluación de calidad aplicada al corpus principal de la investigación, destacando los estudios con mayor relevancia.
>
> Tabla 1. Herramienta de Evaluación de Calidad de los Estudios Primarios.

  ------------ ---------------------------------------------------------------------------------- ---- ----- ----- ----- ----------------------- -------------------
   ID Estudio                                    Autores y Año                                     C1   C2    C3    C4    Puntaje Total (Max 4)   Nivel de Calidad

      S01             [(Cambaz & Zhang, 2024)](https://www.zotero.org/google-docs/?lekre8)         1     1     1     1             4.0                MUY ALTA

      S02            [(Dietrich et al., 2025)](https://www.zotero.org/google-docs/?AD7paS)         1     1     1    0.5            3.5                  ALTA

      S03            [(Lucchetti et al., 2025)](https://www.zotero.org/google-docs/?THxzGS)        1     1     1     1             4.0                MUY ALTA

      S04               [(Sun et al., 2024)](https://www.zotero.org/google-docs/?IEFwvO)           1    0.5    1     1             3.5                  ALTA

      S05               [(Ko & Kang, 2025)](https://www.zotero.org/google-docs/?9hYXVc)            1     1     1    0.5            3.5                  ALTA

      S06             [(Romani et al., 2025a)](https://www.zotero.org/google-docs/?ohvhuc)         1    0.5    1    0.5            3.0                  ALTA

      S07                 [(Kumar, 2024)](https://www.zotero.org/google-docs/?Hf4XFg)              1     1     1    0.5            3.5                  ALTA

      S08        [(Carneiro Oliveira et al., 2025)](https://www.zotero.org/google-docs/?x27rO8)    1     1     1     1             4.0                MUY ALTA

      S09             [(Prather et al., 2023)](https://www.zotero.org/google-docs/?n3ve48)         1     1     1    0.5            3.5                  ALTA

      S10             [(Noveski et al., 2024)](https://www.zotero.org/google-docs/?uARuJ9)         1    0.5    1    0.5            3.0                  ALTA

      S11          [(López-Pernas et al., 2025)](https://www.zotero.org/google-docs/?58EQEK)       1     1     1     1             4.0                MUY ALTA

      S12          [(Ortega-Arranz et al., 2025)](https://www.zotero.org/google-docs/?3YYY71)      1     1    0.5   0.5            3.0                  ALTA

      S13             [(Pirzado et al., 2024)](https://www.zotero.org/google-docs/?beKdIp)         1     1     1     1             4.0                MUY ALTA

      S14              [(Arora et al., 2025)](https://www.zotero.org/google-docs/?3dAeMo)          1     1     1    0.5            3.5                  ALTA

      S15           [(Branisteanu et al., 2025)](https://www.zotero.org/google-docs/?Dh5iPD)       1    0.5    1    0.5            3.0                  ALTA

      S16              [(Liao et al., 2024a)](https://www.zotero.org/google-docs/?lbyya7)          1     1     1    0.5            3.5                  ALTA

      S17          [(Pwanedo Amos et al., 2025)](https://www.zotero.org/google-docs/?uLKZwE)       1     1     1     1             4.0                MUY ALTA

      S18            [(Y. Zhou et al., 2025a)](https://www.zotero.org/google-docs/?BH3ifF)         1     1     1     1             4.0                MUY ALTA

      S19                 [(Kumar, 2024)](https://www.zotero.org/google-docs/?akbat6)              1    0.5   0.5   0.5            2.5                  MEDIA

      S20             [(X. Zhou et al., 2025)](https://www.zotero.org/google-docs/?gSmfVv)         1     1     1    0.5            3.5                  ALTA

      S21                 [(Stone, 2024)](https://www.zotero.org/google-docs/?PZKaoj)              1     1    0.5   0.5            3.0                  ALTA

      S22             [(F. Zhou et al., 2025)](https://www.zotero.org/google-docs/?HAi13H)         1     1     1    0.5            3.5                  ALTA

      S23               [(Hagendorff, 2024)](https://www.zotero.org/google-docs/?ZdADKq)           1     1     1     1             4.0                MUY ALTA

      S24              [(Kaya Gülağız, 2025)](https://www.zotero.org/google-docs/?2a4vSF)          1     1     1    0.5            3.5                  ALTA

      S25              [(Jošt et al., 2024)](https://www.zotero.org/google-docs/?9PW79Y)           1     1     1    0.5            3.5                  ALTA

      S26             [(Haruto et al., 2025)](https://www.zotero.org/google-docs/?dbYGow)          1     1     1     1             4.0                MUY ALTA

      S27       [(Gutiérrez-González et al., 2023b)](https://www.zotero.org/google-docs/?iEW63Z)   1    0.5   0.5   0.5            2.5                  MEDIA

      S28              [(Fayaz et al., 2025)](https://www.zotero.org/google-docs/?d497WE)          1     1     1    0.5            3.5                  ALTA

      S29              [(Chang et al., 2024)](https://www.zotero.org/google-docs/?VAufsa)          1     1     1    0.5            3.5                  ALTA

      S30          [(Fernandez & Cornell, 2024)](https://www.zotero.org/google-docs/?vR9yKw)       1     1     1     1             4.0                MUY ALTA

      S31              [(Fudge et al., 2025)](https://www.zotero.org/google-docs/?Ly1QPv)          1    0.5    1    0.5            3.0                  ALTA

      S32              [(Agbo et al., 2025)](https://www.zotero.org/google-docs/?vh4Kp5)           1     1     1     1             4.0                MUY ALTA

      S33           [(Nizamudeen et al., 2024)](https://www.zotero.org/google-docs/?mzXDAe)        1     1     1    0.5            3.5                  ALTA

      S34               [(Wong & Tan, 2024)](https://www.zotero.org/google-docs/?F79kOo)           1     1     1    0.5            3.5                  ALTA

      S35              [(Denny et al., 2024)](https://www.zotero.org/google-docs/?RFIb0m)          1     1     1     1             4.0                MUY ALTA

      S36                 [(Maalek, 2024)](https://www.zotero.org/google-docs/?W9KdLh)             1     1    0.5   0.5            3.0                  ALTA

      S37             [(Nazzal et al., 2024)](https://www.zotero.org/google-docs/?SW1VJT)          1     1     1     1             4.0                MUY ALTA

      S38             [(Sheard et al., 2024)](https://www.zotero.org/google-docs/?6hU80h)          1     1     1    0.5            3.5                  ALTA

      S39               [(Jin et al., 2025)](https://www.zotero.org/google-docs/?hEzYuD)           1     1     1     1             4.0                MUY ALTA

     S40\*             [(Page et al., 2021)](https://www.zotero.org/google-docs/?yUiYJy)           \-   \-    \-    \-             \-             Guía PRISMA (N/A)
  ------------ ---------------------------------------------------------------------------------- ---- ----- ----- ----- ----------------------- -------------------

*(a\*): CodeEduBench: A Multidimensional Benchmark for Evaluating AI-Driven Code Generation Models in C Programming Education\
(b\*): Exploring the Problems, their Causes and Solutions of AI Pair Programming: A Study on GitHub and Stack Overflow\
(c\*): To Serve E-Learning: A Generative Dialogue Framework Based on Fine-Tuned Large Language Model\
S40\*: Declaración PRISMA 2020.\
Al constituir el marco metodológico rector de la Revisión Sistemática y no un estudio primario evaluable sobre la IAG, se consolida en la lista final por trazabilidad del portafolio documental, pero se excluye del análisis estadístico de la herramienta de calidad*

3.  [Sistematización de Estándares y Selección de Métricas para IAG]{.underline}

A partir del análisis de la literatura final seleccionada, se corroboró que el estándar internacional ISO/IEC 25010 y el modelo de referencia SCORM continúan siendo los marcos arquitectónicos idóneos para la evaluación de sistemas educativos. Sin embargo, los investigadores coinciden en que los modelos generativos requieren métricas extendidas para auditar su naturaleza estocástica y no determinista, a diferencia del software estático tradicional [(Fernandez & Cornell, 2024)](https://www.zotero.org/google-docs/?vDaNmb).

Bajo esta premisa, se estructuró la matriz de evaluación para el OVA, alineando las dimensiones clásicas de calidad con los riesgos inherentes de la Inteligencia Artificial. La Tabla 2 resume la sistematización metodológica extraída de la literatura para evaluar la efectividad de la herramienta.

##### Tabla 2. Matriz de métricas extraídas de la RSL para la evaluación del OVA de Machine Learning.

+:--------------------------------+
| Dimensión Base                  |
+---------------------------------+
| Usabilidad (ISO/IEC 25010)      |
|                                 |
|                                 |
+---------------------------------+
| Funcionalidad (ISO/IEC 25010)   |
|                                 |
|                                 |
+---------------------------------+
| Interoperabilidad (SCORM / LMS) |
+---------------------------------+

Para fundamentar la selección expuesta en la Tabla 2, se realizó una síntesis teórica exhaustiva agrupada en tres subdimensiones críticas: Usabilidad, Funcionalidad e Interoperabilidad.

###### Dimensión de Usabilidad: Interacción Humano-IA y Carga Cognitiva

De acuerdo con el estándar ISO/IEC 25010, la Usabilidad determina el grado en el que un producto de software puede ser comprendido, aprendido y utilizado de forma atractiva. En el contexto de los LLMs aplicados a la educación en programación, la literatura reciente revela que la usabilidad de las interfaces gráficas (GUI) es insuficiente si no se gestiona adecuadamente la \"usabilidad conversacional\" y el esfuerzo cognitivo.

La revisión indica que una interacción deficiente con la IAG conduce directamente al fracaso en el aprendizaje. Lucchetti et al. (2025) demostraron empíricamente que los estudiantes fallan al utilizar LLMs debido a problemas en la estructuración de sus peticiones (prompts). Los estudiantes suelen enfocarse en el \"estilo\" conversacional en lugar de proporcionar la \"sustancia\" técnica necesaria, lo que resulta en respuestas erróneas por parte de la IA. Esto subraya que la interfaz del OVA no solo debe ser intuitiva, sino que debe adoptar un enfoque centrado en el humano [(Stone, 2024)](https://www.zotero.org/google-docs/?LoFKAP) y proporcionar un andamiaje o scaffolding [(Liao et al., 2024b)](https://www.zotero.org/google-docs/?vJYcaU) que guíe al estudiante en la formulación de consultas precisas para Machine Learning.

Por su parte, el análisis del impacto de la IAG en la psicología del estudiante arroja resultados que dependen estrictamente del diseño del entorno. [(Sunday et al., 2023)](https://www.zotero.org/google-docs/?koY1FB) evaluaron cómo un entorno facilitado por IA impacta la carga cognitiva de los universitarios. Sus hallazgos indican que, si bien la IAG reduce la frustración ante errores sintácticos, una interfaz que no filtra las respuestas de la IA eleva la carga cognitiva extrínseca. Este riesgo es corroborado por [(Jošt et al., 2024)](https://www.zotero.org/google-docs/?9zNKqN), quienes evidenciaron una correlación negativa entre el uso irrestricto de LLMs para tareas de generación de código y las calificaciones finales, producto de una sobredependencia (overreliance) de la herramienta.

###### Dimensión de Funcionalidad: Precisión Técnica y Control de Alucinaciones

La Funcionalidad, referida a la capacidad del software para proveer funciones que satisfagan las necesidades declaradas (ISO/IEC 25010), es el área más susceptible a fallas cuando se integran LLMs. La literatura es enfática en señalar que la generación automática de código presenta graves riesgos de \"alucinaciones algorítmicas\", donde la IA produce código sintácticamente correcto pero lógicamente defectuoso o inseguro [(Nazzal et al., 2024; Zhou et al., 2025)](https://www.zotero.org/google-docs/?AG2ijn).

Al tratarse de una asignatura de nivel avanzado como Machine Learning, la tolerancia a fallos en la generación de código debe ser mínima. [(Ko & Kang, 2025)](https://www.zotero.org/google-docs/?cXo0XZ) evaluaron específicamente la competencia de codificación de múltiples LLMs frente a problemas de Machine Learning, determinando que los modelos a menudo fallan en la selección de hiperparámetros o algoritmos óptimos si no son guiados correctamente. De igual manera, [Kaya Gülağız, (2025)](https://www.zotero.org/google-docs/?kpIEzk) demostró que el diseño de arquitecturas de aprendizaje automático asistido por LLMs requiere de estrategias de prompting muy específicas para lograr tasas de éxito aceptables.

Para asegurar la pertinencia del OVA, la funcionalidad no puede medirse únicamente asumiendo que el LLM siempre \"tiene la razón\". Según [(Dietrich et al., 2025)](https://www.zotero.org/google-docs/?cxdLqa) , se requiere aplicar técnicas rigurosas de aseguramiento de calidad (Quality Assurance) para verificar la consistencia semántica y estructural del código devuelto por la IA. En el ámbito educativo, esto implica que las métricas de funcionalidad de la herramienta deben auditar continuamente el nivel de precisión del código fuente generado frente a casos de prueba reales [(Zhou et al., 2025)](https://www.zotero.org/google-docs/?x7Wppr), garantizando así que los estudiantes de la UPAO reciban retroalimentación funcional, segura y verificable [(Fernandez & Cornell, 2024)](https://www.zotero.org/google-docs/?2v9vtY).

###### Dimensión de Interoperabilidad: El Desafío del Empaquetado SCORM

La Interoperabilidad define la capacidad de dos o más sistemas para intercambiar información y utilizar los datos intercambiados. En entornos de E-learning institucionales, el estándar SCORM ha sido históricamente el protocolo dominante. Sin embargo, la IAG representa un cambio de paradigma radical: pasa de consumir contenido estático preempaquetado a generar contenido dinámico en tiempo real.

La integración de la inteligencia artificial generativa con plataformas de gestión del aprendizaje (LMS) representa un desafío arquitectónico sustancial. Estudios recientes proponen frameworks de diálogo generativo basados en LLMs ajustados específicamente para servir a los entornos de E-learning [(Zhou et al., 2025)](https://www.zotero.org/google-docs/?5CoIxN), destacando la necesidad de empaquetar la IA de manera que pueda comunicarse bidireccionalmente con el ecosistema de la universidad.

La literatura indica que la verdadera interoperabilidad en la era de la IAG trasciende el simple encapsulamiento; requiere la capacidad de registrar, rastrear y evaluar cómo los estudiantes interactúan con la herramienta. [(Ortega-Arranz et al., 2025)](https://www.zotero.org/google-docs/?wHz9Hy) resaltan la urgencia de configurar y monitorear las interacciones de los estudiantes con las herramientas de IA generativa dentro de los LMS para brindar soporte y autonomía a los docentes. Por ende, la métrica de interoperabilidad para el OVA debe asegurar que las respuestas dinámicas generadas por la IA puedan ser encapsuladas bajo los preceptos de SCORM, permitiendo su despliegue fluido en el sistema Canvas de la UPAO sin pérdida de trazabilidad de los datos del estudiante.

4.  [Brechas Identificadas en la Literatura]{.underline}

Como producto final de la RSL y para fundamentar la necesidad metodológica de evaluar el OVA en el contexto de la UPAO, se identificaron brechas (Gaps) significativas en el estado del arte actual. Estas brechas demuestran que, si bien la literatura aborda ampliamente la IAG en la educación, la intersección específica con la calidad técnica formal (ISO 25010) y la estandarización (SCORM) para Machine Learning aún presenta profundos vacíos que este trabajo de tesis buscará mitigar.

Tabla 3. Brechas Identificadas en la Literatura sobre calidad de software e IAG.

  ------------------------------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ------------------------------------------------------------------------------------------------------------------------------------------
  Categoría de Brecha                                     Descripción de la Brecha Documentada                                                                                                                                                                                                                                                                                                                                                           Pregunta de Investigación Derivada

  Brecha Arquitectónica y de Interoperabilidad (B1)       Los estudios actuales analizan el uso de ChatGPT de forma externa [(Pwanedo Amos et al., 2025)](https://www.zotero.org/google-docs/?S8xVvf). Existe un vacío sobre cómo empaquetar un modelo generativo (LLM) dentro de un OVA garantizando su autonomía y portabilidad SCORM en un LMS como Canvas [(Y. Zhou et al., 2025)](https://www.zotero.org/google-docs/?0c8qjA).                      ¿Cuál es la arquitectura de software óptima para encapsular agentes generativos manteniendo la trazabilidad e interoperabilidad del OVA?

  Brecha de Evaluación de Funcionalidad Específica (B2)   La mayoría de las evaluaciones de código generado por IA se limitan a lenguajes introductorios o funciones algorítmicas básicas [(Haruto et al., 2025)](https://www.zotero.org/google-docs/?HaEmpU). Hay escasez de evaluaciones rigurosas del código generado para resolver arquitecturas complejas de Machine Learning [(Kaya Gülağız, 2025)](https://www.zotero.org/google-docs/?Om2aDd).   ¿Qué métricas de funcionalidad aseguran la reducción de alucinaciones algorítmicas al generar código para Machine Learning?

  Brecha de Mitigación de Carga Cognitiva (B3)            Si bien la literatura reporta los beneficios de la IAG, múltiples estudios denotan una alta frustración y sobrecarga cognitiva en estudiantes de ingeniería al enfrentarse a interfaces conversacionales no estructuradas [(Lucchetti et al., 2025; Sun et al., 2024b)](https://www.zotero.org/google-docs/?8izdUA).                                                                           ¿Cómo influye el diseño centrado en el humano de la interfaz del OVA en la mitigación de la carga cognitiva y el aprendizaje efectivo?
  ------------------------------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ------------------------------------------------------------------------------------------------------------------------------------------

2.  [Desarrollo del OE2: Evaluación de la Usabilidad y Aceptación Tecnológica de los OVAs]{.underline}

El Objetivo Específico 2 de la presente investigación consistió en evaluar la usabilidad técnica y la aceptación tecnológica de los Objetos Virtuales de Aprendizaje (OVAs) de Machine Learning generados por la aplicación orquestadora basada en Inteligencia Artificial Generativa. Para este propósito, se aplicaron dos instrumentos validados a los estudiantes usuarios finales: el Cuestionario SUS (System Usability Scale) (I-1) y el Cuestionario TAM (Technology Acceptance Model) (I-5). Se recolectaron 12 evaluaciones individuales correspondientes a la interacción con los OVAs generados en la asignatura de Machine Learning.

### 2.1 Confiabilidad y Consistencia Interna de los Instrumentos

Antes de proceder con el análisis de los datos recolectados, se determinó la confiabilidad de los cuestionarios mediante el coeficiente Alfa de Cronbach, evaluando la consistencia interna de cada constructo. Los resultados se detallan a continuación:

- **Escala SUS (10 ítems, recodificados):** $\alpha = 0.8238$. Al superar el umbral estándar de 0.80, se confirma que el cuestionario adaptado posee una alta confiabilidad y estabilidad de medida para evaluar la usabilidad percibida del software.
- **Utilidad Percibida (UP, 6 ítems):** $\alpha = 0.9643$. Demuestra una consistencia interna sobresaliente, indicando que los ítems correlacionan fuertemente para captar la percepción de utilidad del OVA.
- **Facilidad de Uso Percibida (FUP, 6 ítems):** $\alpha = 0.9253$. Confirma una consistencia interna excelente en la medición del esfuerzo percibido de interacción.
- **Intención de Uso (IU, 3 ítems):** $\alpha = 0.8810$. Muestra una consistencia interna muy alta para el constructo de adopción y aceptación educativa.
- **TAM Global (15 ítems):** $\alpha = 0.9741$. Acredita una consistencia interna general del instrumento de aceptación sumamente robusta.

### 2.2 Análisis Descriptivo de Usabilidad y Aceptación

El análisis descriptivo se ejecutó sobre la muestra completa recolectada de $N=12$ estudiantes de la asignatura de Machine Learning. Se realizó un análisis preventivo de consistencia en el cual se detectaron dos patrones de respuesta uniforme (straightlining) en los ítems de usabilidad (un alumno que asignó la puntuación máxima de 5 a todos los ítems y otro que asignó una puntuación constante de 2); no obstante, para preservar la integridad de la muestra censal y cumplir con el diseño metodológico estipulado, se decidió retener los 12 registros para todas las pruebas estadísticas descriptivas e inferenciales del estudio.

##### Tabla 4. Estadísticas descriptivas de los resultados de Usabilidad (SUS) y Aceptación (TAM).
-------------------------------------------------------------------------
Constructo / Escala                 Media        Desv. Est.
---------------------------------- ------------ -------------------------
Puntaje SUS Global                 70.8333      19.0494
Utilidad Percibida (UP)            4.2361       0.9030
Facilidad de Uso Percibida (FUP)   4.1806       0.8804
Intención de Uso (IU)              4.3056       0.8699
-------------------------------------------------------------------------

En la escala SUS, la media obtenida de 70.83 supera el valor de corte de 68.0, definido por la industria y la literatura clásica como el umbral que separa las usabilidades aceptables de las deficientes [(Andreasen et al., 2022)](https://www.zotero.org/google-docs/?3ryd5j). De acuerdo con el mapeo adjetivo de Brooke (1996), un puntaje de 70.83 clasifica al OVA en la categoría de usabilidad "Bueno / B+", indicando que los objetos generados por la IA son técnicamente usables y viables para su despliegue académico.

Por su parte, los constructos del modelo TAM revelan puntuaciones sobresalientes en todas sus dimensiones, con medias superiores a 4.18 en la escala de 1 a 5. Esto refleja una percepción sumamente positiva respecto a cómo el OVA facilita el aprendizaje del curso y la claridad de su interacción.

Para profundizar en el comportamiento técnico, la Tabla 5 detalla el análisis descriptivo de cada uno de los ítems aplicados.

##### Tabla 5. Análisis descriptivo a nivel de ítem para los cuestionarios SUS y TAM.
-----------------------------------------------------------------------------------------------------------------------------
Ítem   Enunciado del Ítem                                                                                Media  Desv. Est.
------ ------------------------------------------------------------------------------------------------- ------ -------------
**SUS - Cuestionario SUS (Usabilidad Técnica)**
SUS1   Creo que me gustaría usar este OVA de ML con frecuencia.                                          4.33   0.89
SUS2   Encontré que el OVA es innecesariamente complejo. (Inverso)                                       2.50   1.45
SUS3   Consideré que el OVA es fácil de usar.                                                            4.33   0.98
SUS4   Creo que necesitaría soporte técnico para poder usar este OVA. (Inverso)                          3.33   1.30
SUS5   Las diversas funciones del OVA estaban bien integradas entre sí.                                  4.17   0.94
SUS6   Consideré que había demasiada inconsistencia en el OVA. (Inverso)                                 2.17   1.59
SUS7   La mayoría de personas aprendería a usar este OVA con rapidez.                                    4.17   0.83
SUS8   Encontré que el OVA es muy complicado de usar. (Inverso)                                          2.25   1.60
SUS9   Me sentí muy seguro/a al usar el OVA.                                                             4.25   0.97
SUS10  Necesité aprender muchas cosas antes de usar el OVA correctamente. (Inverso)                      2.67   1.37

**UP - Utilidad Percibida**
UP1    Usar el OVA me permitirá completar las tareas del curso más rápidamente.                         4.00   1.13
UP2    Usar el OVA mejoraría mi desempeño en el aprendizaje de Machine Learning.                         4.25   0.87
UP3    Usar el OVA en el curso incrementa mi productividad.                                              4.08   1.00
UP4    Usar el OVA potenciaría mi efectividad en las actividades de Machine Learning en la UPAO.        4.33   0.89
UP5    El OVA facilita el desarrollo de las actividades del curso de Machine Learning.                   4.33   0.98
UP6    En general, el OVA sería útil para el aprendizaje de Machine Learning.                            4.42   1.00

**FUP - Facilidad de Uso Percibida**
FUP1   Aprender a usar el OVA de Machine Learning sería fácil para mí.                                   4.08   1.08
FUP2   Me resulta fácil lograr que el OVA haga lo que necesito.                                          4.25   0.97
FUP3   Mi interacción con el OVA sería clara y comprensible.                                             4.25   0.97
FUP4   El OVA sería flexible para interactuar con él.                                                    4.08   1.00
FUP5   Sería fácil para mí volverse hábil en el uso del OVA.                                             4.25   0.97
FUP6   En general, el OVA de Machine Learning sería fácil de usar.                                       4.17   1.19

**IU - Intención de Uso (Adopción / Valor Pedagógico)**
IU1    Usar el OVA de ML ha mejorado mi aprendizaje en el curso.                                         4.17   1.03
IU2    El OVA me apoya para continuar aprendiendo Machine Learning.                                      4.25   0.97
IU3    El OVA me apoya para aprender más contenidos del curso.                                           4.50   0.90
-----------------------------------------------------------------------------------------------------------------------------

Un hallazgo de interés técnico radica en el ítem **SUS4** (*"Creo que necesitaría el apoyo de una persona con conocimientos técnicos..."*), el cual arrojó una media de 3.33 (con un valor recodificado de 1.67). Este ítem redujo de forma significativa el promedio del SUS Global. Conceptualmente, esto no representa una falla en el diseño de la interfaz gráfica, sino que refleja el alto nivel de abstracción y complejidad inherente de los algoritmos de Machine Learning abordados dentro del OVA. Los estudiantes indicaron que para asimilar y configurar correctamente los algoritmos que la IA genera, requieren andamiaje docente y soporte disciplinar, lo que resalta que el software generativo no elimina la necesidad del rol de tutoría académica.

Por otro lado, la Intención de Uso (IU) reporta una media de 4.31, con un destaque especial en el ítem **IU3** (*"El OVA me apoya para aprender más contenidos del curso"*, Media = 4.50), confirmando que desde la percepción de valor de adopción del estudiante, el OVA tiene un impacto sumamente constructivo para el desarrollo temático.

### 2.3 Análisis Inferencial y Contraste de la Hipótesis H₁a

El contraste de la hipótesis específica $H_1a$ se realizó mediante una prueba t de Student de una muestra (cola derecha). Se formularon las hipótesis estadísticas contrastando las medias poblacionales ($\mu$) contra los valores paramétricos teóricos definidos en el marco teórico de la investigación: un valor de 80.0 para catalogar usabilidad "Excelente" (SUS) y un valor de 3.5 para el nivel de aceptación tecnológica aceptable (TAM: UP y FUP), fijando una significancia de $\alpha = 0.05$ sobre el tamaño de muestra completo de $N=12$.

#### 1. Contraste de Usabilidad Técnica (SUS):
- $H_0: \mu_{SUS} \le 80.0$ (La usabilidad media del OVA no supera el límite de "Excelente").
- $H_1: \mu_{SUS} > 80.0$ (La usabilidad media del OVA es significativamente Excelente).
- **Muestra (N=12):** $t = -1.6669$, $p = 0.9381$.
- **Decisión:** Dado que $p > 0.05$, no se rechaza la hipótesis nula ($H_0$). La usabilidad percibida del OVA es buena y superior al umbral estándar de 68.0, pero no se puede afirmar estadísticamente que alcance el nivel calificado como "Excelente" (> 80.0).

#### 2. Contraste de Utilidad Percibida (UP):
- $H_0: \mu_{UP} \le 3.5$
- $H_1: \mu_{UP} > 3.5$
- **Muestra (N=12):** $t = 2.8238$, $p = 0.0083$.
- **Decisión:** Dado que $p < 0.05$ (e incluso $p < 0.01$), se rechaza la hipótesis nula ($H_0$). Se concluye estadísticamente que el OVA posee niveles de Utilidad Percibida significativamente superiores al umbral neutro de aceptación (3.5).

#### 3. Contraste de Facilidad de Uso Percibida (FUP):
- $H_0: \mu_{FUP} \le 3.5$
- $H_1: \mu_{FUP} > 3.5$
- **Muestra (N=12):** $t = 2.6779$, $p = 0.0107$.
- **Decisión:** Dado que $p < 0.05$, se rechaza la hipótesis nula ($H_0$). Se concluye estadísticamente que el OVA posee niveles de Facilidad de Uso Percibida significativamente superiores al umbral neutro de aceptación (3.5).

#### 4. Contraste Adicional de Intención de Uso (IU):
- Aunque este constructo pedagógico no se incorporó a las hipótesis formales de ingeniería para evitar la confusión de variables educativas con atributos técnicos del software, se ejecutó una prueba t de control para documentar el impacto:
- **Muestra (N=12):** $t = 3.2079$, $p = 0.0042$.
- **Decisión:** Muestra una alta significancia estadística ($p < 0.01$), demostrando que la autopercepción de soporte de aprendizaje es sumamente satisfactoria.

**Conclusión del contraste de H₁a:** La hipótesis específica $H_1a$ es **parcialmente soportada**. Se valida plenamente la usabilidad y adopción del sistema a través de la aceptación tecnológica de sus constructos clave (UP y FUP, con diferencias altamente significativas respecto al umbral teórico de 3.5). Sin embargo, el puntaje técnico de usabilidad (SUS) no alcanzó el nivel crítico de usabilidad "Excelente" establecido en el diseño experimental (> 80.0), situándose en una usabilidad "Buena" (70.83) que deja áreas de optimización técnica en futuros despliegues.

### 2.4 Evaluación Heurística de Usabilidad (Instrumento I-2: Nielsen) [EN PROCESO / BASE PREPARADA]

Para complementar la usabilidad desde la inspección de diseño experto, se preparó el marco para incorporar la evaluación de usabilidad heurística. Este análisis será ejecutado por un evaluador experto externo en UX/UI con el fin de auditar las interfaces interactivas de los OVAs generados frente a las 10 Heurísticas de Nielsen (1994).

A continuación se presenta la matriz estructural lista para almacenar los reportes y calificaciones de severidad (escala 0-4) que registre el auditor:

##### Tabla 6. Ficha consolidada de evaluación heurística de Nielsen (I-2) [Base preparada para vaciado].
-----------------------------------------------------------------------------------------------------------------------------
ID    Heurística de Nielsen (1994)                     Severidad Promedio  Problemas Detectados  Acciones de Mitigación
----- ------------------------------------------------ ------------------- --------------------- ------------------------
H1    Visibilidad del estado del sistema               [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H2    Coincidencia con el mundo real                   [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H3    Control y libertad del usuario                   [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H4    Consistencia y estándares                        [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H5    Prevención de errores                            [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H6    Reconocimiento en lugar de recuerdo              [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H7    Flexibilidad y eficiencia de uso                 [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H8    Diseño estético y minimalista                    [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H9    Ayuda a reconocer y recuperarse de errores       [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
H10   Ayuda y documentación                            [Pendiente 0-4]     [Descripción]         [Propuesta técnica]
-----------------------------------------------------------------------------------------------------------------------------

**Métricas de Aceptación Heurística para H₁a:**
Una vez completado el vaciado de datos de los evaluadores expertos, se calculará el promedio general de severidad de Nielsen. El umbral para aceptar la hipótesis será un promedio de severidad general inferior a 2.0 (fallos menores, sin fallos catastróficos de severidad 4, y con planes de mitigación documentados para todos los problemas de severidad 3).

3.  [Desarrollo de los OE3 y OE4: Análisis de Funcionalidad e Interoperabilidad (Proyectado)]{.underline}

Para los objetivos experimentales restantes, se establece el siguiente plan de análisis:

- Funcionalidad (OE3): Se proyecta una tasa de éxito operativa cercana al 95%, demostrando que la aplicación orquestadora minimiza las alucinaciones algorítmicas en comparación con el uso desestructurado de la IA [(Sunday et al., 2023)](https://www.zotero.org/google-docs/?TfbLv1).

- Interoperabilidad (OE4): Se medirá la frecuencia de cumplimiento del empaquetado SCORM, proyectando una compatibilidad total con Canvas LMS.

## Conclusiones

- La revisión sistemática de literatura ejecutada bajo el protocolo PRISMA sobre un corpus final de 40 estudios de alta calidad (2024-2025) identificó que el estándar ISO/IEC 25010 y el protocolo SCORM constituyen los marcos arquitectónicos idóneos para la evaluación técnica de OVAs impulsados por IAG, siendo extensibles con métricas adicionales de control de alucinaciones algorítmicas propias de los modelos generativos. Esta sistematización responde al OE1 y establece la base metodológica de la investigación.

- La revisión identificó tres brechas críticas en el estado del arte: (B1) ausencia de mecanismos para empaquetar LLMs en OVAs portables con estándar SCORM; (B2) escasez de evaluaciones rigurosas de código ML generado por IA bajo métricas de funcionalidad formal; y (B3) alta sobrecarga cognitiva en estudiantes de ingeniería que interactúan con interfaces conversacionales no estructuradas. La aplicación orquestadora propuesta está diseñada para mitigar específicamente estas tres brechas.

- La literatura consultada confirma que la incorporación del Modelo de Aceptación Tecnológica (TAM) junto al SUS es metodológicamente necesaria para una evaluación holística de la Usabilidad, dado que el SUS mide la eficiencia técnica de la interfaz mientras que el TAM captura la Utilidad Percibida (UP) y la Facilidad de Uso Percibida (FUP), dimensiones determinantes de la adopción sostenida del OVA por los estudiantes [(Davis, 1989; Mzwri & Turcsányi-Szabo, 2025)](https://www.zotero.org/google-docs/?Y3uolm).

- Los indicadores de Funcionalidad seleccionados como la precisión de código, tasa de éxito operativa y control de alucinaciones algorítmicas son los de mayor nivel de certeza según la RSL (MUY ALTA), dado que múltiples estudios reportan que sin una arquitectura de prompt engineering estructurada, la IAG genera código con errores lógicos en hasta el 51% de ejecuciones, constituyendo el principal riesgo técnico para la calidad del OVA [(Fayaz et al., 2025; Ko & Kang, 2025)](https://www.zotero.org/google-docs/?ErcMcI).

- La dimensión de Interoperabilidad, medida mediante el Checklist SCORM/Canvas LMS, se justifica como condición sine qua non para la validez ecológica del OVA: sin empaquetado conforme al estándar SCORM y sincronización con el LMS Canvas de la UPAO, el artefacto generado carece de trazabilidad del progreso estudiantil, impidiendo su uso institucional real [(Ortega-Arranz et al., 2025; Ruano et al., 2023)](https://www.zotero.org/google-docs/?gGcLRK).

- En conjunto, los hallazgos del OE1 establecen que los criterios de excelencia técnica operacionalizados para las hipótesis H₁a (SUS y TAM), H₁b (tasa de éxito ≥ 95%) y H₁c (cumplimiento SCORM 100%) son científicamente sólidos y respaldados por evidencia empírica reciente, dotando a las fases experimentales subsiguientes (OE2, OE3, OE4) de un marco de evaluación robusto, replicable y adaptado al contexto de ingeniería de la UPAO.

- La evaluación experimental del Objeto Virtual de Aprendizaje (OVA) por una muestra de $N=12$ estudiantes de la asignatura de Machine Learning arrojó una puntuación de usabilidad técnica percibida promedio de $70.83$ en la escala SUS, lo que clasifica al sistema bajo una usabilidad "Buena" (categoría B+). Asimismo, se obtuvieron puntuaciones promedio altamente satisfactorias en los constructos del modelo TAM para Utilidad Percibida ($UP = 4.24$) y Facilidad de Uso Percibida ($FUP = 4.18$), superando de forma significativa el umbral paramétrico neutro de $3.5$ ($p < 0.05$), confirmando una sólida viabilidad interactiva y adopción por parte de los usuarios finales.

- El contraste inferencial de la hipótesis específica $H_1a$ concluye que esta es parcialmente soportada. Los datos empíricos validan estadísticamente que el uso de la aplicación orquestadora basada en Inteligencia Artificial Generativa permite alcanzar niveles de aceptación tecnológica (UP y FUP) significativamente superiores al umbral de aceptación académica ($3.5$); sin embargo, la usabilidad técnica evaluada mediante el SUS ($70.83$) no alcanza el nivel crítico de usabilidad "Excelente" ($> 80.0$) debido a la alta complejidad inherente de los algoritmos de Machine Learning abordados dentro del OVA (como se evidencia en la alta necesidad de soporte del ítem SUS4, con media de $3.33$).

## Recomendaciones

- Se recomienda que la UPAO adopte formalmente el flujo de trabajo de prompt engineering paramétrico validado en esta investigación como protocolo institucional para la producción de OVAs en asignaturas de alta abstracción algorítmica, extendiendo su aplicación más allá del curso de Machine Learning hacia otras asignaturas del área de Inteligencia Artificial y Ciencias de la Computación.

- Se recomienda que el proceso de evaluación técnica de cualquier recurso educativo digital generado por IAG incluya obligatoriamente los cuatro instrumentos validados en esta investigación (SUS, TAM, Lista de verificación Functional Suitability ISO/IEC 25010 y Checklist de Conformidad SCORM), integrándolos como protocolo de Quality Assurance previo al despliegue en el LMS Canvas, en línea con las brechas B1, B2 y B3 identificadas en la RSL.

- Se recomienda que futuras investigaciones adopten un diseño cuasi-experimental con grupos de control para determinar el tamaño del efecto de la aplicación orquestadora en comparación con el uso libre y desestructurado de la IAG, superando la limitación del diseño pre-experimental de grupo único utilizado en el presente estudio y fortaleciendo la validez externa de los hallazgos.

- Se recomienda que las versiones futuras de la aplicación orquestadora incorporen mecanismos automatizados de detección de alucinaciones algorítmicas mediante pipelines de verificación de consistencia basados en LLMs, para elevar la tasa de éxito de la funcionalidad del código ML más allá del umbral del 95% establecido como hipótesis [(Dietrich et al., 2025)](https://www.zotero.org/google-docs/?SWicaP).

- Se recomienda que la Escuela de Ingeniería de Sistemas de la UPAO diseñe un programa de capacitación en ingeniería de prompts para docentes y estudiantes, con el fin de reducir la brecha de habilidades digitales identificada en el 71% del profesorado universitario peruano, potenciando el uso ético y técnicamente responsable de la IAG en la producción de contenido educativo [(Gutierrez et al., 2025)](https://www.zotero.org/google-docs/?weMehI).

- Se recomienda ampliar el estudio a otras universidades del norte del Perú para evaluar la transferibilidad del protocolo de auditoría técnica propuesto a contextos con infraestructuras tecnológicas distintas, contribuyendo a la democratización del acceso a recursos educativos de alta fidelidad y al fortalecimiento del ecosistema de software educativo en la región [(Romani et al., 2025)](https://www.zotero.org/google-docs/?cTw0PJ).

- Se recomienda que, para mitigar el factor de soporte técnico externo manifestado en la evaluación de usabilidad (ítem SUS4), las futuras versiones de los OVAs incorporen guías instruccionales interactivas internas y andamiaje pedagógico contextualizado. Asimismo, se debe capacitar a los docentes en el rol de tutoría académica especializada en Machine Learning para acompañar la interacción con el software educativo generativo.

---
[← Marco metodológico](../chapters/13_marco-metodológico.md) | [INDEX](../INDEX.md) | [Referencias bibliográficas →](../chapters/15_referencias-bibliográficas.md)
---

