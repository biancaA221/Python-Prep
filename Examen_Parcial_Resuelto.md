# Examen Parcial - Gestión de Proyectos
## Año de cursada: 2025

---

## CONSIGNA 1: Rol del Director de Proyectos en los Sistemas Organizacionales

### Análisis de la Situación Actual

**Estructura Organizacional Actual: FUNCIONAL**

SoftDev actualmente opera bajo una estructura organizacional funcional, donde:
- Cada programador reporta directamente a un jefe técnico del área de desarrollo
- Las áreas están divididas por especialización (Desarrollo, Testing, Diseño y Soporte)
- Existe poca coordinación entre áreas
- Los proyectos se retrasan por falta de comunicación interdepartamental
- El Project Manager (Lucía) tiene autoridad limitada

**Problemas identificados:**
- Falta de coordinación entre áreas funcionales
- Retrasos en proyectos por comunicación deficiente
- Autoridad limitada del PM para asignar recursos
- Prioridades poco claras entre departamentos

### Estructura Organizacional Propuesta: MATRICIAL

**Justificación del cambio:**

Se recomienda cambiar a una **estructura organizacional matricial fuerte**, donde:

1. **Mayor autoridad del PM**: Lucía tendría autoridad significativa sobre los recursos del proyecto
2. **Doble reporte**: Los miembros del equipo reportan tanto a sus gerentes funcionales como al PM
3. **Mejor coordinación**: Facilita la comunicación entre áreas
4. **Flexibilidad**: Permite asignar recursos según las necesidades del proyecto
5. **Eficiencia**: Reduce retrasos al tener un responsable claro de la coordinación

**Ventajas de la estructura matricial:**
- Mejor uso de recursos especializados
- Mayor enfoque en los objetivos del proyecto
- Comunicación más fluida entre áreas
- El PM puede definir prioridades y asignar recursos
- Mantiene la especialización técnica de las áreas funcionales

**Desventajas a considerar:**
- Posible conflicto por doble reporte
- Requiere mayor coordinación y comunicación
- Necesita definir claramente roles y responsabilidades

### Diagrama de la Estructura Organizacional

**ANTES (Estructura Funcional):**

```
                    Director General
                           |
        ___________________|___________________
        |          |           |              |
    Desarrollo  Testing    Diseño         Soporte
        |          |           |              |
    Jefe Téc.  Jefe Téc.  Jefe Téc.     Jefe Téc.
        |          |           |              |
    Programadores  Testers  Diseñadores  Soportistas
    
    PM Lucía (sin autoridad sobre recursos)
```

**DESPUÉS (Estructura Matricial Fuerte):**

```
                    Director General
                           |
        ___________________|___________________
        |          |           |              |
    Desarrollo  Testing    Diseño         Soporte
        |          |           |              |
    Jefe Téc.  Jefe Téc.  Jefe Téc.     Jefe Téc.
        |          |           |              |
        ↓          ↓           ↓              ↓
    ════════════════════════════════════════════
    
    PM Lucía (Project Manager)
    - Autoridad sobre asignación de recursos
    - Define prioridades del proyecto
    - Coordina entre áreas
        |
    Equipo del Proyecto
    (miembros de diferentes áreas)
        |
    ┌───┴───┬────────┬─────────┐
    Dev    Test    Diseño   Soporte
    
    [Doble línea de reporte: funcional y proyectos]
```

---

## CONSIGNA 2: Triple Restricción

### Análisis de la Situación Actual

**Proyecto:** Desarrollo de app de conducción autónoma

**Triple Restricción Inicial:**

1. **Alcance:**
   - Interpretación de sentido de dirección de calles y avenidas
   - Lectura de semáforos y señalización
   - Encendido y apagado automático
   - Alerta por fallas mecánicas
   - Sensores de iluminación según luz del día
   - Interfaz tamaño stereo doble din
   - Vinculación con smartphone
   - 200 ciudades con mapas digitalizados

2. **Costo:** $500.000.000

3. **Tiempo:** 6 meses

### Pregunta A: ¿Qué impacto tendría si duplicaran el presupuesto?

**Presupuesto duplicado: $1.000.000.000**

**Impactos positivos:**

