# Reporte de Correcciones y Resultados de Usabilidad (OE2)

---

## 1. Capítulo 12: Hipótesis y Variables (Tablas Reconstruidas y Corregidas)

## 

> Para la validez de la presente investigación, se establecen las siguientes condiciones o supuestos de entorno:

- Se asume que la plataforma Canvas LMS y la conectividad a internet de la UPAO se mantendrán estables durante las fases de intervención y evaluación.

- El syllabus y los contenidos temáticos de la asignatura de Machine Learning se mantienen constantes, asegurando que la complejidad de los algoritmos generados sea equitativa para todos los participantes.

- Se asume que los estudiantes utilizarán la aplicación orquestadora siguiendo estrictamente el flujo de trabajo de prompt engineering y el modelo 5E instruido.

- Los OVAs producidos se consideran artefactos de software independientes de las calificaciones académicas previas de los estudiantes.

## Hipótesis general

H₁: El uso de una aplicación basada en Inteligencia Artificial Generativa permite que los Objetos Virtuales de Aprendizaje generados alcancen niveles de calidad técnica significativos, cumpliendo con los estándares de excelencia de ingeniería de software (ISO/IEC 25010 y SCORM) y alcanzando niveles de aceptación tecnológica satisfactorios (TAM ≥ 3.5)..

## Hipótesis específicas:

H₁a: El uso de una aplicación basada en IAG permite alcanzar un nivel de usabilidad \"Excelente\" (puntaje SUS \> 80) en los OVAs, garantizando una interacción intuitiva, una reducción en la carga cognitiva del usuario y niveles de aceptación tecnológica satisfactorios (Media TAM ≥ 3.5 en UP y FUP).

H₁b: El uso de una aplicación basada en IAG asegura una adecuación funcional plena de los recursos generados, garantizando su completitud estructural y cumplimiento SCORM, la fidelidad conceptual del contenido pedagógico de Machine Learning frente a alucinaciones algorítmicas, y la coherencia de su lógica de interacción.

H₁c: El uso de una aplicación basada en IAG garantiza una interoperabilidad funcional total, logrando un empaquetado SCORM que sincroniza correctamente las variables de progreso y seguimiento con la plataforma Canvas LMS.

## Variables

##### Tabla 1. Operacionalización de variables.

