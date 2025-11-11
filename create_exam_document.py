#!/usr/bin/env python3
"""
Script to create a properly formatted Word document for the exam
"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING

def add_formatted_paragraph(doc, text, style='Normal', bold=False, font_size=12):
    """Add a paragraph with proper formatting"""
    para = doc.add_paragraph(text, style=style)
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    
    for run in para.runs:
        run.font.name = 'Poppins'
        run.font.size = Pt(font_size)
        run.bold = bold
    
    return para

def add_heading(doc, text, level=1):
    """Add a heading with proper formatting"""
    heading = doc.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    for run in heading.runs:
        run.font.name = 'Poppins'
        run.bold = True
    
    return heading

def create_exam_document():
    """Create the complete exam document"""
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Poppins'
    font.size = Pt(12)
    
    # Title
    title = doc.add_heading('Examen Parcial - Gestión de Proyectos', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in title.runs:
        run.font.name = 'Poppins'
    
    add_formatted_paragraph(doc, 'Año de cursada: 2025', bold=True)
    add_formatted_paragraph(doc, 'Apellido y Nombre: [COMPLETAR CON TU NOMBRE]', bold=True)
    doc.add_paragraph()
    
    # CONSIGNA 1
    add_heading(doc, 'CONSIGNA 1: Rol del Director de Proyectos en los Sistemas Organizacionales', 1)
    
    add_heading(doc, 'Análisis de la Situación Actual', 2)
    
    add_formatted_paragraph(doc, 'Estructura Organizacional Actual: FUNCIONAL', bold=True)
    add_formatted_paragraph(doc, 'SoftDev actualmente opera bajo una estructura organizacional funcional, donde cada programador reporta directamente a un jefe técnico del área de desarrollo. Las áreas están divididas por especialización (Desarrollo, Testing, Diseño y Soporte), existe poca coordinación entre áreas, los proyectos se retrasan por falta de comunicación interdepartamental, y el Project Manager (Lucía) tiene autoridad limitada.')
    
    add_formatted_paragraph(doc, 'Problemas identificados:', bold=True)
    add_formatted_paragraph(doc, '• Falta de coordinación entre áreas funcionales')
    add_formatted_paragraph(doc, '• Retrasos en proyectos por comunicación deficiente')
    add_formatted_paragraph(doc, '• Autoridad limitada del PM para asignar recursos')
    add_formatted_paragraph(doc, '• Prioridades poco claras entre departamentos')
    
    add_heading(doc, 'Estructura Organizacional Propuesta: MATRICIAL', 2)
    
    add_formatted_paragraph(doc, 'Justificación del cambio:', bold=True)
    add_formatted_paragraph(doc, 'Se recomienda cambiar a una estructura organizacional matricial fuerte, donde Lucía tendría autoridad significativa sobre los recursos del proyecto. Los miembros del equipo reportan tanto a sus gerentes funcionales como al PM, lo que facilita la comunicación entre áreas, permite asignar recursos según las necesidades del proyecto y reduce retrasos al tener un responsable claro de la coordinación.')
    
    add_formatted_paragraph(doc, 'Ventajas de la estructura matricial:', bold=True)
    add_formatted_paragraph(doc, '• Mejor uso de recursos especializados')
    add_formatted_paragraph(doc, '• Mayor enfoque en los objetivos del proyecto')
    add_formatted_paragraph(doc, '• Comunicación más fluida entre áreas')
    add_formatted_paragraph(doc, '• El PM puede definir prioridades y asignar recursos')
    add_formatted_paragraph(doc, '• Mantiene la especialización técnica de las áreas funcionales')
    
    add_formatted_paragraph(doc, 'Desventajas a considerar:', bold=True)
    add_formatted_paragraph(doc, '• Posible conflicto por doble reporte')
    add_formatted_paragraph(doc, '• Requiere mayor coordinación y comunicación')
    add_formatted_paragraph(doc, '• Necesita definir claramente roles y responsabilidades')
    
    add_heading(doc, 'Diagrama de la Estructura Organizacional', 2)
    add_formatted_paragraph(doc, 'ANTES (Estructura Funcional): El Director General tiene bajo su mando las áreas de Desarrollo, Testing, Diseño y Soporte, cada una con su Jefe Técnico y sus respectivos equipos. El PM Lucía no tiene autoridad sobre los recursos.')
    add_formatted_paragraph(doc, 'DESPUÉS (Estructura Matricial Fuerte): El Director General mantiene las áreas funcionales, pero ahora el PM Lucía tiene autoridad para asignar recursos de todas las áreas a sus proyectos. Los miembros del equipo tienen doble línea de reporte: a su jefe funcional y al PM del proyecto.')
    add_formatted_paragraph(doc, '[NOTA: Incluir diagrama creado con SmartArt, Canva o herramienta similar]')
    
    doc.add_page_break()
    
    # CONSIGNA 2
    add_heading(doc, 'CONSIGNA 2: Triple Restricción', 1)
    
    add_heading(doc, 'Análisis de la Situación Actual', 2)
    add_formatted_paragraph(doc, 'Proyecto: Desarrollo de app de conducción autónoma', bold=True)
    
    add_formatted_paragraph(doc, 'Triple Restricción Inicial:', bold=True)
    add_formatted_paragraph(doc, '1. Alcance: Interpretación de sentido de dirección, lectura de semáforos y señalización, encendido/apagado automático, alertas por fallas mecánicas, sensores de iluminación, interfaz tamaño stereo doble din, vinculación con smartphone, y 200 ciudades con mapas digitalizados.')
    add_formatted_paragraph(doc, '2. Costo: $500.000.000')
    add_formatted_paragraph(doc, '3. Tiempo: 6 meses')
    
    add_heading(doc, 'Pregunta A: ¿Qué impacto tendría si duplicaran el presupuesto?', 2)
    add_formatted_paragraph(doc, 'Presupuesto duplicado: $1.000.000.000', bold=True)
    
    add_formatted_paragraph(doc, 'Impactos positivos:', bold=True)
    
    add_formatted_paragraph(doc, 'En el Alcance:', bold=True)
    add_formatted_paragraph(doc, '• Posibilidad de ampliar funcionalidades (reconocimiento de peatones, detección de obstáculos avanzada)')
    add_formatted_paragraph(doc, '• Aumentar el número de ciudades cubiertas (de 200 a 400-500 ciudades)')
    add_formatted_paragraph(doc, '• Mejorar la calidad de la interfaz con tecnología más avanzada')
    add_formatted_paragraph(doc, '• Incluir funciones premium (navegación predictiva, aprendizaje de rutas habituales)')
    add_formatted_paragraph(doc, '• Mejor integración con múltiples plataformas de smartphones')
    
    add_formatted_paragraph(doc, 'En el Tiempo:', bold=True)
    add_formatted_paragraph(doc, '• Contratar más desarrolladores especializados para reducir tiempo de desarrollo')
    add_formatted_paragraph(doc, '• Paralelizar tareas que antes eran secuenciales')
    add_formatted_paragraph(doc, '• Posible reducción del plazo a 4-5 meses')
    add_formatted_paragraph(doc, '• Implementar testing más exhaustivo sin extender el cronograma')
    
    add_formatted_paragraph(doc, 'En la Calidad:', bold=True)
    add_formatted_paragraph(doc, '• Adquirir mejores herramientas de desarrollo y testing')
    add_formatted_paragraph(doc, '• Contratar expertos en IA y machine learning')
    add_formatted_paragraph(doc, '• Realizar pruebas más exhaustivas en diferentes escenarios')
    add_formatted_paragraph(doc, '• Mejorar la infraestructura de servidores y procesamiento')
    
    add_formatted_paragraph(doc, 'Impactos a considerar:', bold=True)
    add_formatted_paragraph(doc, '• Ley de rendimientos decrecientes: Duplicar el presupuesto no garantiza duplicar la velocidad o calidad')
    add_formatted_paragraph(doc, '• Complejidad de coordinación: Más recursos requieren mejor gestión')
    add_formatted_paragraph(doc, '• Riesgo de scope creep: Tentación de agregar funcionalidades innecesarias')
    add_formatted_paragraph(doc, '• Expectativas del cliente: Mayor inversión puede generar expectativas más altas')
    
    add_formatted_paragraph(doc, 'Recomendación:', bold=True)
    add_formatted_paragraph(doc, 'Utilizar el presupuesto adicional estratégicamente: 40% en ampliar alcance con funcionalidades de alto valor, 30% en mejorar calidad y testing, 20% en reducir tiempo con más recursos, y 10% como reserva de contingencia.')
    
    add_heading(doc, 'Pregunta B: ¿Qué podría ocurrir si se decidiera demorar el lanzamiento 2 meses más?', 2)
    add_formatted_paragraph(doc, 'Nuevo plazo: 8 meses (en lugar de 6)', bold=True)
    
    add_formatted_paragraph(doc, 'Impactos positivos:', bold=True)
    add_formatted_paragraph(doc, '• En el Alcance: Posibilidad de incluir funcionalidades adicionales sin aumentar costos, mejor refinamiento de características existentes, más tiempo para pruebas en diferentes condiciones, posibilidad de incorporar feedback de pruebas beta.')
    add_formatted_paragraph(doc, '• En la Calidad: Testing más exhaustivo, corrección de bugs más profunda, mejor optimización del código, validación más rigurosa de seguridad (crítico en conducción autónoma), reducción de riesgos técnicos.')
    add_formatted_paragraph(doc, '• En el Costo: Posible reducción de costos al evitar horas extras, menor presión sobre el equipo reduciendo errores y retrabajo, tiempo para negociar mejores precios con proveedores.')
    
    add_formatted_paragraph(doc, 'Impactos negativos:', bold=True)
    add_formatted_paragraph(doc, '• Oportunidad de mercado: Competidores podrían lanzar productos similares primero, pérdida de ventaja competitiva (first-mover advantage), posible pérdida de cuota de mercado.')
    add_formatted_paragraph(doc, '• Costos adicionales: 2 meses más de salarios del equipo, costos operativos extendidos, posible aumento de costos en 15-20% ($75-100 millones adicionales).')
    add_formatted_paragraph(doc, '• Expectativas del cliente: Frustración por el retraso, posible pérdida de confianza, riesgo de cancelación del proyecto.')
    add_formatted_paragraph(doc, '• Contexto del negocio: Retraso en el retorno de inversión (ROI), impacto en otros proyectos dependientes, posible obsolescencia tecnológica.')
    
    add_formatted_paragraph(doc, 'Factores críticos a considerar:', bold=True)
    add_formatted_paragraph(doc, '• Seguridad: En aplicaciones de conducción autónoma, la seguridad es CRÍTICA. Un retraso justificado por testing adicional es preferible a un lanzamiento prematuro con fallas.')
    add_formatted_paragraph(doc, '• Regulaciones: Cumplimiento normativo puede requerir más tiempo de validación.')
    add_formatted_paragraph(doc, '• Competencia: Análisis del mercado para determinar si el retraso es estratégicamente viable.')
    
    add_formatted_paragraph(doc, 'Recomendación:', bold=True)
    add_formatted_paragraph(doc, 'Si el retraso se debe a mejoras de seguridad y calidad, es justificable y recomendable. Si es por mala planificación, se debe evaluar alternativas como lanzamiento por fases (MVP primero) o reducción controlada del alcance inicial.')
    
    doc.add_page_break()
    
    # CONSIGNA 3
    add_heading(doc, 'CONSIGNA 3: Metodologías Ágiles (Kanban)', 1)
    
    add_heading(doc, 'Tablero Kanban - Proyecto de Machine Learning', 2)
    add_formatted_paragraph(doc, 'Equipo: Paula, Carlos, Juan, Esteban, Julia, Camila', bold=True)
    
    add_formatted_paragraph(doc, 'Tareas del proyecto:', bold=True)
    add_formatted_paragraph(doc, '1. Recopilar y limpiar datos')
    add_formatted_paragraph(doc, '2. Exploración y análisis de datos')
    add_formatted_paragraph(doc, '3. Preprocesamiento de datos')
    add_formatted_paragraph(doc, '4. Construcción de modelos de machine learning')
    add_formatted_paragraph(doc, '5. Validación y evaluación de modelos')
    add_formatted_paragraph(doc, '6. Optimización de modelos')
    add_formatted_paragraph(doc, '7. Implementación de modelos')
    add_formatted_paragraph(doc, '8. Automatización de tareas')
    add_formatted_paragraph(doc, '9. Visualización de datos')
    add_formatted_paragraph(doc, '10. Comunicación de resultados')
    
    add_heading(doc, 'Distribución de Tareas en Trello', 2)
    
    add_formatted_paragraph(doc, 'Estructura del tablero:', bold=True)
    add_formatted_paragraph(doc, 'Columnas: Backlog (Por hacer), To Do (Listo para iniciar), In Progress (En progreso - WIP Limit: 3), Review (En revisión), Done (Completado)')
    
    add_formatted_paragraph(doc, 'Asignación de tareas:', bold=True)
    
    add_formatted_paragraph(doc, 'BACKLOG:', bold=True)
    add_formatted_paragraph(doc, '• Optimización de modelos')
    add_formatted_paragraph(doc, '• Implementación de modelos')
    add_formatted_paragraph(doc, '• Automatización de tareas')
    add_formatted_paragraph(doc, '• Comunicación de resultados')
    
    add_formatted_paragraph(doc, 'TO DO:', bold=True)
    add_formatted_paragraph(doc, '• Recopilar y limpiar datos (Asignado: Paula)')
    add_formatted_paragraph(doc, '• Exploración y análisis de datos (Asignado: Carlos)')
    
    add_formatted_paragraph(doc, 'IN PROGRESS:', bold=True)
    add_formatted_paragraph(doc, '• Preprocesamiento de datos (Asignado: Juan) - Etiqueta: Data')
    add_formatted_paragraph(doc, '• Construcción de modelos de machine learning (Asignado: Esteban) - Etiqueta: Modeling')
    add_formatted_paragraph(doc, '• Visualización de datos (Asignado: Julia) - Etiqueta: Visualization')
    
    add_formatted_paragraph(doc, 'REVIEW:', bold=True)
    add_formatted_paragraph(doc, '• Validación y evaluación de modelos (Asignado: Camila) - Esperando feedback')
    
    add_formatted_paragraph(doc, 'DONE:', bold=True)
    add_formatted_paragraph(doc, '• (Vacío al inicio del proyecto)')
    
    add_heading(doc, 'Características del Tablero Kanban', 2)
    
    add_formatted_paragraph(doc, '1. Work In Progress (WIP) Limits: Máximo 3 tareas en "In Progress" simultáneamente para evitar sobrecarga del equipo y fomentar completar tareas antes de iniciar nuevas.')
    
    add_formatted_paragraph(doc, '2. Etiquetas (Labels): Data (tareas relacionadas con datos), Modeling (construcción y optimización de modelos), Visualization (visualización y comunicación), Automation (automatización e implementación).')
    
    add_formatted_paragraph(doc, '3. Prioridades: Alta para tareas críticas del flujo de datos, Media para tareas de modelado, Baja para tareas de optimización y comunicación.')
    
    add_formatted_paragraph(doc, '4. Fechas de vencimiento: Distribuidas en 8 semanas desde recopilación de datos hasta comunicación de resultados.')
    
    add_formatted_paragraph(doc, '5. Descripción de tarjetas: Cada tarjeta incluye título, descripción detallada, responsable asignado, checklist de subtareas, fecha de vencimiento y etiquetas de categoría.')
    
    add_heading(doc, 'Flujo de Trabajo', 2)
    add_formatted_paragraph(doc, '• Pull System: Los miembros del equipo "jalan" tareas del To Do cuando tienen capacidad')
    add_formatted_paragraph(doc, '• Daily Standup: Revisión diaria del tablero para identificar bloqueos')
    add_formatted_paragraph(doc, '• Continuous Flow: Las tareas fluyen continuamente sin sprints fijos')
    add_formatted_paragraph(doc, '• Visualización: Todo el equipo puede ver el estado del proyecto en tiempo real')
    
    add_formatted_paragraph(doc, 'Ventajas de usar Kanban en este proyecto:', bold=True)
    add_formatted_paragraph(doc, '• Flexibilidad para ajustar prioridades según resultados de experimentos')
    add_formatted_paragraph(doc, '• Visibilidad del progreso en tiempo real para todo el equipo')
    add_formatted_paragraph(doc, '• Limitación de WIP evita multitasking y mejora la concentración')
    add_formatted_paragraph(doc, '• Flujo continuo sin esperas entre sprints')
    add_formatted_paragraph(doc, '• Identificación fácil de cuellos de botella')
    
    add_formatted_paragraph(doc, '[NOTA: Incluir captura de pantalla del tablero Trello configurado]')
    
    doc.add_page_break()
    
    # CONSIGNA 4
    add_heading(doc, 'CONSIGNA 4: Diagrama de Ishikawa / Causa-Efecto', 1)
    
    add_heading(doc, 'Problema: Errores en Dashboards de Visualización de Datos', 2)
    add_formatted_paragraph(doc, 'Empresa: Nexus - Desarrollo de software para gestión empresarial', bold=True)
    add_formatted_paragraph(doc, 'Síntomas del problema: Indicadores mal calculados, visualizaciones incorrectas, filtros que no funcionan adecuadamente. Duración: Últimos 3 meses.')
    
    add_heading(doc, 'Análisis Detallado por Categoría', 2)
    
    add_formatted_paragraph(doc, '1. MÉTODOS (Procesos y Procedimientos)', bold=True)
    add_formatted_paragraph(doc, 'Causas identificadas:')
    add_formatted_paragraph(doc, '• Falta de testing adecuado: No se realizan pruebas unitarias de cálculos, ausencia de testing de integración, no hay casos de prueba documentados, testing manual insuficiente.')
    add_formatted_paragraph(doc, '• Proceso de desarrollo deficiente: No hay revisión de código (code review), falta de documentación técnica, ausencia de estándares de codificación, no se validan fórmulas antes de implementar.')
    add_formatted_paragraph(doc, '• Control de calidad inexistente: No hay proceso de QA definido, falta de validación de datos de entrada, ausencia de pruebas de regresión, no se verifica la lógica de negocio.')
    add_formatted_paragraph(doc, '• Gestión de cambios inadecuada: Cambios sin documentar, no hay versionado claro, falta de comunicación de actualizaciones.')
    
    add_formatted_paragraph(doc, '2. PERSONAS (Recursos Humanos)', bold=True)
    add_formatted_paragraph(doc, 'Causas identificadas:')
    add_formatted_paragraph(doc, '• Falta de capacitación: Desarrolladores sin conocimiento de herramientas de visualización, desconocimiento de mejores prácticas de BI, falta de entrenamiento en librerías específicas, no hay capacitación en lógica de negocio.')
    add_formatted_paragraph(doc, '• Rotación de personal: Pérdida de conocimiento institucional, falta de documentación de handover, nuevos desarrolladores sin inducción adecuada.')
    add_formatted_paragraph(doc, '• Sobrecarga de trabajo: Equipo con múltiples proyectos simultáneos, presión por cumplir deadlines, falta de tiempo para testing exhaustivo, burnout del equipo.')
    add_formatted_paragraph(doc, '• Comunicación deficiente: Falta de comunicación entre desarrolladores y usuarios finales, requisitos mal entendidos, no hay feedback loop con stakeholders.')
    add_formatted_paragraph(doc, '• Falta de especialización: Desarrolladores generalistas sin expertise en visualización de datos, no hay data analysts en el equipo.')
    
    add_formatted_paragraph(doc, '3. MATERIALES (Datos y Recursos)', bold=True)
    add_formatted_paragraph(doc, 'Causas identificadas:')
    add_formatted_paragraph(doc, '• Calidad de datos deficiente: Datos de origen con errores, información incompleta o desactualizada, datos duplicados o inconsistentes, falta de validación en la fuente.')
    add_formatted_paragraph(doc, '• Fuentes de datos problemáticas: Múltiples fuentes sin integración adecuada, APIs externas inestables, bases de datos con esquemas cambiantes, falta de documentación de estructura de datos.')
    add_formatted_paragraph(doc, '• Documentación insuficiente: No hay diccionario de datos, falta de definición de métricas, reglas de negocio no documentadas, ausencia de especificaciones funcionales.')
    add_formatted_paragraph(doc, '• Recursos de desarrollo inadecuados: Librerías desactualizadas, frameworks obsoletos, falta de herramientas de debugging, no hay ambientes de testing.')
    
    add_formatted_paragraph(doc, '4. MÁQUINAS (Tecnología e Infraestructura)', bold=True)
    add_formatted_paragraph(doc, 'Causas identificadas:')
    add_formatted_paragraph(doc, '• Infraestructura inadecuada: Servidores con recursos limitados, problemas de performance en consultas, timeouts en carga de datos, falta de escalabilidad.')
    add_formatted_paragraph(doc, '• Herramientas de desarrollo obsoletas: IDEs sin plugins de validación, falta de herramientas de profiling, no hay sistemas de monitoreo, ausencia de logging adecuado.')
    add_formatted_paragraph(doc, '• Problemas de integración: APIs mal documentadas, incompatibilidad entre versiones, falta de middleware de integración, problemas de sincronización de datos.')
    add_formatted_paragraph(doc, '• Entorno de desarrollo deficiente: No hay ambientes separados (dev, staging, prod), falta de control de versiones robusto, ausencia de CI/CD, no hay rollback automático.')
    add_formatted_paragraph(doc, '• Bugs en librerías de terceros: Dependencias con errores conocidos, versiones incompatibles, falta de actualizaciones de seguridad.')
    
    add_heading(doc, 'Análisis de Causa Raíz', 2)
    add_formatted_paragraph(doc, 'Causas principales identificadas:', bold=True)
    add_formatted_paragraph(doc, '1. Falta de proceso de QA estructurado (Métodos)')
    add_formatted_paragraph(doc, '2. Equipo sin capacitación especializada en visualización de datos (Personas)')
    add_formatted_paragraph(doc, '3. Datos de origen sin validación (Materiales)')
    add_formatted_paragraph(doc, '4. Ausencia de ambientes de testing (Máquinas)')
    
    add_heading(doc, 'Recomendaciones', 2)
    add_formatted_paragraph(doc, 'Corto plazo: Implementar revisión de código obligatoria, crear casos de prueba para dashboards existentes, validar datos de entrada antes de procesamiento, configurar ambiente de staging.')
    add_formatted_paragraph(doc, 'Mediano plazo: Capacitar al equipo en herramientas de BI, documentar todas las métricas y cálculos, implementar CI/CD con testing automatizado, contratar especialista en visualización de datos.')
    add_formatted_paragraph(doc, 'Largo plazo: Establecer proceso formal de QA, crear data governance framework, modernizar infraestructura tecnológica, implementar monitoreo proactivo de dashboards.')
    
    add_formatted_paragraph(doc, '[NOTA: Incluir diagrama de Ishikawa visual con las 4 categorías]')
    
    doc.add_page_break()
    
    # CONSIGNA 5
    add_heading(doc, 'CONSIGNA 5: Análisis Cuantitativo del Riesgo', 1)
    
    add_heading(doc, 'Riesgos Identificados', 2)
    
    add_formatted_paragraph(doc, 'Riesgo 1: Retraso en la entrega de dashboards')
    add_formatted_paragraph(doc, 'Probabilidad: 25% | Impacto: $2.000.000 | Valor Esperado: $500.000')
    
    add_formatted_paragraph(doc, 'Riesgo 2: Pérdida de confianza de usuarios internos')
    add_formatted_paragraph(doc, 'Probabilidad: 30% | Impacto: $1.500.000 | Valor Esperado: $450.000')
    
    add_formatted_paragraph(doc, 'Riesgo 3: Decisiones erróneas por datos incorrectos')
    add_formatted_paragraph(doc, 'Probabilidad: 10% | Impacto: $5.000.000 | Valor Esperado: $500.000')
    
    add_formatted_paragraph(doc, 'Riesgo 4: Aumento del soporte técnico por reclamos')
    add_formatted_paragraph(doc, 'Probabilidad: 35% | Impacto: $800.000 | Valor Esperado: $280.000')
    
    add_formatted_paragraph(doc, 'Riesgo 5: Pérdida de contrato estratégico')
    add_formatted_paragraph(doc, 'Probabilidad: 5% | Impacto: $10.000.000 | Valor Esperado: $500.000')
    
    add_heading(doc, 'Cálculo del Valor Esperado (VE)', 2)
    add_formatted_paragraph(doc, 'Fórmula: VE = Probabilidad × Impacto', bold=True)
    add_formatted_paragraph(doc, 'Riesgo 1: 0.25 × $2.000.000 = $500.000')
    add_formatted_paragraph(doc, 'Riesgo 2: 0.30 × $1.500.000 = $450.000')
    add_formatted_paragraph(doc, 'Riesgo 3: 0.10 × $5.000.000 = $500.000')
    add_formatted_paragraph(doc, 'Riesgo 4: 0.35 × $800.000 = $280.000')
    add_formatted_paragraph(doc, 'Riesgo 5: 0.05 × $10.000.000 = $500.000')
    
    add_heading(doc, 'Análisis de Resultados', 2)
    add_formatted_paragraph(doc, 'Riesgos de Mayor Impacto (VE = $500.000):', bold=True)
    add_formatted_paragraph(doc, 'Hay un empate triple entre Riesgo 1 (Retraso en la entrega de dashboards), Riesgo 3 (Decisiones erróneas por datos incorrectos), y Riesgo 5 (Pérdida de contrato estratégico).')
    
    add_formatted_paragraph(doc, 'Riesgo de MAYOR IMPACTO: Riesgo 3 - Decisiones erróneas por datos incorrectos', bold=True)
    
    add_formatted_paragraph(doc, 'Justificación:', bold=True)
    add_formatted_paragraph(doc, 'Aunque los tres riesgos tienen el mismo valor esperado ($500.000), el Riesgo 3 es el más crítico por las siguientes razones:')
    add_formatted_paragraph(doc, '1. Impacto catastrófico: $5.000.000 es el impacto más alto de todos los riesgos')
    add_formatted_paragraph(doc, '2. Consecuencias en cascada: Puede desencadenar los otros riesgos (pérdida de confianza, pérdida de contratos)')
    add_formatted_paragraph(doc, '3. Daño reputacional: Decisiones erróneas pueden afectar la credibilidad de la empresa a largo plazo')
    add_formatted_paragraph(doc, '4. Impacto en el negocio del cliente: Puede causar pérdidas financieras significativas a los clientes')
    add_formatted_paragraph(doc, '5. Responsabilidad legal: Posibles demandas por daños causados por información incorrecta')
    
    add_formatted_paragraph(doc, 'Priorización de riesgos:', bold=True)
    add_formatted_paragraph(doc, '1. CRÍTICO: Riesgo 3 (VE: $500.000, Impacto: $5.000.000)')
    add_formatted_paragraph(doc, '2. ALTO: Riesgo 1 y 5 (VE: $500.000 cada uno)')
    add_formatted_paragraph(doc, '3. MEDIO: Riesgo 2 (VE: $450.000)')
    add_formatted_paragraph(doc, '4. BAJO: Riesgo 4 (VE: $280.000)')
    
    doc.add_page_break()
    
    add_heading(doc, 'Planificación de Respuestas a Riesgos', 1)
    
    add_heading(doc, 'RIESGO 3: Decisiones erróneas por datos incorrectos', 2)
    
    add_heading(doc, 'Respuesta 1: MITIGAR (Estrategia Proactiva)', 3)
    add_formatted_paragraph(doc, 'Tipo de respuesta: MITIGAR - Reducir la probabilidad y/o el impacto del riesgo', bold=True)
    
    add_formatted_paragraph(doc, 'Acciones específicas:', bold=True)
    add_formatted_paragraph(doc, '1. Implementar validación de datos en múltiples capas: Validación en la fuente de datos (base de datos), validación en el backend antes de procesar, validación en el frontend antes de visualizar, implementar checksums y controles de integridad.')
    
    add_formatted_paragraph(doc, '2. Crear proceso de revisión de cálculos: Revisión por pares de todas las fórmulas, validación cruzada con cálculos manuales, documentación de lógica de negocio, aprobación de stakeholders antes de deployment.')
    
    add_formatted_paragraph(doc, '3. Implementar testing automatizado: Unit tests para cada cálculo, integration tests para flujos completos, tests de regresión para evitar errores recurrentes, cobertura de código mínima del 80%.')
    
    add_formatted_paragraph(doc, '4. Sistema de alertas tempranas: Monitoreo de anomalías en datos, alertas automáticas cuando valores están fuera de rango esperado, dashboard de salud de datos en tiempo real, notificaciones a administradores ante inconsistencias.')
    
    add_formatted_paragraph(doc, '5. Capacitación del equipo: Training en mejores prácticas de data quality, certificaciones en herramientas de BI, workshops sobre lógica de negocio.')
    
    add_formatted_paragraph(doc, 'Impacto esperado:', bold=True)
    add_formatted_paragraph(doc, '• Reducir probabilidad del 10% al 3%')
    add_formatted_paragraph(doc, '• Reducir impacto de $5.000.000 a $2.000.000')
    add_formatted_paragraph(doc, '• Nuevo VE: 0.03 × $2.000.000 = $60.000 (reducción del 88%)')
    add_formatted_paragraph(doc, '• Costo de implementación: $150.000')
    add_formatted_paragraph(doc, '• ROI: 193% de retorno')
    
    add_heading(doc, 'Respuesta 2: TRANSFERIR (Estrategia de Compartir Riesgo)', 3)
    add_formatted_paragraph(doc, 'Tipo de respuesta: TRANSFERIR - Trasladar el impacto del riesgo a un tercero', bold=True)
    
    add_formatted_paragraph(doc, 'Acciones específicas:', bold=True)
    add_formatted_paragraph(doc, '1. Contratar seguro de responsabilidad profesional: Póliza de seguro de errores y omisiones (E&O Insurance), cobertura específica para errores en software de gestión empresarial, límite de cobertura: $10.000.000, incluye defensa legal y compensación a clientes afectados.')
    
    add_formatted_paragraph(doc, '2. Outsourcing de auditoría de datos: Contratar empresa especializada en data quality, auditorías trimestrales de dashboards críticos, certificación de precisión de cálculos, responsabilidad compartida con el auditor.')
    
    add_formatted_paragraph(doc, '3. Cláusulas contractuales: Incluir disclaimers en contratos con clientes, limitar responsabilidad a casos de negligencia grave, establecer proceso de validación conjunta con cliente, definir responsabilidades compartidas en la interpretación de datos.')
    
    add_formatted_paragraph(doc, '4. Partnership con proveedor de plataforma de BI: Utilizar plataforma enterprise (Tableau, Power BI, Qlik), aprovechar garantías del proveedor, soporte técnico especializado incluido, actualizaciones y parches de seguridad automáticos.')
    
    add_formatted_paragraph(doc, '5. Servicio de validación de terceros: Contratar servicio de validación de datos antes de cada release, certificación de calidad por entidad externa, reporte de conformidad para clientes.')
    
    add_formatted_paragraph(doc, 'Impacto esperado:', bold=True)
    add_formatted_paragraph(doc, '• Probabilidad se mantiene en 10%')
    add_formatted_paragraph(doc, '• Impacto financiero directo reducido a $500.000 (el resto cubierto por seguro)')
    add_formatted_paragraph(doc, '• Nuevo VE: 0.10 × $500.000 = $50.000 (reducción del 90%)')
    add_formatted_paragraph(doc, '• Costo de implementación: $180.000 anuales')
    add_formatted_paragraph(doc, '• ROI: 150% de retorno')
    
    add_heading(doc, 'Resumen de Estrategias de Respuesta', 2)
    add_formatted_paragraph(doc, 'Riesgo 3 - Respuesta 1 (MITIGAR): VE Original $500.000 → VE Nuevo $60.000 | Reducción 88% | Costo $150.000 | ROI 193%')
    add_formatted_paragraph(doc, 'Riesgo 3 - Respuesta 2 (TRANSFERIR): VE Original $500.000 → VE Nuevo $50.000 | Reducción 90% | Costo $180.000 | ROI 150%')
    
    add_formatted_paragraph(doc, 'Recomendación final:', bold=True)
    add_formatted_paragraph(doc, 'Implementar Respuesta 1 (MITIGAR) para el Riesgo 3, ya que ofrece la mayor reducción de riesgo con ROI positivo y ataca la causa raíz del problema. Alternativamente, se puede combinar ambas estrategias para una protección más completa.')
    
    doc.add_page_break()
    
    # Conclusión
    add_heading(doc, 'Conclusión', 1)
    add_formatted_paragraph(doc, 'Este examen parcial ha abordado aspectos fundamentales de la gestión de proyectos:')
    add_formatted_paragraph(doc, '1. Estructuras organizacionales: La transición de funcional a matricial mejora la coordinación y autoridad del PM.')
    add_formatted_paragraph(doc, '2. Triple restricción: Los cambios en costo y tiempo tienen impactos significativos en alcance y calidad.')
    add_formatted_paragraph(doc, '3. Metodologías ágiles: Kanban proporciona flexibilidad y visibilidad en proyectos de data science.')
    add_formatted_paragraph(doc, '4. Análisis de causas: El diagrama de Ishikawa identifica causas raíz en múltiples dimensiones.')
    add_formatted_paragraph(doc, '5. Gestión de riesgos: El análisis cuantitativo permite priorizar y planificar respuestas efectivas.')
    add_formatted_paragraph(doc, 'La gestión efectiva de proyectos requiere un enfoque holístico que considere estructura, procesos, metodologías y riesgos de manera integrada.')
    
    # Save document
    doc.save('/vercel/sandbox/Examen_Parcial_Gestion_Proyectos_RESUELTO.docx')
    print("✓ Documento creado exitosamente: Examen_Parcial_Gestion_Proyectos_RESUELTO.docx")

if __name__ == "__main__":
    create_exam_document()