1. **En el Alcance:**
   - Posibilidad de ampliar funcionalidades (ej: reconocimiento de peatones, detección de obstáculos avanzada)
   - Aumentar el número de ciudades cubiertas (de 200 a 400-500 ciudades)
   - Mejorar la calidad de la interfaz con tecnología más avanzada
   - Incluir funciones premium (navegación predictiva, aprendizaje de rutas habituales)
   - Mejor integración con múltiples plataformas de smartphones

2. **En el Tiempo:**
   - Contratar más desarrolladores especializados → reducir tiempo de desarrollo
   - Paralelizar tareas que antes eran secuenciales
   - Posible reducción del plazo a 4-5 meses
   - Implementar testing más exhaustivo sin extender el cronograma

3. **En la Calidad:**
   - Adquirir mejores herramientas de desarrollo y testing
   - Contratar expertos en IA y machine learning
   - Realizar pruebas más exhaustivas en diferentes escenarios
   - Mejorar la infraestructura de servidores y procesamiento

**Impactos a considerar:**

- **Ley de rendimientos decrecientes:** Duplicar el presupuesto no garantiza duplicar la velocidad o calidad
- **Complejidad de coordinación:** Más recursos requieren mejor gestión
- **Riesgo de scope creep:** Tentación de agregar funcionalidades innecesarias
- **Expectativas del cliente:** Mayor inversión puede generar expectativas más altas

**Recomendación:**
Utilizar el presupuesto adicional estratégicamente: 40% en ampliar alcance con funcionalidades de alto valor, 30% en mejorar calidad y testing, 20% en reducir tiempo con más recursos, y 10% como reserva de contingencia.

### Pregunta B: ¿Qué podría ocurrir si se decidiera demorar el lanzamiento 2 meses más?

**Nuevo plazo: 8 meses (en lugar de 6)**

**Impactos positivos:**

1. **En el Alcance:**
   - Posibilidad de incluir funcionalidades adicionales sin aumentar costos
   - Mejor refinamiento de características existentes
   - Más tiempo para pruebas en diferentes condiciones climáticas y ciudades
   - Posibilidad de incorporar feedback de pruebas beta

2. **En la Calidad:**
   - Testing más exhaustivo y completo
   - Corrección de bugs más profunda
   - Mejor optimización del código
   - Validación más rigurosa de seguridad (crítico en conducción autónoma)
   - Reducción de riesgos técnicos

3. **En el Costo:**
   - Posible reducción de costos al evitar horas extras
   - Menor presión sobre el equipo → menos errores → menos retrabajo
   - Tiempo para negociar mejores precios con proveedores

**Impactos negativos:**

1. **Oportunidad de mercado:**
   - Competidores podrían lanzar productos similares primero
   - Pérdida de ventaja competitiva (first-mover advantage)
   - Posible pérdida de cuota de mercado

2. **Costos adicionales:**
   - 2 meses más de salarios del equipo
   - Costos operativos extendidos
   - Posible aumento de costos en ~15-20% ($75-100 millones adicionales)

3. **Expectativas del cliente:**
   - Frustración por el retraso
   - Posible pérdida de confianza
   - Riesgo de cancelación del proyecto

4. **Contexto del negocio:**
   - Retraso en el retorno de inversión (ROI)
   - Impacto en otros proyectos dependientes
   - Posible obsolescencia tecnológica

**Factores críticos a considerar:**

- **Seguridad:** En aplicaciones de conducción autónoma, la seguridad es CRÍTICA. Un retraso justificado por testing adicional es preferible a un lanzamiento prematuro con fallas.
- **Regulaciones:** Cumplimiento normativo puede requerir más tiempo de validación.
- **Competencia:** Análisis del mercado para determinar si el retraso es estratégicamente viable.

**Recomendación:**
Si el retraso se debe a mejoras de seguridad y calidad, es justificable y recomendable. Si es por mala planificación, se debe evaluar alternativas como lanzamiento por fases (MVP primero) o reducción controlada del alcance inicial.

---

## CONSIGNA 3: Metodologías Ágiles (Kanban)

### Tablero Kanban - Proyecto de Machine Learning

**Equipo:** Paula, Carlos, Juan, Esteban, Julia, Camila