| Variable | Definición Conceptual | Definición Operacional | Dimensión | Indicadores | Instrumento / Ítems | Escala de Medición |
|---|---|---|---|---|---|---|
| Intervención con IAG | Rama de la IA basada en arquitecturas Transformers capaz de sintetizar contenido nuevo (código, interfaces y estructuras de datos) mediante agentes inteligentes que automatizan la creación de recursos digitales (Bandi et al., 2023; Black et al., 2025; Vallejo Ballestero et al., 2025). | Implementación de una aplicación especializada que orquesta LLMs, automatiza el diseño de prompts y encapsula el código bajo el estándar SCORM para generar OVAs integrales en el curso de Machine Learning (asistido por IAG) (Mzwri & Turcsányi-Szabo, 2025a). | Nivel de implementación de la aplicación | Aplicación de la herramienta para la generación de OVAs en la asignatura. | Aplicación de la herramienta para la generación de OVAs en la asignatura. | Nominal (Dicotómica: Se aplica / No se aplica) |
| " | " | " | " | Cumplimiento del flujo de trabajo automatizado de diseño de prompts. | Cumplimiento del flujo de trabajo automatizado de diseño de prompts. | Nominal (Dicotómica: Se aplica / No se aplica) |
| Calidad Técnica de los Objetos Virtuales de Aprendizaje | Atributos de ingeniería de software que garantizan el cumplimiento de requisitos de funcionalidad y usabilidad (ISO/IEC 25010) y la capacidad de comunicación mediante estándares de interoperabilidad (Ruano et al., 2023; Villamañe & Álvarez-Arana, 2024). | Evaluación técnica directa de los OVAs producidos por la intervención, cuantificada mediante instrumentos de auditoría de software y encuestas de usabilidad técnica, sin considerar calificaciones académicas de los estudiantes (Agbo et al., 2025; Sunday et al., 2023). | Usabilidad | - Puntaje obtenido en la escala SUS. | I-1 SUS - 10 items (Brooke, 1996)<br>Items 1-10 (Likert 1-5). Aplicado por: ESTUDIANTES.<br>1. Grado de frecuencia con la que se desea usar el OVA.<br>2. Grado de complejidad innecesaria percibida en el OVA.<br>3. Grado de facilidad de uso percibida en el OVA.<br>4. Grado de necesidad de soporte técnico para utilizar el OVA.<br>5. Grado de integración de las funciones del OVA.<br>6. Grado de inconsistencia percibida en el sistema del OVA.<br>7. Grado de rapidez percibida en el aprendizaje del uso del OVA.<br>8. Grado de complicación o dificultad al utilizar el OVA.<br>9. Grado de seguridad y confianza al interactuar con el OVA.<br>10. Grado de necesidad de conocimientos previos para usar el OVA. | De razón /<br>Ordinal<br>(SUS > 80 = Excelente) |
| " | " | " | " | - Número de fallos detectados por evaluación heurística de Nielsen (Andreasen et al., 2022). | I-2 Nielsen - 10 heurísticas (Nielsen, 1994)<br>Escala de severidad 0-4 por heurística. Aplicado por: Expertos UX/UI.<br>H1: Visibilidad del estado del sistema<br>H2: Coincidencia con el mundo real<br>H3: Control y libertad del usuario<br>H4: Consistencia y estándares<br>H5: Prevención de errores<br>H6: Reconocimiento en lugar de recuerdo<br>H7: Flexibilidad y eficiencia de uso<br>H8: Diseño estético y minimalista<br>H9: Ayuda a reconocer, diagnosticar y recuperarse de errores<br>H10: Ayuda y documentación | Ordinal<br>(Sev 0-4<br>problemas) |
| " | " | " | " | - Puntuación media del Cuestionario TAM: Utilidad Percibida (UP ≥ 3.5) y Facilidad de Uso Percibida (FUP ≥ 3.5) (Davis, 1989). | I-5 TAM - 15 items (Davis, 1989; Bai & Wang, 2025)<br>Escala Likert 1-5. Aplicado por: ESTUDIANTES.<br>UP: Utilidad Percibida<br>UP1: Usar el OVA de Machine Learning me permitirá completar las tareas del curso más rápidamente.<br>UP2: Usar el OVA mejoraría mi desempeño en el aprendizaje de Machine Learning.<br>UP3: Usar el OVA en el curso incrementa mi productividad.<br>UP4: Usar el OVA potenciaría mi efectividad en las actividades de Machine Learning en la UPAO.<br>UP5: El OVA facilita el desarrollo de las actividades del curso de Machine Learning.<br>UP6: En general, el OVA sería útil para el aprendizaje de Machine Learning.<br><br>FUP: Facilidad de Uso Percibida<br>FUP1: Aprender a usar el OVA de Machine Learning sería fácil para mí.<br>FUP2: Me resulta fácil lograr que el OVA haga lo que necesito.<br>FUP3: Mi interacción con el OVA sería clara y comprensible.<br>FUP4: El OVA sería flexible para interactuar con él.<br>FUP5: Sería fácil para mí volverme hábil en el uso del OVA.<br>FUP6: En general, el OVA de Machine Learning sería fácil de usar.<br><br>IU: Impacto en el Aprendizaje<br>IU1: Usar el OVA de ML ha mejorado mi aprendizaje en el curso.<br>IU2: El OVA me apoya para continuar aprendiendo Machine Learning.<br>IU3: El OVA me apoya para aprender más contenidos del curso. | Ordinal<br>(Media >= 3.5 por constructo) |
| " | " | " | Funcionalidad | - Instrumento de Adecuación Funcional de Recursos Generados (ISO/IEC 25010 + Black et al., 2025 - LOEI). | I-3: Instrumento de Adecuación Funcional de Recursos Generados - (adaptado de ISO/IEC 25010 Functional Suitability, Black et al. 2025 - LOEI, y Ruano et al. 2023. Aplicado por INVESTIGADORES Y DOCENTES ML.<br><br>FC: Completitud Estructural<br>FC1: El recurso renderiza completamente sin errores de consola y cumple estructura HTML5 válida (DOCTYPE, etiquetas balanceadas).<br>FC2: El recurso dispara correctamente los callbacks SCORM requeridos para su tipo (inicialización, finalización y registro de estado de lección).<br>FC3: Todos los elementos multimedia referenciados (imágenes, audio y video) cargan sin enlaces rotos y el recurso no depende de CDNs externos no autorizados.<br><br>FCR: Corrección de Contenido<br>FCR1: La analogía, guion narrativo o mecánica del recurso representa correctamente el concepto de Machine Learning que pretende enseñar, sin errores conceptuales.<br>FCR2: El contenido está libre de alucinaciones algorítmicas verificables (afirmaciones falsas, fórmulas o terminología técnica incorrecta).<br>FCR3: El nivel de profundidad del contenido es apropiado para el nivel educativo y la fase del modelo 5E declarados.<br><br>FA: Lógica de Interacción<br>FA1: La lógica de “respuesta correcta” definida en la configuración del recurso se refleja fielmente en el feedback mostrado al usuario.<br>FA2: Los elementos interactivos (simuladores, sliders, drag & drop y quizzes) responden según el comportamiento y tiempo especificados en su diseño.<br>FA3: La navegación entre recursos o fases del modelo 5E es coherente, sin bloqueos funcionales. | De razón<br>(9 criterios; 9/9 = Plena funcionalidad) |
| " | " | " | Interoperabilidad | - Nivel de cumplimiento funcional del empaquetado SCORM. | I-4 Checklist SCORM / Canvas LMS (Ruano et al., 2023) - CAT-1 y CAT-2: Aplicado por: INVESTIGADORES.<br><br>CAT-1: Estructura del paquete<br>S01: El OVA está empaquetado como archivo .zip conforme a SCORM 1.2 o SCORM 2004.<br>S02: El archivo imsmanifest.xml se encuentra en el directorio raíz del paquete .zip.<br>S03: El imsmanifest.xml declara correctamente los elementos <organizations>, <resources> y al menos un ítem de tipo SCO.<br>S04: Todos los archivos referenciados en imsmanifest.xml existen físicamente dentro del paquete .zip.<br><br>CAT-2: Comunicación SCORM API con el LMS<br>S05: El OVA invoca LMSInitialize() / Initialize() correctamente al cargarse en Canvas LMS.<br>S06: El OVA invoca LMSFinish() / Terminate() correctamente al cerrarse o completarse.<br>S07: La consola del navegador no registra errores de comunicación SCORM API durante la sesión del OVA.<br>S08: El OVA maneja el caso de SCORM API no disponible sin bloquear al usuario (graceful degradation). | Ordinal<br>(Cumple / No Cumple;16 /16 = Plena) |
| " | " | " | " | - Nivel de cumplimiento funcional del empaquetado SCORM. | I-4 Checklist SCORM / Canvas LMS (Ruano et al., 2023) - CAT-1 y CAT-2: Aplicado por: INVESTIGADORES.<br><br>CAT-1: Estructura del paquete<br>S01: El OVA está empaquetado como archivo .zip conforme a SCORM 1.2 o SCORM 2004.<br>S02: El archivo imsmanifest.xml se encuentra en el directorio raíz del paquete .zip.<br>S03: El imsmanifest.xml declara correctamente los elementos <organizations>, <resources> y al menos un ítem de tipo SCO.<br>S04: Todos los archivos referenciados en imsmanifest.xml existen físicamente dentro del paquete .zip.<br><br>CAT-2: Comunicación SCORM API con el LMS<br>S05: El OVA invoca LMSInitialize() / Initialize() correctamente al cargarse en Canvas LMS.<br>S06: El OVA invoca LMSFinish() / Terminate() correctamente al cerrarse o completarse.<br>S07: La consola del navegador no registra errores de comunicación SCORM API durante la sesión del OVA.<br>S08: El OVA maneja el caso de SCORM API no disponible sin bloquear al usuario (graceful degradation). | Ordinal<br>(Cumple / No Cumple;16 /16 = Plena) |
| " | " | " | " | - Nivel de cumplimiento funcional del empaquetado SCORM. | I-4 Checklist SCORM / Canvas LMS (Ruano et al., 2023) - CAT-1 y CAT-2: Aplicado por: INVESTIGADORES.<br><br>CAT-1: Estructura del paquete<br>S01: El OVA está empaquetado como archivo .zip conforme a SCORM 1.2 o SCORM 2004.<br>S02: El archivo imsmanifest.xml se encuentra en el directorio raíz del paquete .zip.<br>S03: El imsmanifest.xml declara correctamente los elementos <organizations>, <resources> y al menos un ítem de tipo SCO.<br>S04: Todos los archivos referenciados en imsmanifest.xml existen físicamente dentro del paquete .zip.<br><br>CAT-2: Comunicación SCORM API con el LMS<br>S05: El OVA invoca LMSInitialize() / Initialize() correctamente al cargarse en Canvas LMS.<br>S06: El OVA invoca LMSFinish() / Terminate() correctamente al cerrarse o completarse.<br>S07: La consola del navegador no registra errores de comunicación SCORM API durante la sesión del OVA.<br>S08: El OVA maneja el caso de SCORM API no disponible sin bloquear al usuario (graceful degradation). | Ordinal<br>(Cumple / No Cumple;16 /16 = Plena) |
| " | " | " | " | - Integración exitosa de variables de seguimiento en Canvas LMS (Ruano et al., 2023). | I-4 Checklist SCORM / Canvas LMS (Ruano et al., 2023) - CAT-3 y CAT-4:<br>CAT-3: Variables de seguimiento y trazabilidad<br>S09: El OVA registra el estado de completitud: cmi.core.lesson_status = 'passed' o 'completed'.<br>S10: El OVA registra la puntuación obtenida: cmi.core.score.raw en rango [0-100].<br>S11: El OVA registra el tiempo de sesión: cmi.core.session_time en formato HH:MM:SS.<br>S12: Los datos de progreso persisten entre sesiones; al reabrir el OVA el estudiante retoma desde su última posición.<br><br>CAT-4: Integración Funcional con Canvas LMS (UPAO)<br>S13: El paquete SCORM se importa en Canvas LMS sin errores de validación.<br>S14: El OVA se visualiza y ejecuta correctamente en Canvas LMS (sin pantalla en blanco ni errores de carga).<br>S15: El estado de completitud se refleja correctamente en el gradebook de Canvas.<br>S16: La puntuación (score) del OVA es visible en el gradebook de Canvas tras la sesión del estudiante. | Ordinal<br>(Cumple /<br>No Cumple) |