**Tareas del proyecto:**
1. Recopilar y limpiar datos
2. Exploración y análisis de datos
3. Preprocesamiento de datos
4. Construcción de modelos de machine learning
5. Validación y evaluación de modelos
6. Optimización de modelos
7. Implementación de modelos
8. Automatización de tareas
9. Visualización de datos
10. Comunicación de resultados

### Distribución de Tareas en Trello

**Estructura del tablero:**

**Columnas:**
- **Backlog** (Por hacer)
- **To Do** (Listo para iniciar)
- **In Progress** (En progreso) - WIP Limit: 3
- **Review** (En revisión)
- **Done** (Completado)

**Asignación de tareas:**

**BACKLOG:**
- Optimización de modelos
- Implementación de modelos
- Automatización de tareas
- Comunicación de resultados

**TO DO:**
- Recopilar y limpiar datos (Asignado: Paula)
- Exploración y análisis de datos (Asignado: Carlos)

**IN PROGRESS:**
- Preprocesamiento de datos (Asignado: Juan) - Etiqueta: Data
- Construcción de modelos de machine learning (Asignado: Esteban) - Etiqueta: Modeling
- Visualización de datos (Asignado: Julia) - Etiqueta: Visualization

**REVIEW:**
- Validación y evaluación de modelos (Asignado: Camila) - Esperando feedback

**DONE:**
- (Vacío al inicio del proyecto)

### Características del Tablero Kanban:

**1. Work In Progress (WIP) Limits:**
- Máximo 3 tareas en "In Progress" simultáneamente
- Evita sobrecarga del equipo
- Fomenta completar tareas antes de iniciar nuevas

**2. Etiquetas (Labels):**
- 🔵 Data (tareas relacionadas con datos)
- 🟢 Modeling (construcción y optimización de modelos)
- 🟡 Visualization (visualización y comunicación)
- 🔴 Automation (automatización e implementación)

**3. Prioridades:**
- Alta: Tareas críticas del flujo de datos
- Media: Tareas de modelado
- Baja: Tareas de optimización y comunicación

**4. Fechas de vencimiento:**
- Recopilar y limpiar datos: Semana 1
- Exploración y análisis: Semana 2
- Preprocesamiento: Semana 2-3
- Construcción de modelos: Semana 3-4
- Validación: Semana 4
- Optimización: Semana 5
- Implementación: Semana 6
- Automatización: Semana 6-7
- Visualización: Semana 7
- Comunicación: Semana 8

**5. Descripción de tarjetas:**
Cada tarjeta incluye:
- Título de la tarea
- Descripción detallada
- Responsable asignado
- Checklist de subtareas
- Fecha de vencimiento
- Etiquetas de categoría

### Flujo de Trabajo:

1. **Pull System:** Los miembros del equipo "jalan" tareas del To Do cuando tienen capacidad
2. **Daily Standup:** Revisión diaria del tablero para identificar bloqueos
3. **Continuous Flow:** Las tareas fluyen continuamente sin sprints fijos
4. **Visualización:** Todo el equipo puede ver el estado del proyecto en tiempo real

### Ventajas de usar Kanban en este proyecto:

- **Flexibilidad:** Permite ajustar prioridades según resultados de experimentos
- **Visibilidad:** Todo el equipo ve el progreso en tiempo real
- **Limitación de WIP:** Evita multitasking y mejora la concentración
- **Flujo continuo:** No hay esperas entre sprints
- **Identificación de cuellos de botella:** Fácil detectar dónde se acumulan tareas

**NOTA:** Para la entrega del examen, se debe incluir una captura de pantalla real del tablero Trello configurado según esta estructura.

---

## CONSIGNA 4: Diagrama de Ishikawa / Causa-Efecto

### Problema: Errores en Dashboards de Visualización de Datos

**Empresa:** Nexus - Desarrollo de software para gestión empresarial

**Síntomas del problema:**
- Indicadores mal calculados
- Visualizaciones incorrectas
- Filtros que no funcionan adecuadamente
- Duración: Últimos 3 meses

### Diagrama de Ishikawa (Espina de Pescado)

```
                                    ERRORES EN
                                    DASHBOARDS
                                         ↑
    MÉTODOS              PERSONAS        |        MATERIALES        MÁQUINAS
        ↓                    ↓            |            ↓                ↓
        |                    |            |            |                |
        |                    |            |            |                |
    ────┴────────────────────┴────────────┴────────────┴────────────────┴────
```

### Análisis Detallado por Categoría:

#### 1. MÉTODOS (Procesos y Procedimientos)

**Causas identificadas:**

- **Falta de testing adecuado:**
  - No se realizan pruebas unitarias de cálculos
  - Ausencia de testing de integración
  - No hay casos de prueba documentados
  - Testing manual insuficiente

- **Proceso de desarrollo deficiente:**
  - No hay revisión de código (code review)
  - Falta de documentación técnica
  - Ausencia de estándares de codificación
  - No se validan fórmulas antes de implementar

- **Control de calidad inexistente:**
  - No hay proceso de QA definido
  - Falta de validación de datos de entrada
  - Ausencia de pruebas de regresión
  - No se verifica la lógica de negocio

- **Gestión de cambios inadecuada:**
  - Cambios sin documentar
  - No hay versionado claro
  - Falta de comunicación de actualizaciones

#### 2. PERSONAS (Recursos Humanos)

**Causas identificadas:**

- **Falta de capacitación:**
  - Desarrolladores sin conocimiento de herramientas de visualización
  - Desconocimiento de mejores prácticas de BI
  - Falta de entrenamiento en librerías específicas (D3.js, Chart.js, etc.)
  - No hay capacitación en lógica de negocio

- **Rotación de personal:**
  - Pérdida de conocimiento institucional
  - Falta de documentación de handover
  - Nuevos desarrolladores sin inducción adecuada

- **Sobrecarga de trabajo:**
  - Equipo con múltiples proyectos simultáneos
  - Presión por cumplir deadlines
  - Falta de tiempo para testing exhaustivo
  - Burnout del equipo

- **Comunicación deficiente:**
  - Falta de comunicación entre desarrolladores y usuarios finales
  - Requisitos mal entendidos
  - No hay feedback loop con stakeholders

- **Falta de especialización:**
  - Desarrolladores generalistas sin expertise en visualización de datos
  - No hay data analysts en el equipo

#### 3. MATERIALES (Datos y Recursos)

**Causas identificadas:**

- **Calidad de datos deficiente:**
  - Datos de origen con errores
  - Información incompleta o desactualizada
  - Datos duplicados o inconsistentes
  - Falta de validación en la fuente

- **Fuentes de datos problemáticas:**
  - Múltiples fuentes sin integración adecuada
  - APIs externas inestables
  - Bases de datos con esquemas cambiantes
  - Falta de documentación de estructura de datos

- **Documentación insuficiente:**
  - No hay diccionario de datos
  - Falta de definición de métricas
  - Reglas de negocio no documentadas
  - Ausencia de especificaciones funcionales

- **Recursos de desarrollo inadecuados:**
  - Librerías desactualizadas
  - Frameworks obsoletos
  - Falta de herramientas de debugging
  - No hay ambientes de testing

#### 4. MÁQUINAS (Tecnología e Infraestructura)

**Causas identificadas:**

- **Infraestructura inadecuada:**
  - Servidores con recursos limitados
  - Problemas de performance en consultas
  - Timeouts en carga de datos
  - Falta de escalabilidad

- **Herramientas de desarrollo obsoletas:**
  - IDEs sin plugins de validación
  - Falta de herramientas de profiling
  - No hay sistemas de monitoreo
  - Ausencia de logging adecuado

- **Problemas de integración:**
  - APIs mal documentadas
  - Incompatibilidad entre versiones
  - Falta de middleware de integración
  - Problemas de sincronización de datos

- **Entorno de desarrollo deficiente:**
  - No hay ambientes separados (dev, staging, prod)
  - Falta de control de versiones robusto
  - Ausencia de CI/CD
  - No hay rollback automático

- **Bugs en librerías de terceros:**
  - Dependencias con errores conocidos
  - Versiones incompatibles
  - Falta de actualizaciones de seguridad

### Análisis de Causa Raíz:

**Causas principales identificadas:**

1. **Falta de proceso de QA estructurado** (Métodos)
2. **Equipo sin capacitación especializada en visualización de datos** (Personas)
3. **Datos de origen sin validación** (Materiales)
4. **Ausencia de ambientes de testing** (Máquinas)