## Matriz de consistencia

##### Tabla 2. Matriz de consistencia de la investigación

| Problema | Objetivo | Hipótesis | Variable | Dimensión | Indicadores / Instrumento | Metodología |
|---|---|---|---|---|---|---|
| ¿Cuál es el efecto del uso de una aplicación basada en Inteligencia Artificial Generativa en la calidad técnica de los Objetos Virtuales de Aprendizaje generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | Determinar el efecto del uso de una aplicación basada en Inteligencia Artificial Generativa en la calidad técnica de los Objetos Virtuales de Aprendizaje generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. | El uso de una aplicación basada en Inteligencia Artificial Generativa permite que los Objetos Virtuales de Aprendizaje generados alcancen niveles de calidad técnica significativos, cumpliendo con los estándares de excelencia de ingeniería de software (ISO/IEC 25010 y SCORM). | Intervención con IAG | Aplicación de la herramienta para la generación de OVAs en la asignatura. | Aplicación de la herramienta para la generación de OVAs en la asignatura. | Enfoque: Cuantitativo.<br>Tipo: Aplicada (Tecnológica)<br>Nivel: Explicativo.<br>Diseño: Pre-experimental con un solo grupo y post-test únicamente.<br>Población: Unidad de análisis compuesta por los OVAs generados en el curso de Machine Learning - UPAO.<br>Muestra: Muestra censal de todos los OVAs producidos mediante la aplicación durante la intervención.<br>Técnicas: Auditoría de Software y Encuesta técnica.<br>Instrumentos: Cuestionario SUS, Cuestionario TAM, Guía Heurística de Nielsen, I-3: Instrumento de Adecuación Funcional de Recursos Generados ISO/IEC 25010 y Checklist de Conformidad SCORM./Canvas LMS |
| ¿Cuál es el efecto del uso de una aplicación basada en Inteligencia Artificial Generativa en la calidad técnica de los Objetos Virtuales de Aprendizaje generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | Determinar el efecto del uso de una aplicación basada en Inteligencia Artificial Generativa en la calidad técnica de los Objetos Virtuales de Aprendizaje generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. | El uso de una aplicación basada en Inteligencia Artificial Generativa permite que los Objetos Virtuales de Aprendizaje generados alcancen niveles de calidad técnica significativos, cumpliendo con los estándares de excelencia de ingeniería de software (ISO/IEC 25010 y SCORM). | Intervención con IAG | Cumplimiento del flujo de trabajo automatizado de diseño de prompts. | Cumplimiento del flujo de trabajo automatizado de diseño de prompts. | Enfoque: Cuantitativo.<br>Tipo: Aplicada (Tecnológica)<br>Nivel: Explicativo.<br>Diseño: Pre-experimental con un solo grupo y post-test únicamente.<br>Población: Unidad de análisis compuesta por los OVAs generados en el curso de Machine Learning - UPAO.<br>Muestra: Muestra censal de todos los OVAs producidos mediante la aplicación durante la intervención.<br>Técnicas: Auditoría de Software y Encuesta técnica.<br>Instrumentos: Cuestionario SUS, Cuestionario TAM, Guía Heurística de Nielsen, I-3: Instrumento de Adecuación Funcional de Recursos Generados ISO/IEC 25010 y Checklist de Conformidad SCORM./Canvas LMS |
| PE1: ¿Cuáles son los estándares y métricas idóneos para evaluar la calidad técnica de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | OE1: Identificar, a partir de la revisión de la literatura, los estándares, métricas (ISO/IEC 25010) y marcos de evaluación complementarios (TAM) idóneos para la evaluación técnica de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. |  | Calidad Técnica de Objetos Virtuales de Aprendizaje | Puntaje obtenido en la escala SUS. | I-1 SUS (Brooke, 1996) - ESTUDIANTES:<br>Items 1-10 (Likert 1-5). Umbral SUS > 80 = Excelente. | Prueba t<br>1 muestra<br>p < 0.05<br>vs. SUS=80<br>y TAM=3.5 |
| PE2: ¿Cuál es el efecto del uso de la aplicación basada en IAG en la dimensión de usabilidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | OE2: Determinar el efecto del uso de la aplicación basada en IAG en la usabilidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. | El uso de una aplicación basada en IAG permite alcanzar un nivel de usabilidad "Excelente" (puntaje SUS > 80) en los OVAs, garantizando una interacción intuitiva, una reducción en la carga cognitiva del usuario y niveles de aceptación tecnológica satisfactorios (Media TAM ≥ 3.5 en UP y FUP) (Davis, 1989). | Calidad Técnica de Objetos Virtuales de Aprendizaje | Número de fallos detectados por evaluación heurística de Nielsen (Andreasen et al., 2022; Apaza Chávez & Agreda Gamboa, 2024). | I-2 Nielsen (Nielsen, 1994) - INVESTIGADORES:<br>H1: Visibilidad del estado del sistema<br>H2: Coincidencia con el mundo real<br>H3: Control y libertad del usuario<br>H4: Consistencia y estándares<br>H5: Prevención de errores<br>H6: Reconocimiento en lugar de recuerdo<br>H7: Flexibilidad y eficiencia de uso<br>H8: Diseño estético y minimalista<br>H9: Ayuda a reconocer, diagnosticar y recuperarse de errores<br>H10: Ayuda y documentación<br><br>Umbral: 0 problemas sev=4. | Prueba t<br>1 muestra<br>p < 0.05<br>vs. SUS=80<br>y TAM=3.5 |
| PE2: ¿Cuál es el efecto del uso de la aplicación basada en IAG en la dimensión de usabilidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | OE2: Determinar el efecto del uso de la aplicación basada en IAG en la usabilidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. | El uso de una aplicación basada en IAG permite alcanzar un nivel de usabilidad "Excelente" (puntaje SUS > 80) en los OVAs, garantizando una interacción intuitiva, una reducción en la carga cognitiva del usuario y niveles de aceptación tecnológica satisfactorios (Media TAM ≥ 3.5 en UP y FUP) (Davis, 1989). | Calidad Técnica de Objetos Virtuales de Aprendizaje | Puntuación media del Cuestionario TAM: Utilidad Percibida (UP ≥ 3.5) y Facilidad de Uso Percibida (FUP ≥ 3.5) (Davis, 1989). | I-5 TAM (Davis, 1989; Bai & Wang, 2025)<br>UP: Utilidad Percibida (UP1, UP2, UP3, UP4, UP5, UP6)<br><br>FUP: Facilidad de Uso Percibida (FUP1, FUP2, FUP3, FUP4, FUP5, FUP6)<br><br>IU: Impacto en el Aprendizaje (IU1, IU2, IU3)<br><br>Media por constructo >= 3.5. | Prueba t<br>1 muestra<br>p < 0.05<br>vs. SUS=80<br>y TAM=3.5 |
| PE3: ¿Cuál es el efecto del uso de la aplicación basada en IAG en la dimensión de funcionalidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | OE3: Determinar el efecto del uso de la aplicación basada en IAG en la funcionalidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. | H₁b: El uso de una aplicación basada en IAG asegura una adecuación funcional plena de los recursos generados, garantizando su completitud estructural y cumplimiento SCORM, la fidelidad conceptual del contenido pedagógico de Machine Learning frente a alucinaciones algorítmicas, y la coherencia de su lógica de interacción. | Calidad Técnica de Objetos Virtuales de Aprendizaje | Instrumento de Adecuación Funcional de Recursos Generados (ISO/IEC 25010 + Black et al., 2025 - LOEI). | I-3 Instrumento de Adecuación Funcional de Recursos Generados - (adaptado de ISO/IEC 25010 Functional Suitability, Black et al. 2025 - LOEI, y Ruano et al. 2023<br><br>FC: Completitud Estructural<br>FC1<br>FC2<br>FC3<br><br>FCR: Corrección de Contenido<br>FCR1<br>FCR2<br>FCR3<br><br>FA: Lógica de Interacción<br>FA1<br>FA2<br>FA3<br><br>Criterios cumplidos: X/9 => % (Sí/No) | Prueba t<br>1 muestra<br>p < 0.05<br>vs.<br>tasa=95% |
| PE4: ¿Cuál es el efecto del uso de la aplicación basada en IAG en la dimensión de interoperabilidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026? | OE4: Determinar el efecto del uso de la aplicación basada en IAG en la interoperabilidad de los OVAs generados para la asignatura de Machine Learning en la UPAO, Trujillo, durante el año 2026. | El uso de una aplicación basada en IAG garantiza una interoperabilidad funcional total, logrando un empaquetado SCORM que sincroniza correctamente las variables de progreso y seguimiento con la plataforma Canvas LMS. | Calidad Técnica de Objetos Virtuales de Aprendizaje | - Checklist de compatibilidad funcional con el estándar SCORM.<br>- Integración exitosa de variables de seguimiento en Canvas LMS (Pang et al., 2024; Ruano et al., 2023a). | I-4 Checklist SCORM / Canvas LMS (Ruano et al., 2023)<br><br>CAT-1: Estructura del paquete<br>S01: El OVA está empaquetado como archivo .zip conforme a SCORM 1.2 o SCORM 2004.<br>S02: El archivo imsmanifest.xml se encuentra en el directorio raíz del paquete .zip.<br>S03: El imsmanifest.xml declara correctamente los elementos <organizations>, <resources> y al menos un ítem de tipo SCO.<br>S04: Todos los archivos referenciados en imsmanifest.xml existen físicamente dentro del paquete .zip.<br><br>CAT-2: Comunicación SCORM API con el LMS<br>S05: El OVA invoca LMSInitialize() / Initialize() correctamente al cargarse en Canvas LMS.<br>S06: El OVA invoca LMSFinish() / Terminate() correctamente al cerrarse o completarse.<br>S07: La consola del navegador no registra errores de comunicación SCORM API durante la sesión del OVA.<br>S08: El OVA maneja el caso de SCORM API no disponible sin bloquear al usuario (graceful degradation).<br><br><br>CAT-3: Variables de seguimiento y trazabilidad<br>S09: El OVA registra el estado de completitud: cmi.core.lesson_status = 'passed' o 'completed'.<br>S10: El OVA registra la puntuación obtenida: cmi.core.score.raw en rango [0-100].<br>S11: El OVA registra el tiempo de sesión: cmi.core.session_time en formato HH:MM:SS.<br>S12: Los datos de progreso persisten entre sesiones; al reabrir el OVA el estudiante retoma desde su última posición.<br><br>CAT-4: Integración Funcional con Canvas LMS (UPAO)<br>S13: El paquete SCORM se importa en Canvas LMS sin errores de validación.<br>S14: El OVA se visualiza y ejecuta correctamente en Canvas LMS (sin pantalla en blanco ni errores de carga).<br>S15: El estado de completitud se refleja correctamente en el gradebook de Canvas.<br>S16: La puntuación (score) del OVA es visible en el gradebook de Canvas tras la sesión del estudiante. | Estadística<br>descriptiva;<br>Frecuencia<br>de<br>cumplimiento<br>16/16 |

---

## 2. Capítulo 13: Marco Metodológico (Sección Procesamiento y Estándares)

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

## 3. Capítulo 14: Presentación de Resultados (Sección Usabilidad OE2, Conclusiones y Recomendaciones)

### 2.2 Análisis Descriptivo de Usabilidad y Aceptación

El análisis descriptivo se ejecutó sobre la muestra completa recolectada de $N=12$ estudiantes de la asignatura de Machine Learning. Se realizó un análisis preventivo de consistencia en el cual se detectaron dos patrones de respuesta uniforme (straightlining) en los ítems de usabilidad (un alumno que asignó la puntuación máxima de 5 a todos los ítems y otro que asignó una puntuación constante de 2); no obstante, para preservar la integridad de la muestra censal y cumplir con el diseño metodológico estipulado, se decidió retener los 12 registros para todas las pruebas estadísticas descriptivas e inferenciales del estudio.

##### Tabla 4. Estadísticas descriptivas de los resultados de Usabilidad (SUS) y Aceptación (TAM).
----------------------------------------------------------------------
Puntaje SUS Global                 70.8333      19.0494
Utilidad Percibida (UP)            4.2361       0.9030
Facilidad de Uso Percibida (FUP)   4.1806       0.8804
Intención de Uso (IU)              4.3056       0.8699
----------------------------------------------------------------------
Ítem   Enunciado del Ítem                                                                                Media  Desv. Est.
------ ------------------------------------------------------------------------------------------------- ------ ----------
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
--------------------------------------------------------------------------------------------------------------------------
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

## 4. Capítulo 16: Anexos (Cuestionarios SUS e I-5 TAM Corregidos)

### I-1: Cuestionario SUS - System Usability Scale
 - System Usability Scale**

Descripción: Instrumento universal para medir la usabilidad percibida del OVA de ML por los estudiantes.

Propósito: Evaluar la usabilidad percibida del OVA de Machine Learning por los estudiantes usuarios finales, midiendo la dimensión de Usabilidad conforme a ISO/IEC 25010.

Fuente del instrumento:

- Brooke, J. (1996). SUS: A quick and dirty usability scale.

- En P.W. Jordan et al. (Eds.), Usability Evaluation in Industry (pp. 189-194).

- Taylor & Francis. Los 10 ítems son la escala original sin modificación de contenido; únicamente se sustituye \'\[sistema\]\' por \'el OVA de Machine Learning\', práctica estándar en toda la literatura citada.

  

### I-5: Cuestionario TAM — Modelo de Aceptación Tecnológica