### Recomendaciones:

1. **Corto plazo:**
   - Implementar revisión de código obligatoria
   - Crear casos de prueba para dashboards existentes
   - Validar datos de entrada antes de procesamiento
   - Configurar ambiente de staging

2. **Mediano plazo:**
   - Capacitar al equipo en herramientas de BI
   - Documentar todas las métricas y cálculos
   - Implementar CI/CD con testing automatizado
   - Contratar especialista en visualización de datos

3. **Largo plazo:**
   - Establecer proceso formal de QA
   - Crear data governance framework
   - Modernizar infraestructura tecnológica
   - Implementar monitoreo proactivo de dashboards

---

## CONSIGNA 5: Análisis Cuantitativo del Riesgo

### Riesgos Identificados:

| Riesgo | Probabilidad | Impacto | Valor Esperado (VE) |
|--------|--------------|---------|---------------------|
| **Riesgo 1:** Retraso en la entrega de dashboards | 25% | $2.000.000 | $500.000 |
| **Riesgo 2:** Pérdida de confianza de usuarios internos | 30% | $1.500.000 | $450.000 |
| **Riesgo 3:** Decisiones erróneas por datos incorrectos | 10% | $5.000.000 | $500.000 |
| **Riesgo 4:** Aumento del soporte técnico por reclamos | 35% | $800.000 | $280.000 |
| **Riesgo 5:** Pérdida de contrato estratégico | 5% | $10.000.000 | $500.000 |

### Cálculo del Valor Esperado (VE):

**Fórmula:** VE = Probabilidad × Impacto

**Riesgo 1:** 0.25 × $2.000.000 = **$500.000**

**Riesgo 2:** 0.30 × $1.500.000 = **$450.000**

**Riesgo 3:** 0.10 × $5.000.000 = **$500.000**

**Riesgo 4:** 0.35 × $800.000 = **$280.000**

**Riesgo 5:** 0.05 × $10.000.000 = **$500.000**

### Análisis de Resultados:

**Riesgos de Mayor Impacto (VE = $500.000):**

Hay un **empate triple** entre:
- **Riesgo 1:** Retraso en la entrega de dashboards
- **Riesgo 3:** Decisiones erróneas por datos incorrectos
- **Riesgo 5:** Pérdida de contrato estratégico

Sin embargo, desde una perspectiva de **gestión de riesgos**, debemos considerar:

### Riesgo de MAYOR IMPACTO: Riesgo 3 - Decisiones erróneas por datos incorrectos

**Justificación:**

Aunque los tres riesgos tienen el mismo valor esperado ($500.000), el **Riesgo 3** es el más crítico por las siguientes razones:

1. **Impacto catastrófico:** $5.000.000 es el impacto más alto de todos los riesgos
2. **Consecuencias en cascada:** Puede desencadenar los otros riesgos (pérdida de confianza, pérdida de contratos)
3. **Daño reputacional:** Decisiones erróneas pueden afectar la credibilidad de la empresa a largo plazo
4. **Impacto en el negocio del cliente:** Puede causar pérdidas financieras significativas a los clientes
5. **Responsabilidad legal:** Posibles demandas por daños causados por información incorrecta

**Priorización de riesgos:**

1. 🔴 **CRÍTICO:** Riesgo 3 (VE: $500.000, Impacto: $5.000.000)
2. 🟠 **ALTO:** Riesgo 1 y 5 (VE: $500.000 cada uno)
3. 🟡 **MEDIO:** Riesgo 2 (VE: $450.000)
4. 🟢 **BAJO:** Riesgo 4 (VE: $280.000)

---

## Planificación de Respuestas a Riesgos

### RIESGO 3: Decisiones erróneas por datos incorrectos

#### Respuesta 1: MITIGAR (Estrategia Proactiva)

**Tipo de respuesta:** MITIGAR - Reducir la probabilidad y/o el impacto del riesgo

**Acciones específicas:**

1. **Implementar validación de datos en múltiples capas:**
   - Validación en la fuente de datos (base de datos)
   - Validación en el backend antes de procesar
   - Validación en el frontend antes de visualizar
   - Implementar checksums y controles de integridad

2. **Crear proceso de revisión de cálculos:**
   - Revisión por pares de todas las fórmulas
   - Validación cruzada con cálculos manuales
   - Documentación de lógica de negocio
   - Aprobación de stakeholders antes de deployment

3. **Implementar testing automatizado:**
   - Unit tests para cada cálculo
   - Integration tests para flujos completos
   - Tests de regresión para evitar errores recurrentes
   - Cobertura de código mínima del 80%

4. **Sistema de alertas tempranas:**
   - Monitoreo de anomalías en datos
   - Alertas automáticas cuando valores están fuera de rango esperado
   - Dashboard de salud de datos en tiempo real
   - Notificaciones a administradores ante inconsistencias

5. **Capacitación del equipo:**
   - Training en mejores prácticas de data quality
   - Certificaciones en herramientas de BI
   - Workshops sobre lógica de negocio

**Impacto esperado:**
- Reducir probabilidad del 10% al 3%
- Reducir impacto de $5.000.000 a $2.000.000
- Nuevo VE: 0.03 × $2.000.000 = **$60.000** (reducción del 88%)

**Costo de implementación:** $150.000
**ROI:** ($500.000 - $60.000 - $150.000) / $150.000 = **193% de retorno**

---

#### Respuesta 2: TRANSFERIR (Estrategia de Compartir Riesgo)

**Tipo de respuesta:** TRANSFERIR - Trasladar el impacto del riesgo a un tercero

**Acciones específicas:**

1. **Contratar seguro de responsabilidad profesional:**
   - Póliza de seguro de errores y omisiones (E&O Insurance)
   - Cobertura específica para errores en software de gestión empresarial
   - Límite de cobertura: $10.000.000
   - Incluye defensa legal y compensación a clientes afectados

2. **Outsourcing de auditoría de datos:**
   - Contratar empresa especializada en data quality
   - Auditorías trimestrales de dashboards críticos
   - Certificación de precisión de cálculos
   - Responsabilidad compartida con el auditor

3. **Cláusulas contractuales:**
   - Incluir disclaimers en contratos con clientes
   - Limitar responsabilidad a casos de negligencia grave
   - Establecer proceso de validación conjunta con cliente
   - Definir responsabilidades compartidas en la interpretación de datos

4. **Partnership con proveedor de plataforma de BI:**
   - Utilizar plataforma enterprise (Tableau, Power BI, Qlik)
   - Aprovechar garantías del proveedor
   - Soporte técnico especializado incluido
   - Actualizaciones y parches de seguridad automáticos

5. **Servicio de validación de terceros:**
   - Contratar servicio de validación de datos antes de cada release
   - Certificación de calidad por entidad externa
   - Reporte de conformidad para clientes

**Impacto esperado:**
- Probabilidad se mantiene en 10%
- Impacto financiero directo reducido a $500.000 (el resto cubierto por seguro)
- Nuevo VE: 0.10 × $500.000 = **$50.000** (reducción del 90%)

**Costo de implementación:**
- Prima de seguro anual: $80.000
- Auditorías trimestrales: $40.000/año
- Plataforma BI enterprise: $60.000/año
- **Total anual:** $180.000

**ROI:** ($500.000 - $50.000 - $180.000) / $180.000 = **150% de retorno**

---

### RIESGO 5: Pérdida de contrato estratégico

#### Respuesta 3: EVITAR (Estrategia de Eliminación)

**Tipo de respuesta:** EVITAR - Eliminar completamente la amenaza

**Acciones específicas:**

1. **Renegociar términos del contrato:**
   - Extender plazos de entrega con penalizaciones reducidas
   - Establecer hitos intermedios con validaciones
   - Incluir cláusulas de fuerza mayor
   - Definir criterios de aceptación más realistas

2. **Implementar programa de calidad total:**
   - Certificación ISO 9001 para procesos de desarrollo
   - Implementar Six Sigma para reducir defectos
   - Crear comité de calidad con representantes del cliente
   - Auditorías de calidad semanales

3. **Asignar equipo dedicado al contrato estratégico:**
   - Equipo exclusivo sin otras responsabilidades
   - Project Manager senior dedicado
   - Recursos de backup para contingencias
   - Prioridad máxima en asignación de recursos

4. **Crear plan de contingencia robusto:**
   - Identificar proveedores alternativos
   - Tener código de respaldo y rollback automático
   - Plan de comunicación de crisis
   - Equipo de respuesta rápida 24/7

5. **Fortalecer relación con el cliente:**
   - Reuniones ejecutivas mensuales
   - Transparencia total en avances y problemas
   - Involucrar al cliente en decisiones clave
   - Programa de early access para validación continua

**Impacto esperado:**
- Reducir probabilidad del 5% al 0.5%
- Impacto se mantiene en $10.000.000 si ocurre
- Nuevo VE: 0.005 × $10.000.000 = **$50.000** (reducción del 90%)

**Costo de implementación:** $200.000
**ROI:** ($500.000 - $50.000 - $200.000) / $200.000 = **125% de retorno**

---

#### Respuesta 4: ACEPTAR (Estrategia de Reserva)

**Tipo de respuesta:** ACEPTAR ACTIVAMENTE - Reconocer el riesgo y preparar plan de contingencia

**Acciones específicas:**

1. **Crear reserva de contingencia:**
   - Establecer fondo de reserva de $500.000
   - Presupuesto específico para recuperación de contrato
   - Recursos financieros líquidos disponibles inmediatamente

2. **Plan de respuesta preparado:**
   - Documento detallado de acciones a tomar si se pierde el contrato
   - Identificación de contratos alternativos para compensar pérdida
   - Estrategia de diversificación de clientes
   - Plan de reducción de costos operativos

3. **Análisis de impacto:**
   - Evaluar impacto real en flujo de caja
   - Identificar dependencias del contrato
   - Calcular tiempo de recuperación
   - Evaluar impacto en otros proyectos

4. **Estrategia de mitigación post-evento:**
   - Plan de marketing para atraer nuevos clientes
   - Propuesta de valor mejorada
   - Lecciones aprendidas documentadas
   - Mejoras en procesos para evitar repetición

5. **Comunicación preparada:**
   - Mensajes pre-redactados para stakeholders
   - Plan de comunicación interna
   - Estrategia de relaciones públicas
   - Preparación de equipo para transición

**Impacto esperado:**
- Probabilidad se mantiene en 5%
- Impacto reducido a $7.000.000 (por plan de contingencia)
- Nuevo VE: 0.05 × $7.000.000 = **$350.000** (reducción del 30%)

**Costo de implementación:** $50.000 (planificación y reserva administrativa)
**ROI:** ($500.000 - $350.000 - $50.000) / $50.000 = **200% de retorno**

---

## Resumen de Estrategias de Respuesta

| Riesgo | Respuesta | Tipo | VE Original | VE Nuevo | Reducción | Costo | ROI |
|--------|-----------|------|-------------|----------|-----------|-------|-----|
| Riesgo 3 | Respuesta 1 | MITIGAR | $500.000 | $60.000 | 88% | $150.000 | 193% |
| Riesgo 3 | Respuesta 2 | TRANSFERIR | $500.000 | $50.000 | 90% | $180.000 | 150% |
| Riesgo 5 | Respuesta 3 | EVITAR | $500.000 | $50.000 | 90% | $200.000 | 125% |
| Riesgo 5 | Respuesta 4 | ACEPTAR | $500.000 | $350.000 | 30% | $50.000 | 200% |

**Recomendación final:**
Implementar **Respuesta 1 (MITIGAR)** para el Riesgo 3 y **Respuesta 3 (EVITAR)** para el Riesgo 5, ya que ofrecen la mayor reducción de riesgo con ROI positivo.

---

## Conclusión

Este examen parcial ha abordado aspectos fundamentales de la gestión de proyectos:

1. **Estructuras organizacionales:** La transición de funcional a matricial mejora la coordinación y autoridad del PM
2. **Triple restricción:** Los cambios en costo y tiempo tienen impactos significativos en alcance y calidad
3. **Metodologías ágiles:** Kanban proporciona flexibilidad y visibilidad en proyectos de data science
4. **Análisis de causas:** El diagrama de Ishikawa identifica causas raíz en múltiples dimensiones
5. **Gestión de riesgos:** El análisis cuantitativo permite priorizar y planificar respuestas efectivas

La gestión efectiva de proyectos requiere un enfoque holístico que considere estructura, procesos, metodologías y riesgos de manera integrada.
