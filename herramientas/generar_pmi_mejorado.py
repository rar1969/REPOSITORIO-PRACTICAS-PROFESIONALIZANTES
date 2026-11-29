# -*- coding: utf-8 -*-
"""
Generador del Proyecto de Mejora Institucional (PMI) Mejorado - Versión 4
Escuela Agrotécnica Mariano Ramos (CUE 900063400) - La Ramada, Burruyacú, Tucumán.

Integra todos los datos oficiales verificados del repositorio de la DETyFP:
- Oferta Educativa - 08 - 02.xlsx (Matrícula y repitencia por año 1° a 7°, Directora, Domicilio, Coordenadas, Circuito I)
- Copia de Informe PP 2026.xlsx (Acta Acuerdo firmada en SEE con Cooperativa Unión y Progreso para 10 alumnos, y 4 Proyectos Internos de PP)
- data/escuelas.json y data/georreferencia_pp_2026.csv (Comparativa con las 39 escuelas técnicas y 16 agrotécnicas de Tucumán)
- data/otras-instituciones.csv (Misión Cultural Rural y Doméstica N.° 11 en La Ramada)

Produce:
1. pmi-mariano-ramos-apa7-print.html (Maquetado APA 7 listo para exportación PDF exacta)
2. PMI_Mariano_Ramos_Practica_II_v4_Mejorado.docx (Documento Word OpenXML nativo con formato APA 7)
"""

import zipfile
import xml.sax.saxutils as saxutils
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
HTML_PRINT_OUT = BASE_DIR / "pmi-mariano-ramos-apa7-print.html"
DOCX_OUT = BASE_DIR / "PMI_Mariano_Ramos_Practica_II_v4_Mejorado.docx"


# ==============================================================================
# 1. GENERACIÓN DEL HTML MAESTRO CON FORMATO ACADÉMICO APA 7 PARA EL PDF MEJORADO
# ==============================================================================

HTML_APA7_CONTENT = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Proyecto de Mejora en la ETP – ISET | PMI Escuela Agrotécnica Mariano Ramos (v4 Mejorado)</title>
  <style>
    @page {
      size: A4 portrait;
      margin: 2.54cm;
    }

    * {
      box-sizing: border-box;
    }

    body {
      font-family: "Times New Roman", Times, Georgia, serif;
      font-size: 12pt;
      line-height: 2.0;
      color: #000000;
      background: #ffffff;
      margin: 0;
      padding: 0;
    }

    .page-container {
      max-width: 21cm;
      margin: 0 auto;
    }

    /* Portada Institucional y Académica */
    .cover-page {
      page-break-after: always;
      text-align: center;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 24.2cm;
      padding-top: 0.4cm;
      padding-bottom: 0.4cm;
    }

    .cover-logo {
      width: 220px;
      height: auto;
      margin: 0 auto 8px auto;
    }

    .cover-ministry {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 10.5pt;
      font-weight: bold;
      letter-spacing: 0.08em;
      color: #1b365d;
      text-transform: uppercase;
      line-height: 1.4;
      margin: 0;
    }

    .cover-res {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 9.5pt;
      font-style: italic;
      color: #4a5568;
      line-height: 1.3;
      margin: 2px 0 12px 0;
    }

    .cover-rule {
      border: none;
      border-top: 2px solid #1b365d;
      margin: 10px 0;
    }

    .cover-header-iset {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 11pt;
      font-weight: bold;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #1B4332;
      margin: 8px 0 4px 0;
      line-height: 1.4;
    }

    .cover-subject {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 12pt;
      font-weight: bold;
      color: #111111;
      line-height: 1.4;
      margin: 4px 0 14px 0;
    }

    .cover-tfi {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 11pt;
      font-weight: bold;
      letter-spacing: 0.18em;
      color: #1b365d;
      text-transform: uppercase;
      line-height: 1.5;
      margin: 0;
    }

    .cover-title {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 18pt;
      font-weight: bold;
      color: #111111;
      line-height: 1.28;
      margin: 14px auto 8px auto;
      max-width: 92%;
    }

    .cover-subtitle {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 13pt;
      font-weight: bold;
      color: #374151;
      line-height: 1.35;
      margin: 0 auto 14px auto;
    }

    .cover-section-label {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 9.5pt;
      font-weight: bold;
      letter-spacing: 0.16em;
      color: #1b365d;
      text-transform: uppercase;
      line-height: 1.4;
      margin: 10px 0 4px 0;
    }

    .cover-names {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 11pt;
      line-height: 1.45;
      color: #111111;
      margin: 0 0 10px 0;
    }

    .cover-meta-box {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 9.5pt;
      line-height: 1.55;
      color: #1f2937;
      margin: 10px auto;
      padding: 10px 16px;
      background-color: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      max-width: 92%;
    }

    .cover-meta-box strong {
      color: #1b365d;
    }

    .cover-footer {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 10pt;
      color: #4b5563;
      line-height: 1.4;
      margin-top: 6px;
    }

    /* Encabezados APA 7 */
    h2.apa-level-1 {
      font-family: "Times New Roman", Times, serif;
      font-size: 12pt;
      font-weight: bold;
      text-align: center;
      margin: 24pt 0 12pt 0;
      line-height: 2.0;
      page-break-after: avoid;
    }

    h3.apa-level-2 {
      font-family: "Times New Roman", Times, serif;
      font-size: 12pt;
      font-weight: bold;
      text-align: left;
      margin: 18pt 0 6pt 0;
      line-height: 2.0;
      page-break-after: avoid;
    }

    h4.apa-level-3 {
      font-family: "Times New Roman", Times, serif;
      font-size: 12pt;
      font-weight: bold;
      font-style: italic;
      text-align: left;
      margin: 12pt 0 4pt 0;
      line-height: 2.0;
      page-break-after: avoid;
    }

    p {
      margin: 0 0 0 0;
      text-indent: 1.27cm;
      text-align: left;
      line-height: 2.0;
    }

    p.no-indent {
      text-indent: 0;
    }

    p.centered-bold {
      text-indent: 0;
      font-weight: bold;
      margin-bottom: 12pt;
    }

    ul.apa-list, ol.apa-list {
      margin: 6pt 0 12pt 1.27cm;
      padding-left: 0.6cm;
      line-height: 2.0;
    }

    ul.apa-list li, ol.apa-list li {
      margin-bottom: 4pt;
    }

    /* Tablas APA 7 */
    .apa-table-block {
      margin: 18pt 0;
      page-break-inside: avoid;
      line-height: 1.35;
    }

    .apa-table-num {
      font-weight: bold;
      font-style: normal;
      text-indent: 0;
      margin: 0 0 2pt 0;
      line-height: 1.5;
    }

    .apa-table-title {
      font-style: italic;
      font-weight: normal;
      text-indent: 0;
      margin: 0 0 6pt 0;
      line-height: 1.5;
    }

    table.apa-table {
      width: 100%;
      border-collapse: collapse;
      border-top: 1.5pt solid #000000;
      border-bottom: 1.5pt solid #000000;
      font-size: 10.5pt;
      line-height: 1.35;
      margin-bottom: 6pt;
    }

    table.apa-table thead th {
      border-bottom: 1pt solid #000000;
      padding: 5pt 6pt;
      text-align: left;
      font-weight: bold;
      vertical-align: bottom;
    }

    table.apa-table tbody td {
      padding: 4.5pt 6pt;
      vertical-align: top;
    }

    table.apa-table tbody tr.subtotal-row td {
      border-top: 0.75pt solid #000000;
      font-weight: bold;
    }

    table.apa-table tbody tr.total-row td {
      border-top: 1pt solid #000000;
      font-weight: bold;
    }

    .num-col {
      text-align: center !important;
    }

    .apa-table-note {
      font-size: 10pt;
      line-height: 1.45;
      text-indent: 0;
      margin: 4pt 0 0 0;
    }

    /* Bibliografía con sangría francesa APA 7 */
    .apa-bib-item {
      text-indent: -1.27cm;
      padding-left: 1.27cm;
      margin: 0 0 10pt 0;
      line-height: 2.0;
      word-break: break-word;
    }

    @media screen {
      body {
        background: #e5e7eb;
        padding: 2rem 1rem;
      }
      .page-container {
        background: #ffffff;
        padding: 2.54cm;
        box-shadow: 0 10px 30px rgba(0,0,0,0.12);
      }
    }
  </style>
</head>
<body>
  <div class="page-container">

    <!-- ==================== PORTADA ==================== -->
    <div class="cover-page">
      <div>
        <img src="img/logo_tucuman.png" alt="Ministerio de Educación de Tucumán" class="cover-logo">
        <p class="cover-ministry">Ministerio de Educación de Tucumán</p>
        <p class="cover-res">Profesorado en Educación Secundaria de la Modalidad Técnico Profesional en Concurrencia con Título de Base con Orientación Científico-Tecnológica (Res. Min. N.º 1400/5 MEd)</p>
        <hr class="cover-rule">
      </div>

      <div>
        <p class="cover-header-iset">Proyecto de Mejora en la ETP – ISET</p>
        <p class="cover-subject">Práctica II: Proyectos de Mejora en la Educación Técnico Profesional</p>
        <p class="cover-tfi">Trabajo Final Integrador</p>
        <p class="cover-tfi" style="font-size: 10pt; margin-top: 2px;">Proyecto de Mejora Institucional (PMI)</p>
        <h1 class="cover-title">Fortalecimiento y sistematización de las Prácticas Profesionalizantes</h1>
        <p class="cover-subtitle">en la Escuela Agrotécnica Mariano Ramos (La Ramada, Burruyacú)</p>
      </div>

      <div>
        <hr class="cover-rule">
        <p class="cover-section-label">Integrantes</p>
        <p class="cover-names">
          María Milagro Gálvez Palermo<br>
          Lucas Ramiro García Martínez<br>
          Rodolfo Aldo Rodríguez<br>
          Ricardo Darío Toloza<br>
          Andrés Gustavo Inga
        </p>

        <p class="cover-section-label">Docentes</p>
        <p class="cover-names" style="margin-bottom: 6px;">Prof. Federico Ysla · Prof. Noelia Mercado</p>

        <div class="cover-meta-box">
          <strong>Escuela asociada:</strong> Escuela Agrotécnica Mariano Ramos (CUE 900063400 / ID DETyFP ESC-11)<br>
          <strong>Domicilio y localidad:</strong> 24 de Septiembre S/N.°, La Ramada, Comuna Rural La Ramada y La Cruz, Departamento Burruyacú, Tucumán (Circuito I)<br>
          <strong>Orientación:</strong> Técnico en Producción Agropecuaria (Res. Min. N.º 106/5)<br>
          <strong>Conducción institucional:</strong> Prof. María Paula Orse (Directora)<br>
          <strong>Implementación prevista:</strong> Ciclo lectivo 2027 · <strong>Cohorte:</strong> 2026
        </div>

        <hr class="cover-rule">
        <p class="cover-footer">San Miguel de Tucumán, noviembre de 2026</p>
      </div>
    </div>

    <!-- ==================== 1. TEMA A ABORDAR ==================== -->
    <h2 class="apa-level-1">1. Tema a abordar</h2>
    <p class="centered-bold">Fortalecimiento y sistematización de las Prácticas Profesionalizantes como puente entre la escuela y el territorio productivo en la Escuela Agrotécnica Mariano Ramos.</p>
    <p>El proyecto aborda la organización institucional de las Prácticas Profesionalizantes (PP) del ciclo superior de la orientación Técnico en Producción Agropecuaria (Resolución Ministerial N.º 106/5). Se propone convertir los vínculos territoriales y proyectos formativos existentes en un dispositivo institucional planificado, formalizado mediante convenios y actas acuerdo, articulado con los espacios curriculares de aulas y talleres, soportado por una aplicación digital de gestión y sistemáticamente evaluado.</p>

    <!-- ==================== 2. FUNDAMENTACIÓN Y ANTECEDENTES ==================== -->
    <h2 class="apa-level-1">2. Fundamentación y antecedentes</h2>

    <h3 class="apa-level-2">2.1 Marco normativo</h3>
    <p>Las Prácticas Profesionalizantes son estrategias y actividades formativas que forman parte de la propuesta curricular y buscan que los estudiantes consoliden, integren y amplíen las capacidades y saberes propios del perfil profesional. Son organizadas por la institución educativa, pueden desarrollarse dentro o fuera de ella y se referencian en situaciones reales de trabajo (Consejo Federal de Educación [CFE], 2008, 2014).</p>
    <p>Este encuadre se apoya en la Ley N.º 26.058 de Educación Técnico Profesional (2005), que establece la vinculación de la modalidad con el mundo del trabajo y la producción. Las PP se distinguen del régimen de pasantías regulado por la Ley N.º 26.427 (2008): no constituyen una relación laboral ni reemplazan puestos de trabajo, sino que configuran un espacio curricular bajo responsabilidad pedagógica e institucional de la escuela. La Resolución CFE N.º 283/16 (CFE, 2016) enmarca, además, las líneas de mejora continua de la modalidad en las que se inscriben los planes institucionales como el presente.</p>
    <p>En el plano jurisdiccional, la Resolución Ministerial N.º 0071/5 (MEd)-19 del Ministerio de Educación de Tucumán regula las PP en las escuelas técnicas y agrotécnicas de la provincia. Fija una carga mínima obligatoria de 200 horas reloj como requisito para la titulación, exige cobertura de seguro escolar provincial y establece una relación máxima de un docente tutor cada 20 estudiantes (Ministerio de Educación de Tucumán, 2019). Esta normativa da marco directo al presente proyecto: la formalización de la red de entidades receptoras, el circuito de planificación curricular, la articulación entre proyectos internos y externos y el sistema digital de registro y evaluación que se proponen se ajustan estrictamente a sus disposiciones.</p>

    <h3 class="apa-level-2">2.2 Marco teórico</h3>
    <p>La práctica docente en la escuela técnica transcurre en lo que Schön (1992) denomina «zonas de pantano»: situaciones inciertas, singulares y complejas que no se resuelven aplicando recetas técnicas previamente establecidas. El Proyecto de Mejora Institucional (PMI) se concibe como un dispositivo reflexivo y participativo para leer esas zonas críticas y actuar sobre ellas de manera colegiada.</p>
    <p>Para su diseño se adopta la planificación estratégica situacional de Matus (1987), que organiza la acción pública e institucional en cuatro momentos encadenados. El documento sigue esa arquitectura metodológica, como se sintetiza en la Tabla 1.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 1</p>
      <p class="apa-table-title">Momentos de la planificación estratégica situacional y apartados del PMI</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Momento</th>
            <th>Pregunta que orienta</th>
            <th>Apartado del PMI</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Explicativo</td>
            <td>¿Qué es, qué fue y qué tiende a ser?</td>
            <td>3. Diagnóstico y 4. Problema</td>
          </tr>
          <tr>
            <td>Normativo</td>
            <td>¿Qué debe ser?</td>
            <td>5. Objetivos</td>
          </tr>
          <tr>
            <td>Estratégico</td>
            <td>¿Qué puede ser y con quiénes?</td>
            <td>6. Estrategia y mapa de actores</td>
          </tr>
          <tr>
            <td>Táctico-operacional</td>
            <td>¿Qué hacer y cómo verificarlo?</td>
            <td>6.c Monitoreo y 7. Cronograma</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir de Matus (1987).</p>
    </div>

    <p>Las investigaciones sobre inserción laboral de jóvenes egresados de la educación secundaria técnica destacan el peso decisivo de las experiencias formativas en ambientes reales de trabajo y de las redes interinstitucionales en sus trayectorias educativas y ocupacionales (Jacinto, 2018). En un territorio rural como Burruyacú, donde el modelo agroexportador intensivo en capital y tecnología no generó oportunidades proporcionales para las juventudes locales (Del Castillo y Garay, 2023), la sistematización de las PP constituye una estrategia de desarrollo local endógeno para tender puentes estables entre la formación agrotécnica y el entramado socioproductivo.</p>

    <h3 class="apa-level-2">2.3 Antecedentes institucionales y registros de la DETyFP</h3>
    <ul class="apa-list">
      <li><strong>Vínculos territoriales relevados en trabajo de campo:</strong> En la observación institucional realizada por el equipo el 23 de septiembre de 2026, en el marco de Práctica I (entrevista al Ing. Jorge Latife), la escuela informó que desarrolla experiencias de PP en articulación con la Asociación de Productores Agrícolas y Ganaderos del Norte (APRONOR), el Instituto Nacional de Tecnología Agropecuaria (INTA), la Estación Experimental Agroindustrial Obispo Colombres (EEAOC) y la Cooperativa Unión y Progreso Ltda. de La Ramada.</li>
      <li><strong>Participación en Expo Apronor 2025:</strong> Estudiantes del ciclo superior participaron activamente de la exposición agroindustrial en La Ramada de Abajo, y la conducción escolar destacó el evento como un espacio estratégico de vinculación con productores y empresas de maquinaria y servicios agrícolas para ampliar las prácticas (Ministerio de Educación de Tucumán, 2025a).</li>
      <li><strong>Estado real de formalización en los registros 2026 de la DETyFP:</strong> El relevamiento del <em>Informe de Actas Acuerdo Firmadas 2026 de Prácticas Profesionalizantes Externas</em> y del registro de <em>Proyectos Internos de PP 2026</em> de la Dirección de Educación Técnica y Formación Profesional (DETyFP, 2026a) permitió verificar empíricamente la situación documental de la escuela:
        <ol class="apa-list">
          <li>En <strong>PP Externas</strong> (Orden N.º 75 del padrón provincial), la Escuela Agrotécnica Mariano Ramos registra <strong>una (1) única Acta Acuerdo firmada por la Secretaría de Estado de Educación (SEE)</strong> durante 2026, suscripta con la <strong>Cooperativa Unión y Progreso Ltda. de La Ramada</strong> (Ruta Provincial 317 Km 7,5, La Ramada de Abajo, coordenadas -26.681762, -64.934997, a 1,26 km del edificio escolar), con cobertura para <strong>10 estudiantes</strong>.</li>
          <li>Por el contrario, los vínculos pedagógicos informados con <strong>APRONOR, el INTA y la EEAOC no figuran con actas acuerdo externas registradas para la E.A. Mariano Ramos en el padrón 2026 de la DETyFP</strong> (a diferencia de otras instituciones del sistema, como la Escuela Agrotécnica Ing. Agr. Jorge Palacios de Famaillá o la Escuela Agrotécnica Los Sarmiento, que sí registran actas firmadas con la EEAOC en el mismo informe oficial).</li>
          <li>En <strong>PP Internas</strong> (Orden N.º 12 de escuelas agrotécnicas), la institución registra <strong>cuatro (4) proyectos internos de Prácticas Profesionalizantes</strong> ejecutados en su predio productivo «La Agronomía», sobre un total de 62 proyectos internos en las escuelas agrotécnicas de la provincia y 179 en toda la modalidad ETP.</li>
        </ol>
      </li>
      <li><strong>Marco de gobernanza jurisdiccional:</strong> La DETyFP coordina las PP a escala provincial, administra el repositorio de modelos de convenios marco, actas acuerdo, seguros escolares y bitácoras, y está facultada para refrendar los acuerdos interinstitucionales con entidades del sector socioproductivo.</li>
    </ul>

    <!-- ==================== 3. DIAGNÓSTICO ==================== -->
    <h2 class="apa-level-1">3. Diagnóstico, caracterización de la institución y su entorno</h2>
    <p>El diagnóstico sigue la estructura analítica propuesta por la Universidad Pedagógica Nacional (2022) en «Análisis del entorno socio productivo, económico, laboral y educativo»: caracterización institucional (incluyendo su matrícula real por año de estudio), dinámica demográfica y productiva del territorio, estructura y cobertura del sistema educativo (provincial, departamental y de la red ETP), nivel educativo de la población y mercado de trabajo.</p>
    <p>Cada indicador se consigna con su desagregación geográfica (provincia, departamento, municipio/comuna, localidad o establecimiento escolar), su año de referencia y su fuente oficial. Para el entorno territorial se utilizan los resultados definitivos del Censo Nacional de Población, Hogares y Viviendas 2022 procesados por departamento (INDEC, 2023a, 2023b, 2024), mientras que para la institución y la red provincial de ETP se integran los registros oficiales 2025/2026 de la DETyFP (Oferta Educativa, Padrón Georreferenciado e Informe Provincial de PP 2026).</p>

    <h3 class="apa-level-2">3.1 Caracterización de la institución y matrícula por año de estudio</h3>
    <p>La Escuela Agrotécnica Mariano Ramos es una institución educativa secundaria de la modalidad Técnico Profesional de gestión estatal (CUE 900063400 / código padrón DETyFP ESC-11), perteneciente al Circuito I de Supervisión, que otorga el título de Técnico en Producción Agropecuaria (Resolución Ministerial N.º 106/5). Su edificio principal se emplaza en calle 24 de Septiembre S/N.°, en la localidad de La Ramada (código Georef 90007050), Comuna Rural La Ramada y La Cruz, departamento Burruyacú (coordenadas exactas verificadas sobre el edificio: latitud -26.687221, longitud -64.946104), a 31 km al noreste de San Miguel de Tucumán. Su conducción está a cargo de la Prof. María Paula Orse (DETyFP, 2026b).</p>
    <p>A partir de la observación de campo realizada en Práctica I y del relevamiento oficial de Oferta Educativa de la DETyFP (2026b), se destacan los siguientes rasgos organizacionales, pedagógicos y de trayectoria estudiantil:</p>
    <ul class="apa-list">
      <li><strong>Régimen y asistencia:</strong> Funciona en jornada completa (doble escolaridad) con servicio de comedor escolar. Una proporción significativa del estudiantado se traslada diariamente en transporte público interurbano desde parajes y localidades vecinas del departamento Burruyacú y del norte de Cruz Alta.</li>
      <li><strong>Entornos formativos («La Agronomía»):</strong> A media cuadra del edificio áulico principal se ubica el campo de prácticas «La Agronomía», equipado con parcelas de cultivos extensivos y hortícolas, invernadero, vivero, pañol de herramientas y un galpón formativo donde también se dictan talleres del ciclo básico.</li>
      <li><strong>Articulación docente-taller y proyectos propios:</strong> Los profesores de aula y los instructores/maestros de enseñanza práctica sostienen un trabajo colaborativo continuo pese a la separación física de media cuadra entre ambos predios. Allí se instrumentan los cuatro proyectos internos de PP registrados ante la DETyFP y proyectos sociocomunitarios como «La mesa de mi tierra».</li>
    </ul>

    <p>El procesamiento de la planilla oficial de matrícula por curso y condición de ingreso/repitencia de la DETyFP (2026b) permite superar la falta de datos desagregados en bases nacionales anonimizadas y reconstruir la pirámide real de matrícula de la Escuela Agrotécnica Mariano Ramos, que se presenta en la Tabla 2.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 2</p>
      <p class="apa-table-title">Matrícula y repitencia por ciclo y año de estudio en la Escuela Agrotécnica Mariano Ramos (CUE 9000634)</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Ciclo / Orientación</th>
            <th>Año de estudio</th>
            <th class="num-col">Promovidos / Ingreso</th>
            <th class="num-col">Repitentes</th>
            <th class="num-col">Matrícula total</th>
            <th class="num-col">Repitencia (%)</th>
            <th class="num-col">Peso s/total (%)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Ciclo Básico</td>
            <td>1.º año</td>
            <td class="num-col">58</td>
            <td class="num-col">12</td>
            <td class="num-col">70</td>
            <td class="num-col">17,1</td>
            <td class="num-col">30,4</td>
          </tr>
          <tr>
            <td>Ciclo Básico</td>
            <td>2.º año</td>
            <td class="num-col">49</td>
            <td class="num-col">9</td>
            <td class="num-col">58</td>
            <td class="num-col">15,5</td>
            <td class="num-col">25,2</td>
          </tr>
          <tr>
            <td>Ciclo Básico</td>
            <td>3.º año</td>
            <td class="num-col">36</td>
            <td class="num-col">7</td>
            <td class="num-col">43</td>
            <td class="num-col">16,3</td>
            <td class="num-col">18,7</td>
          </tr>
          <tr class="subtotal-row">
            <td colspan="2">Subtotal Ciclo Básico</td>
            <td class="num-col">143</td>
            <td class="num-col">28</td>
            <td class="num-col">171</td>
            <td class="num-col">16,4</td>
            <td class="num-col">74,3</td>
          </tr>
          <tr>
            <td>Ciclo Superior (Prod. Agropecuaria)</td>
            <td>4.º año</td>
            <td class="num-col">25</td>
            <td class="num-col">0</td>
            <td class="num-col">25</td>
            <td class="num-col">0,0</td>
            <td class="num-col">10,9</td>
          </tr>
          <tr>
            <td>Ciclo Superior (Prod. Agropecuaria)</td>
            <td>5.º año</td>
            <td class="num-col">12</td>
            <td class="num-col">0</td>
            <td class="num-col">12</td>
            <td class="num-col">0,0</td>
            <td class="num-col">5,2</td>
          </tr>
          <tr>
            <td>Ciclo Superior (Prod. Agropecuaria)</td>
            <td>6.º año</td>
            <td class="num-col">12</td>
            <td class="num-col">1</td>
            <td class="num-col">13</td>
            <td class="num-col">7,7</td>
            <td class="num-col">5,7</td>
          </tr>
          <tr>
            <td>Ciclo Superior (Prod. Agropecuaria)</td>
            <td>7.º año (Practicantes PP)</td>
            <td class="num-col">9</td>
            <td class="num-col">0</td>
            <td class="num-col">9</td>
            <td class="num-col">0,0</td>
            <td class="num-col">3,9</td>
          </tr>
          <tr class="subtotal-row">
            <td colspan="2">Subtotal Ciclo Superior (Res. 106/5)</td>
            <td class="num-col">58</td>
            <td class="num-col">1</td>
            <td class="num-col">59</td>
            <td class="num-col">1,7</td>
            <td class="num-col">25,7</td>
          </tr>
          <tr class="total-row">
            <td colspan="2">Total Institucional E.A. Mariano Ramos</td>
            <td class="num-col">201</td>
            <td class="num-col">29</td>
            <td class="num-col">230</td>
            <td class="num-col">12,6</td>
            <td class="num-col">100,0</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir del Relevamiento de Oferta Educativa de la Dirección de Educación Técnica y Formación Profesional (DETyFP, 2026b).</p>
    </div>

    <p>Los datos de la Tabla 2 revelan una dinámica crítica en las trayectorias reales de la escuela: mientras que en el Ciclo Básico se concentra el 74,3% del alumnado (171 estudiantes) con una tasa de repitencia elevada del 16,4% (casi cuatro veces el promedio provincial de escuelas técnicas del 4,5%), en el Ciclo Superior la problemática deja de ser la repitencia y pasa a ser el <strong>desgranamiento</strong>. La matrícula cae un 41,9% entre 3.º y 4.º año (de 43 a 25 estudiantes) y vuelve a reducirse a la mitad entre 4.º y 5.º año (de 25 a 12 estudiantes). A 7.º año —el curso responsable de acreditar las 200 horas reloj de PP— llegan únicamente <strong>9 estudiantes</strong> (el 12,9% del tamaño de la cohorte de 1.º año), mientras que 6.º año cuenta con <strong>13 estudiantes</strong> que constituirán la cohorte de practicantes del ciclo lectivo 2027.</p>

    <h3 class="apa-level-2">3.2 Población y territorio</h3>
    <p>El departamento Burruyacú experimentó entre 2010 y 2022 un crecimiento demográfico superior a la media provincial y presenta una estructura poblacional marcadamente joven: el 26,4% de sus habitantes tiene menos de 15 años, frente al 23,2% de Tucumán (INDEC, 2023a). La Tabla 3 sintetiza los indicadores demográficos comparados.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 3</p>
      <p class="apa-table-title">Indicadores demográficos de Burruyacú y de la provincia de Tucumán</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Indicador</th>
            <th class="num-col">Burruyacú</th>
            <th class="num-col">Tucumán</th>
            <th class="num-col">Año</th>
            <th>Fuente</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Población (hab.)</td>
            <td class="num-col">36.951</td>
            <td class="num-col">1.448.188</td>
            <td class="num-col">2010</td>
            <td>INDEC</td>
          </tr>
          <tr>
            <td>Población (hab.)</td>
            <td class="num-col">45.476</td>
            <td class="num-col">1.731.820</td>
            <td class="num-col">2022</td>
            <td>INDEC</td>
          </tr>
          <tr>
            <td>Variación intercensal (%)</td>
            <td class="num-col">23,1</td>
            <td class="num-col">19,6</td>
            <td class="num-col">2010-2022</td>
            <td>Elaboración propia</td>
          </tr>
          <tr>
            <td>Crecimiento anual medio (por mil)</td>
            <td class="num-col">18,0</td>
            <td class="num-col">15,5</td>
            <td class="num-col">2010-2022</td>
            <td>Elaboración propia</td>
          </tr>
          <tr>
            <td>Población de 0 a 14 años (%)</td>
            <td class="num-col">26,4</td>
            <td class="num-col">23,2</td>
            <td class="num-col">2022</td>
            <td>Elaboración propia sobre INDEC</td>
          </tr>
          <tr>
            <td>Población de 65 años y más (%)</td>
            <td class="num-col">8,5</td>
            <td class="num-col">10,5</td>
            <td class="num-col">2022</td>
            <td>Elaboración propia sobre INDEC</td>
          </tr>
          <tr>
            <td>Población de 12 a 17 años (edad de secundaria, %)</td>
            <td class="num-col">10,8</td>
            <td class="num-col">9,7</td>
            <td class="num-col">2022</td>
            <td>Elaboración propia sobre INDEC</td>
          </tr>
          <tr>
            <td>Edad mediana (años)</td>
            <td class="num-col">27</td>
            <td class="num-col">30</td>
            <td class="num-col">2022</td>
            <td>INDEC</td>
          </tr>
          <tr>
            <td>Índice de dependencia potencial</td>
            <td class="num-col">54</td>
            <td class="num-col">51</td>
            <td class="num-col">2022</td>
            <td>INDEC</td>
          </tr>
          <tr>
            <td>Índice de envejecimiento (65 y más cada 100 de 0-14)</td>
            <td class="num-col">32,2</td>
            <td class="num-col">45,4</td>
            <td class="num-col">2022</td>
            <td>Elaboración propia sobre INDEC</td>
          </tr>
          <tr>
            <td>Índice de masculinidad (varones cada 100 mujeres)</td>
            <td class="num-col">101,6</td>
            <td class="num-col">94,2</td>
            <td class="num-col">2022</td>
            <td>Elaboración propia sobre INDEC</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> El total provincial de 1.731.820 habitantes incluye a la población en situación de calle; los cuadros por edad la excluyen (1.731.738), y sobre ellos se calcularon los porcentajes. Variación = (P2022 / P2010 − 1) × 100. Crecimiento anual medio = ln(P2022 / P2010) / t × 1000, con t = 11,56 años entre los censos del 27/10/2010 y el 18/05/2022. Elaboración propia a partir de INDEC (2023a).</p>
    </div>

    <p>En Burruyacú residen 4.933 adolescentes de 12 a 17 años, franja etaria teórica del nivel secundario. El índice de dependencia potencial descendió de 65 en 2010 a 54 en 2022, aunque continúa por encima del registro provincial (INDEC, 2023a).</p>
    <ul class="apa-list">
      <li><strong>Dinámica de La Ramada:</strong> La localidad pasó de 1.409 habitantes en 2010 a 2.293 en 2022, lo que representa un incremento del 62,7% (City Population, s.f.; la cifra de 2022 corresponde a población en viviendas particulares).</li>
      <li><strong>Potencial agroproductivo:</strong> Burruyacú concentró el 44,3% de los granos cosechados en Tucumán en la campaña 2016/17 y lidera la producción provincial de soja, maíz y trigo (Bolsa de Comercio de Rosario, 2018), además de contar con un importante polo citrícola (limón) en el piedemonte y llanura.</li>
      <li><strong>Concentración agraria:</strong> Las explotaciones agropecuarias del departamento se redujeron un 83,2% en tres décadas: pasaron de 1.416 en 1988 a 624 en 2002 y a solo 238 en 2018 (Del Castillo y Garay, 2023). Este modelo intensivo en capital, escala y tecnología demanda perfiles técnicos calificados pero genera pocas plazas laborales directas, excluyendo a los jóvenes que no logran certificar competencias técnicas sólidas.</li>
    </ul>

    <h3 class="apa-level-2">3.3 Estructura y cobertura del sistema educativo y posición en la red ETP provincial</h3>
    <p>En el conjunto de la provincia de Tucumán, las escuelas secundarias de la modalidad Técnico Profesional egresan al 50,0% de sus estudiantes, diez puntos porcentuales por debajo del nivel secundario total (Ministerio de Educación de Tucumán, 2025b), como se observa en la Tabla 4.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 4</p>
      <p class="apa-table-title">Indicadores educativos del nivel secundario y de las escuelas técnicas de Tucumán, ciclo 2023/2024</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Indicador</th>
            <th class="num-col">Secundaria Tucumán (%)</th>
            <th class="num-col">Escuelas técnicas (%)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Promoción efectiva</td>
            <td class="num-col">87,75</td>
            <td class="num-col">85,5</td>
          </tr>
          <tr>
            <td>Repitencia</td>
            <td class="num-col">5,13</td>
            <td class="num-col">4,5</td>
          </tr>
          <tr>
            <td>Abandono interanual</td>
            <td class="num-col">7,12</td>
            <td class="num-col">10,0</td>
          </tr>
          <tr>
            <td>Sobreedad (2024)</td>
            <td class="num-col">12,92</td>
            <td class="num-col">10,3</td>
          </tr>
          <tr>
            <td>Tasa de egreso</td>
            <td class="num-col">59,94</td>
            <td class="num-col">50,0</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Adaptado de Ministerio de Educación de Tucumán (2025b).</p>
    </div>

    <p>El abandono interanual en las escuelas técnicas provinciales alcanza sus valores críticos en 3.º y 4.º año, con picos de 10,2% y 14,4% respectivamente (Ministerio de Educación de Tucumán, 2025b), lo que coincide exactamente con el quiebre de matrícula observado en la Escuela Agrotécnica Mariano Ramos entre 3.º año (43 alumnos), 4.º año (25 alumnos) y 5.º año (12 alumnos). En Burruyacú, según la serie histórica 2001-2020 analizada por Del Castillo y Garay (2023), el abandono interanual en secundaria supera el 12% desde 2015-2016 y se ubica entre los más elevados de la provincia.</p>
    <p>La matrícula secundaria total del departamento se mantuvo estable entre 2013 y 2023, con casi el 95% en el sector estatal, mientras que la matrícula superior no universitaria casi se triplicó en la década (Tabla 5).</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 5</p>
      <p class="apa-table-title">Evolución de la matrícula en el departamento Burruyacú, 2013-2023</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Indicador</th>
            <th class="num-col">2013</th>
            <th class="num-col">2023</th>
            <th class="num-col">Variación</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Matrícula secundaria (alumnos)</td>
            <td class="num-col">4.876</td>
            <td class="num-col">4.836</td>
            <td class="num-col">−0,8%</td>
          </tr>
          <tr>
            <td>Matrícula secundaria en el sector estatal (%)</td>
            <td class="num-col">93,3</td>
            <td class="num-col">94,7</td>
            <td class="num-col">+1,4 pp</td>
          </tr>
          <tr>
            <td>Matrícula superior no universitaria (alumnos)</td>
            <td class="num-col">128</td>
            <td class="num-col">365</td>
            <td class="num-col">×2,85</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Relevamiento Anual al 30 de abril de cada año. Elaboración propia a partir de Departamento de Estadística Educativa (s.f.).</p>
    </div>

    <p>Asimismo, el análisis del padrón provincial 2026 de la DETyFP (39 establecimientos secundarios de ETP: 23 escuelas técnicas y 16 agrotécnicas, más 35 instituciones de Formación Profesional y misiones monotécnicas) permite situar con precisión a la Escuela Agrotécnica Mariano Ramos dentro del subsistema provincial (Tabla 6):</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 6</p>
      <p class="apa-table-title">Posicionamiento de la E.A. Mariano Ramos en la red provincial de ETP y de Prácticas Profesionalizantes (2026)</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Dimensión comparada (DETyFP 2026)</th>
            <th class="num-col">Total ETP Tucumán</th>
            <th class="num-col">Escuelas Agrotécnicas</th>
            <th class="num-col">E.A. Mariano Ramos</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Establecimientos secundarios de ETP</td>
            <td class="num-col">39</td>
            <td class="num-col">16</td>
            <td class="num-col">1 (única en Burruyacú)</td>
          </tr>
          <tr>
            <td>Matrícula en 7.º año (alumnos en condiciones de PP)</td>
            <td class="num-col">1.735</td>
            <td class="num-col">366</td>
            <td class="num-col">9 (2,5% del sector agro)</td>
          </tr>
          <tr>
            <td>Promedio de alumnos de 7.º año por escuela consolidada</td>
            <td class="num-col">46,9</td>
            <td class="num-col">26,1</td>
            <td class="num-col">9,0 (menor cohorte agro)</td>
          </tr>
          <tr>
            <td>Proyectos internos de PP registrados en DETyFP (2026)</td>
            <td class="num-col">179</td>
            <td class="num-col">62</td>
            <td class="num-col">4 (6,5% del sector agro)</td>
          </tr>
          <tr>
            <td>Actas acuerdo de PP externas firmadas en SEE (2026)</td>
            <td class="num-col">98</td>
            <td class="num-col">8</td>
            <td class="num-col">1 (Coop. Unión y Progreso)</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir del Padrón Oficial de Oferta Educativa y del Informe de Actas Acuerdo y Proyectos Internos de PP 2026 de la DETyFP (2026a, 2026b).</p>
    </div>

    <ul class="apa-list">
      <li><strong>Singularidad territorial:</strong> La E.A. Mariano Ramos es la única escuela secundaria técnica o agrotécnica en todo el departamento Burruyacú. Pese a atender un territorio con 4.933 jóvenes en edad de secundaria, su cohorte de 7.º año (9 estudiantes) es la más pequeña entre las 14 escuelas agrotécnicas con ciclo completo de Tucumán (donde el promedio es de 26,1 estudiantes en 7.º año, con establecimientos como Miguel A. Torres con 52, Juan Mantovani con 50 o Juan B. Alberdi con 38).</li>
      <li><strong>Oferta formativa local complementaria:</strong> En la propia localidad de La Ramada funciona la Misión Monotécnica y de Extensión Cultural Rural y Doméstica N.º 11 (CUE 9001567, bajo dirección de la Prof. María Casuchelli), que dicta trayectos de formación profesional; en Villa Burruyacú el Instituto Superior «Integración de las Américas» dicta la Tecnicatura Superior en Administración Agropecuaria, y en La Ramada funciona un anexo del CENT N.º 74 (Del Castillo y Garay, 2023; DETyFP, 2026b).</li>
      <li><strong>Restricción presupuestaria:</strong> Tucumán registró en 2025 el menor gasto educativo anual por alumno del país, estimado en $2,46 millones (La Voz de San Justo, 2026), lo que refuerza la necesidad de optimizar redes locales y convenios con entidades cercanas como la Cooperativa Unión y Progreso y APRONOR.</li>
    </ul>

    <h3 class="apa-level-2">3.4 Nivel educativo de la población</h3>
    <p>Burruyacú presenta el valor más crítico de privación socioeducativa de toda la provincia en el Índice de Contexto Social de la Educación (ICSE 2022): 0,396, seguido por Graneros (0,371), en contraste con Capital (0,230) y Yerba Buena (0,159) (Secretaría de Educación y Organización de Estados Iberoamericanos, 2025). La asistencia escolar es equivalente al promedio provincial en el nivel inicial y primario, pero cae 8,9 puntos porcentuales entre los 15 y 17 años (77,1% frente a 86,0% en Tucumán) y se desploma a 26,5% entre los 18 y 24 años (Tabla 7).</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 7</p>
      <p class="apa-table-title">Tasa de asistencia escolar por grupo de edad, Burruyacú y Tucumán, 2022</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Grupo de edad</th>
            <th class="num-col">Burruyacú (%)</th>
            <th class="num-col">Tucumán (%)</th>
            <th class="num-col">Diferencia (pp)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>4 y 5 años</td>
            <td class="num-col">94,4</td>
            <td class="num-col">93,6</td>
            <td class="num-col">+0,8</td>
          </tr>
          <tr>
            <td>6 a 11 años</td>
            <td class="num-col">95,1</td>
            <td class="num-col">96,5</td>
            <td class="num-col">−1,4</td>
          </tr>
          <tr>
            <td>12 a 17 años</td>
            <td class="num-col">84,4</td>
            <td class="num-col">90,2</td>
            <td class="num-col">−5,8</td>
          </tr>
          <tr>
            <td>15 a 17 años</td>
            <td class="num-col">77,1</td>
            <td class="num-col">86,0</td>
            <td class="num-col">−8,9</td>
          </tr>
          <tr>
            <td>18 a 24 años</td>
            <td class="num-col">26,5</td>
            <td class="num-col">46,1</td>
            <td class="num-col">−19,6</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Población en viviendas particulares. Elaboración propia a partir de INDEC (2023b), cuadros 1.24 y 1.24.1.</p>
    </div>

    <p>En la población adulta (25 años y más), la brecha estructural es aún más pronunciada: solo el 23,0% de los habitantes de Burruyacú completó el nivel secundario o superior, menos de la mitad que el registro provincial del 47,2% (Tabla 8). Tres de cada cuatro adultos del departamento no lograron finalizar la escuela secundaria.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 8</p>
      <p class="apa-table-title">Máximo nivel educativo alcanzado por la población de 25 años y más, Burruyacú y Tucumán, 2022</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Máximo nivel alcanzado</th>
            <th class="num-col">Burruyacú (%)</th>
            <th class="num-col">Tucumán (%)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Hasta secundario incompleto (incluye nunca asistió)</td>
            <td class="num-col">77,0</td>
            <td class="num-col">52,8</td>
          </tr>
          <tr>
            <td>Secundario completo</td>
            <td class="num-col">16,1</td>
            <td class="num-col">21,9</td>
          </tr>
          <tr>
            <td>Superior o universitario (incompleto o completo)</td>
            <td class="num-col">6,9</td>
            <td class="num-col">25,3</td>
          </tr>
          <tr class="total-row">
            <td>Secundario completo o más</td>
            <td class="num-col">23,0</td>
            <td class="num-col">47,2</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Población de 25 años y más en viviendas particulares que ya no asiste; se excluye «ignorado». Elaboración propia a partir de INDEC (2023b), cuadros 1.24, 1.24.1, 3.24 y 3.24.1.</p>
    </div>

    <h3 class="apa-level-2">3.5 Mercado de trabajo</h3>
    <p>Los resultados definitivos del Censo 2022 sobre características económicas (INDEC, 2024) permiten caracterizar con precisión la estructura ocupacional de Burruyacú —territorio no cubierto por la EPH—. El departamento exhibe una menor tasa de actividad general que la provincia, una mayor proporción de trabajadores asalariados (60,9%) y una contundente especialización en la rama primaria: agricultura, ganadería, caza y silvicultura concentra el 32,3% de los ocupados con rama declarada, más de cinco veces la proporción provincial del 6,1% (Tabla 9).</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 9</p>
      <p class="apa-table-title">Indicadores laborales de la población de 14 años y más, Burruyacú y Tucumán, 2022</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Indicador</th>
            <th class="num-col">Burruyacú (%)</th>
            <th class="num-col">Tucumán (%)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Tasa de actividad</td>
            <td class="num-col">55,6</td>
            <td class="num-col">60,0</td>
          </tr>
          <tr>
            <td>Tasa de empleo</td>
            <td class="num-col">51,2</td>
            <td class="num-col">54,1</td>
          </tr>
          <tr>
            <td>Tasa de desocupación</td>
            <td class="num-col">7,9</td>
            <td class="num-col">9,8</td>
          </tr>
          <tr>
            <td>Ocupados asalariados (empleados u obreros)</td>
            <td class="num-col">60,9</td>
            <td class="num-col">53,4</td>
          </tr>
          <tr>
            <td>Ocupados por cuenta propia</td>
            <td class="num-col">22,1</td>
            <td class="num-col">30,4</td>
          </tr>
          <tr>
            <td>Ocupados en servicio doméstico</td>
            <td class="num-col">7,5</td>
            <td class="num-col">6,8</td>
          </tr>
          <tr>
            <td>Ocupados en agricultura, ganadería, caza y silvicultura*</td>
            <td class="num-col">32,3</td>
            <td class="num-col">6,1</td>
          </tr>
          <tr>
            <td>Ocupados en comercio*</td>
            <td class="num-col">12,1</td>
            <td class="num-col">23,2</td>
          </tr>
          <tr>
            <td>Ocupados en actividades de los hogares (servicio doméstico)*</td>
            <td class="num-col">11,8</td>
            <td class="num-col">9,4</td>
          </tr>
          <tr>
            <td>Ocupados en industria manufacturera*</td>
            <td class="num-col">8,5</td>
            <td class="num-col">9,7</td>
          </tr>
          <tr>
            <td>Ocupados en construcción*</td>
            <td class="num-col">7,7</td>
            <td class="num-col">10,9</td>
          </tr>
          <tr>
            <td>Ocupados en administración pública*</td>
            <td class="num-col">7,7</td>
            <td class="num-col">6,7</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Población de 14 años y más en viviendas particulares. *Porcentajes sobre ocupados con rama declarada (36,7% en Burruyacú y 28,0% en Tucumán sin rama informada). Elaboración propia a partir de INDEC (2024), cuadros 1, 3 y 6.</p>
    </div>

    <p>El sector agropecuario emplea directamente a 3.586 personas en Burruyacú, de las cuales el 82,6% se desempeña en relación de dependencia (INDEC, 2024). Sin embargo, para quienes abandonan la escuela sin titulación técnica, la inserción laboral queda marcada por la estacionalidad de la cosecha citrícola (hasta cuatro meses anuales, seguida de migraciones temporarias a Río Negro, Mendoza o Neuquén), una tasa de informalidad laboral del 44,6% en el municipio de Burruyacú (Dirección de Estadística de la Provincia de Tucumán, s.f.) y una emigración femenina temprana desde los 15-19 años (Del Castillo y Garay, 2023).</p>

    <h3 class="apa-level-2">3.6 Estado de los datos institucionales: registros incorporados y relevamiento en terreno</h3>
    <p>Mientras que las bases abiertas nacionales del Relevamiento Anual anonimizan el código CUE de cada establecimiento para resguardar el secreto estadístico (Secretaría de Educación de la Nación, s.f.), el cruce con los registros oficiales de la DETyFP (2026a, 2026b) permitió incorporar en esta versión del PMI la matrícula 2025/2026 desagregada de 1.º a 7.º año, la repitencia por curso, la nómina de proyectos internos y las actas acuerdo externas 2026. La Tabla 10 distingue los datos institucionales ya verificados de aquellos que se relevarán en terreno al inicio del ciclo lectivo 2027.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 10</p>
      <p class="apa-table-title">Estado de situación de los datos institucionales de la Escuela Agrotécnica Mariano Ramos</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Dimensión / Dato</th>
            <th>Estado actual en el PMI</th>
            <th>Valor verificado / Fuente o acción en 2027</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Matrícula actual y repitencia por año (1.º a 7.º)</td>
            <td>Incorporado (DETyFP 2026b)</td>
            <td>230 alumnos (171 Ciclo Básico con 16,4% repitencia; 59 Ciclo Superior; 9 en 7.º año y 13 en 6.º año)</td>
          </tr>
          <tr>
            <td>Proyectos internos de PP (2026)</td>
            <td>Incorporado (DETyFP 2026a)</td>
            <td>4 proyectos internos activos en el predio productivo «La Agronomía»</td>
          </tr>
          <tr>
            <td>Actas acuerdo de PP externas (2026)</td>
            <td>Incorporado (DETyFP 2026a)</td>
            <td>1 Acta Acuerdo firmada por SEE con Coop. Unión y Progreso (10 cupos); APRONOR, INTA y EEAOC pendientes de firma</td>
          </tr>
          <tr>
            <td>Serie histórica 2019-2024 de salidos sin pase y sobreedad</td>
            <td>A relevar en línea de base (Feb-Mar 2027)</td>
            <td>Solicitud a Secretaría de la Escuela y Departamento de Estadística Educativa</td>
          </tr>
          <tr>
            <td>Horas reloj efectivas por alumno y destino de egresados</td>
            <td>A relevar con la App Institucional (2027)</td>
            <td>Bitácora digital de las 200 hs reloj y primera encuesta a egresados de las últimas cohortes</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir de DETyFP (2026a, 2026b).</p>
    </div>

    <h3 class="apa-level-2">3.7 Síntesis diagnóstica</h3>
    <p>Seis hallazgos empíricos fundamentan el nudo crítico del proyecto:</p>
    <ol class="apa-list">
      <li><strong>Demanda demográfica joven y creciente:</strong> Burruyacú creció un 23,1% intercensal (y La Ramada un 62,7%), con 4.933 adolescentes de 12 a 17 años (10,8% de la población). La E.A. Mariano Ramos es la única escuela secundaria técnica o agrotécnica de todo el departamento.</li>
      <li><strong>Contexto de alta vulnerabilidad socioeducativa:</strong> El departamento registra el ICSE más crítico de Tucumán (0,396), solo el 23,0% de los adultos completó la secundaria y la asistencia escolar cae al 77,1% entre los 15 y 17 años.</li>
      <li><strong>Desgranamiento severo entre el Ciclo Básico y 7.º año en la propia escuela:</strong> De los 230 estudiantes de la E.A. Mariano Ramos, el 74,3% está en el Ciclo Básico (con 16,4% de repitencia) y solo el 25,7% en el Ciclo Superior. La matrícula cae de 43 alumnos en 3.º año a 25 en 4.º año, 12 en 5.º, 13 en 6.º y apenas 9 en 7.º año (la cohorte de 7.º año más reducida entre las agrotécnicas consolidadas de Tucumán).</li>
      <li><strong>Especialización agropecuaria asalariada y concentrada:</strong> El agro reúne el 32,3% de los ocupados del departamento (82,6% asalariados), pero la reducción de explotaciones (de 1.416 a 238) exige técnicos con competencias certificadas en ambientes reales de producción.</li>
      <li><strong>Asimetría en la formalización de las PP:</strong> Mientras que la escuela sostiene 4 proyectos internos en «La Agronomía» y cuenta con 1 Acta Acuerdo firmada en la SEE con la Cooperativa Unión y Progreso (10 cupos), otros vínculos estratégicos de alto valor formativo —APRONOR, INTA y EEAOC— carecen aún de convenio o acta acuerdo registrada para la institución en el padrón 2026 de la DETyFP.</li>
      <li><strong>Necesidad de un sistema digital de trazabilidad:</strong> Con 9 estudiantes en 7.º año en 2026 y 13 proyectados para 2027, la escuela cuenta con una escala óptima (dentro del límite normativo de 1 tutor cada 20 alumnos de la Res. Min. N.º 0071/5 MEd-19) para implementar un dispositivo digital de planificación, bitácora de 200 horas reloj, evaluación por rúbricas y seguimiento de egresados.</li>
    </ol>

    <!-- ==================== 4. IDENTIFICACIÓN DEL PROBLEMA ==================== -->
    <h2 class="apa-level-1">4. Identificación del problema</h2>
    <p><strong>Problema central:</strong> las Prácticas Profesionalizantes de la Escuela Agrotécnica Mariano Ramos se apoyan en cuatro proyectos internos en «La Agronomía», un acta acuerdo externa con la Cooperativa Unión y Progreso y vínculos valiosos con actores científicos y productivos del territorio (APRONOR, INTA y EEAOC), pero no cuentan con un dispositivo institucional integral que formalice la totalidad de la red externa, articule las prácticas con los espacios curriculares del ciclo superior y con el calendario agroproductivo, y sistematice digitalmente el registro de las 200 horas reloj, la evaluación de capacidades y el seguimiento de egresados.</p>
    <p>En términos de Matus (1987), este problema constituye un nudo crítico de alta gobernabilidad institucional: su resolución está al alcance de la escuela en articulación con la DETyFP y produce impactos directos sobre la calidad formativa y el sostenimiento de las trayectorias en el Ciclo Superior (Tabla 11).</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 11</p>
      <p class="apa-table-title">Causas probables y efectos esperables del problema central</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th style="width: 50%;">Causas probables</th>
            <th style="width: 50%;">Efectos esperables</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Formalización parcial de la red externa: solo 1 entidad con acta acuerdo registrada en SEE (Coop. Unión y Progreso), mientras APRONOR, INTA y EEAOC dependen de gestiones personales</td>
            <td>Fragilidad y eventual pérdida de plazas externas de alta complejidad tecnológica ante cambios de referentes en la escuela o en las entidades</td>
          </tr>
          <tr>
            <td>Ausencia de un referente o coordinador institucional de PP con tiempos y herramientas asignadas para articular las prácticas</td>
            <td>Desarticulación entre los 4 proyectos internos de «La Agronomía» y las prácticas externas, con distribución desigual de horas y tareas</td>
          </tr>
          <tr>
            <td>Escasa integración programática entre las asignaturas del Ciclo Superior (4.º a 7.º año) y las actividades ejecutadas en las entidades receptoras</td>
            <td>Aprendizajes fragmentados y menor motivación en el tramo crítico de desgranamiento (3.º a 5.º año) del Ciclo Superior</td>
          </tr>
          <tr>
            <td>Desajuste entre los tiempos administrativos escolares y los ciclos biológicos y productivos del agro en Burruyacú (siembra, zafra citrícola, cosecha de granos, heladas)</td>
            <td>Prácticas que se inician a destiempo respecto de las labores culturales, ensayos de campo o campañas agrícolas reales</td>
          </tr>
          <tr>
            <td>Falta de un sistema digital unificado de registro de las 200 horas reloj, bitácoras de campo, rúbricas conjuntas y seguimiento de egresados</td>
            <td>Dificultad para certificar capacidades profesionales, monitorear en tiempo real el cumplimiento de la Res. Min. N.º 0071/5 (MEd)-19 y evaluar la inserción laboral</td>
          </tr>
          <tr>
            <td>Restricciones de transporte rural y presupuesto operativo para traslados de larga distancia fuera de La Ramada</td>
            <td>Concentración de horas en tareas internas si no se planifican circuitos logísticos locales (eje Ruta Prov. 317) y acuerdos con la Comuna Rural</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir de la observación de campo y los registros 2026 de la DETyFP.</p>
    </div>

    <!-- ==================== 5. OBJETIVOS ==================== -->
    <h2 class="apa-level-1">5. Objetivos</h2>

    <h3 class="apa-level-2">Objetivo general</h3>
    <p>Fortalecer y sistematizar las Prácticas Profesionalizantes de la Escuela Agrotécnica Mariano Ramos mediante un dispositivo institucional y una aplicación digital de gestión que formalicen la totalidad de los vínculos con el entorno socioproductivo, articulen los proyectos internos y externos con la enseñanza del ciclo superior y el calendario agrícola, y garanticen el seguimiento de las 200 horas reloj y su evaluación durante el ciclo lectivo 2027.</p>

    <h3 class="apa-level-2">Objetivos específicos</h3>
    <ol class="apa-list">
      <li><strong>Formalizar y ampliar</strong> la red de entidades del territorio que reciben estudiantes en PP, consolidando el acta acuerdo vigente con la Cooperativa Unión y Progreso, suscribiendo los convenios y actas acuerdo pendientes con APRONOR, INTA y EEAOC a través de la DETyFP, e incorporando al menos dos nuevos actores locales.</li>
      <li><strong>Diseñar e implementar</strong>, junto con el equipo docente e instructores de «La Agronomía», un circuito institucional de planificación que articule los cuatro proyectos internos y las prácticas externas con los espacios curriculares del ciclo superior y con el calendario agroproductivo de Burruyacú.</li>
      <li><strong>Implementar un sistema digital e institucional</strong> de registro, seguimiento de las 200 horas reloj, bitácora del estudiante, evaluación conjunta por rúbricas y relevamiento de egresados —integrado al Portal Provincial de PP de la DETyFP— que genere evidencia para la toma de decisiones pedagógicas.</li>
    </ol>

    <!-- ==================== 6. DESCRIPCIÓN DE LA ESTRATEGIA Y ACTIVIDADES ==================== -->
    <h2 class="apa-level-1">6. Descripción de la estrategia y actividades</h2>

    <h3 class="apa-level-2">6.a Actividades por objetivo</h3>
    <p>Las líneas de acción, actividades operativas y responsables institucionales para cada uno de los tres objetivos específicos se detallan en la Tabla 12.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 12</p>
      <p class="apa-table-title">Actividades y responsables por objetivo específico</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th style="width: 24%;">Objetivo específico</th>
            <th style="width: 54%;">Actividades principales</th>
            <th style="width: 22%;">Responsables</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. Formalizar y ampliar la red de entidades</strong></td>
            <td>Validación de la línea de base con la dirección escolar. Actualización georreferenciada del mapa de actores en el eje Ruta Prov. 317 (La Ramada – La Ramada de Abajo) y departamento Burruyacú. Renovación del Acta Acuerdo en SEE con la Cooperativa Unión y Progreso (10 cupos) y tramitación ante la DETyFP de las actas acuerdo con APRONOR, INTA y EEAOC. Mesas de vinculación con la Comuna Rural La Ramada y La Cruz, productores de granos, empacadoras citrícolas y la Misión Monotécnica N.º 11 (CUE 9001567). Gestión de cobertura de seguro escolar y ART provincial.</td>
            <td>Equipo directivo (Prof. M. P. Orse), referente de PP, supervisión Circuito I y DETyFP</td>
          </tr>
          <tr>
            <td><strong>2. Circuito institucional de planificación</strong></td>
            <td>Designación formal del referente/coordinador institucional de PP y asignación de docentes tutores (respetando la relación 1:20 de la Res. Min. N.º 0071/5 MEd-19 para los 13 alumnos que cursarán 7.º año en 2027). Jornada institucional de articulación entre espacios curriculares de 4.º a 7.º año y los entornos formativos. Estandarización de proyectos formativos que integren los 4 proyectos internos de «La Agronomía» con las rotaciones externas. Construcción del Calendario Agroproductivo-Escolar 2027 (sincronizado con campañas de soja, maíz, trigo, cítricos y Expo Apronor).</td>
            <td>Referente de PP, docentes del ciclo superior e instructores de «La Agronomía»</td>
          </tr>
          <tr>
            <td><strong>3. Sistema de registro, seguimiento y evaluación</strong></td>
            <td>Puesta en marcha de la Aplicación Web Institucional de Gestión de PP de la E.A. Mariano Ramos (conectada al Portal de Recursos de PP de la DETyFP). Carga de la nómina de practicantes, asignación de proyectos y registro semanal en la Bitácora Digital hasta completar las 200 horas reloj por estudiante. Aplicación de la rúbrica conjunta de evaluación de capacidades entre el docente tutor y el referente de la entidad receptora. Encuesta anual de satisfacción a estudiantes y entidades, primer relevamiento digital de egresados e informe anual de evaluación en jornada de socialización.</td>
            <td>Referente de PP, equipo directivo, docentes tutores y estudiantes de 7.º año</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia.</p>
    </div>

    <h3 class="apa-level-2">6.b Propuesta metodológica, instrumentos y mapa de actores</h3>
    <p>El proyecto se sustenta en una metodología participativa de co-diseño institucional: los protocolos, proyectos formativos e instrumentos digitales se validan y apropian junto con el equipo directivo, los docentes del ciclo superior, los instructores de taller, los estudiantes y los referentes de las entidades socioproductivas. Se emplean cinco instrumentos operativos —todos ellos digitalizados en la aplicación institucional del proyecto—:</p>
    <ul class="apa-list">
      <li><strong>Guías de entrevista semiestructurada</strong> a directivos, docentes tutores, instructores de «La Agronomía» y tutores externos de las entidades receptoras.</li>
      <li><strong>Formulario digital de Proyecto Formativo y Acta Acuerdo Individual</strong> alineado con los modelos oficiales del Repositorio Pedagógico de la DETyFP.</li>
      <li><strong>Bitácora Digital del Estudiante y Planilla de Trazabilidad Horaria</strong> para el cómputo auditado de las 200 horas reloj (diferenciando horas en proyectos internos y horas en entidades externas).</li>
      <li><strong>Rúbrica Conjunta de Evaluación de Capacidades Profesionales</strong> (escala 1 a 5) co-evaluada entre el docente tutor y la entidad oferente.</li>
      <li><strong>Encuesta de Valoración y Relevamiento de Trayectorias de Egresados</strong> (inserción laboral en el agro, continuidad de estudios superiores o migración).</li>
    </ul>

    <p>La estrategia de vinculación interinstitucional se apoya en el análisis de interés e influencia de los once actores territoriales estratégicos identificados en la Tabla 13.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 13</p>
      <p class="apa-table-title">Mapa de actores vinculados a las Prácticas Profesionalizantes de la E.A. Mariano Ramos</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Actor</th>
            <th>Rol en el proyecto</th>
            <th class="num-col">Interés</th>
            <th class="num-col">Influencia</th>
            <th>Estado de vínculo 2026 y aporte esperado en 2027</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Equipo directivo (Prof. M. P. Orse)</strong></td>
            <td>Conducción y aval institucional</td>
            <td class="num-col">Alto</td>
            <td class="num-col">Alta</td>
            <td>Designación del referente de PP, firma de actas acuerdo, gestión de seguros y organización de tiempos institucionales</td>
          </tr>
          <tr>
            <td><strong>Docentes del ciclo superior e instructores</strong></td>
            <td>Co-diseño y tutoría (relación 1:20)</td>
            <td class="num-col">Alto</td>
            <td class="num-col">Alta</td>
            <td>Dirección de los 4 proyectos internos en «La Agronomía», articulación curricular y evaluación por rúbricas</td>
          </tr>
          <tr>
            <td><strong>Estudiantes del ciclo superior (6.º y 7.º año)</strong></td>
            <td>Protagonistas y destinatarios (9 en 2026; 13 en 2027)</td>
            <td class="num-col">Alto</td>
            <td class="num-col">Media</td>
            <td>Cumplimiento de las 200 hs reloj, carga de bitácoras de campo y valoración de la experiencia formativa</td>
          </tr>
          <tr>
            <td><strong>Familias de La Ramada y zonas vecinas</strong></td>
            <td>Acompañamiento de trayectorias</td>
            <td class="num-col">Medio</td>
            <td class="num-col">Media</td>
            <td>Autorizaciones para prácticas externas, sostén de la asistencia en el ciclo superior y participación en la muestra anual</td>
          </tr>
          <tr>
            <td><strong>DETyFP y Supervisión (Circuito I)</strong></td>
            <td>Gobernanza y respaldo normativo</td>
            <td class="num-col">Alto</td>
            <td class="num-col">Alta</td>
            <td>Refrendo de convenios marco y actas acuerdo en SEE, seguro escolar e integración con el Portal Provincial de PP</td>
          </tr>
          <tr>
            <td><strong>Cooperativa Unión y Progreso Ltda.</strong></td>
            <td>Entidad receptora principal (a 1,26 km)</td>
            <td class="num-col">Alto</td>
            <td class="num-col">Alta</td>
            <td><strong>Acta Acuerdo firmada en SEE (2026, 10 cupos)</strong>. Prácticas en acopio, gestión cooperativa y servicios agropecuarios</td>
          </tr>
          <tr>
            <td><strong>APRONOR (La Ramada de Abajo)</strong></td>
            <td>Entidad gremial-productiva receptora</td>
            <td class="num-col">Alto</td>
            <td class="num-col">Alta</td>
            <td>Vínculo activo (Expo Apronor). Formalización de convenio marco 2027, prácticas en dinámica de maquinaria y red de socios</td>
          </tr>
          <tr>
            <td><strong>EEAOC e INTA</strong></td>
            <td>Organismos científico-tecnológicos</td>
            <td class="num-col">Medio</td>
            <td class="num-col">Alta</td>
            <td>Vínculo activo sin acta registrada en 2026 para la escuela. Formalización de actas 2027 para ensayos de granos, cítricos y sanidad</td>
          </tr>
          <tr>
            <td><strong>Comuna Rural La Ramada y La Cruz</strong></td>
            <td>Gobierno local y aliado territorial</td>
            <td class="num-col">Medio</td>
            <td class="num-col">Media</td>
            <td>Apoyo logístico, movilidad para traslados a campos experimentales y articulación en proyectos agroalimentarios locales</td>
          </tr>
          <tr>
            <td><strong>Productores y empacadoras citrícolas</strong></td>
            <td>Nuevos oferentes del territorio</td>
            <td class="num-col">A relevar</td>
            <td class="num-col">Media</td>
            <td>Ampliación de al menos 2 nuevas plazas de práctica en buenas prácticas agrícolas (BPA) y empaque citrícola</td>
          </tr>
          <tr>
            <td><strong>Inst. «Integración de las Américas» y Misión N.º 11</strong></td>
            <td>Articulación superior y FP local</td>
            <td class="num-col">Medio</td>
            <td class="num-col">Baja</td>
            <td>Articulación con la Tecnicatura en Administración Agropecuaria (Villa Burruyacú) y trayectos de oficio en La Ramada</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir de la observación institucional y los padrones 2026 de la DETyFP.</p>
    </div>

    <h3 class="apa-level-2">6.c Estrategias de evaluación y monitoreo</h3>
    <p>El monitoreo se estructura en tres instancias: (a) <strong>evaluación inicial</strong> (febrero-marzo de 2027), apoyada en la línea de base 2026 ya verificada en este documento (230 alumnos totales, 9 practicantes en 2026 y 13 proyectados en 2027, 4 proyectos internos y 1 acta acuerdo externa firmada en SEE); (b) <strong>evaluación de proceso</strong> (mensual y cuatrimestral), mediante el tablero de control de la Aplicación Institucional de PP que audita el avance de horas reloj, bitácoras y actas acuerdo; y (c) <strong>evaluación final</strong> (noviembre-diciembre de 2027), con el informe anual, la encuesta a egresados y la jornada pública de socialización. La Tabla 14 establece la matriz de indicadores, línea de base 2026 y metas 2027.</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 14</p>
      <p class="apa-table-title">Matriz de indicadores de monitoreo y evaluación con línea de base 2026 verificada y metas 2027</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Indicador</th>
            <th>Línea de base 2026 (DETyFP)</th>
            <th>Meta Ciclo Lectivo 2027</th>
            <th>Fuente de verificación</th>
            <th>Frecuencia</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Entidades con convenio o acta acuerdo firmada y registrada en DETyFP</td>
            <td>1 acta firmada en SEE (Coop. Unión y Progreso) + 3 vínculos sin acta (APRONOR, INTA, EEAOC)</td>
            <td>Las 4 entidades actuales formalizadas en SEE + al menos 2 nuevas (≥ 6 entidades)</td>
            <td>Registro oficial DETyFP y App Institucional</td>
            <td>Cuatrimestral</td>
          </tr>
          <tr>
            <td>Estudiantes del último año con PP planificada, registrada y ≥ 200 hs reloj</td>
            <td>9 alumnos en 7.º año (10 cupos externos + 4 proyectos internos sin trazabilidad digital unificada)</td>
            <td>100% de la cohorte 2027 de 7.º año (13 estudiantes proyectados) con ≥ 200 hs reloj auditadas</td>
            <td>Bitácora digital y planilla de trazabilidad horaria</td>
            <td>Mensual / Cuatrimestral</td>
          </tr>
          <tr>
            <td>Proyectos formativos (internos y externos) articulados con espacios curriculares</td>
            <td>4 proyectos internos en «La Agronomía» y 1 externo</td>
            <td>100% de los proyectos formativos articulados con al menos 2 espacios curriculares del ciclo superior</td>
            <td>Carpetas de proyectos formativos y App Institucional</td>
            <td>Cuatrimestral</td>
          </tr>
          <tr>
            <td>Prácticas con evaluación conjunta docente tutor – referente de entidad</td>
            <td>Sin registro estandarizado de co-evaluación por rúbricas</td>
            <td>Al menos 85% de los practicantes evaluados con rúbrica conjunta</td>
            <td>Rúbricas digitales firmadas</td>
            <td>Al cierre de cada rotación</td>
          </tr>
          <tr>
            <td>Valoración de la experiencia por estudiantes y entidades receptoras</td>
            <td>Sin medición sistemática previa</td>
            <td>Promedio ≥ 4,0 sobre 5,0 en ambos actores</td>
            <td>Encuesta anual de satisfacción</td>
            <td>Anual (Oct-Nov)</td>
          </tr>
          <tr>
            <td>Retención interanual en el Ciclo Superior (4.º a 7.º año)</td>
            <td>59 alumnos en Ciclo Superior (desgranamiento de 25 en 4.º a 12 en 5.º y 9 en 7.º año)</td>
            <td>Reducción del desgranamiento interanual en al menos 5 puntos porcentuales respecto de 2026</td>
            <td>Relevamiento Anual y registros escolares</td>
            <td>Anual (mediano plazo)</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia a partir de los registros de la DETyFP (2026a, 2026b).</p>
    </div>

    <!-- ==================== 7. CRONOGRAMA ==================== -->
    <h2 class="apa-level-1">7. Cronograma</h2>
    <p>El proyecto se ejecutará a lo largo del ciclo lectivo 2027 organizado en seis períodos bimestrales, sincronizando la gestión institucional con el calendario agroproductivo de Burruyacú (Tabla 15).</p>

    <div class="apa-table-block">
      <p class="apa-table-num">Tabla 15</p>
      <p class="apa-table-title">Cronograma de actividades del PMI, ciclo lectivo 2027</p>
      <table class="apa-table">
        <thead>
          <tr>
            <th>Actividad programada</th>
            <th class="num-col">Feb-Mar</th>
            <th class="num-col">Abr-May</th>
            <th class="num-col">Jun-Jul</th>
            <th class="num-col">Ago-Sep</th>
            <th class="num-col">Oct-Nov</th>
            <th class="num-col">Dic</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>1. Presentación del PMI, designación del referente de PP y puesta en marcha de la App Institucional</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>2. Validación de línea de base (cohorte de 13 alumnos de 7.º año 2027) y relevamiento de vínculos</td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>3. Actualización del mapa de actores, participación en Expo Apronor y mesas con entidades</td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>4. Firma y registro en DETyFP/SEE de convenios marco y actas acuerdo (Coop., APRONOR, INTA, EEAOC y nuevos)</td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>5. Jornada institucional de articulación curricular entre Ciclo Superior y «La Agronomía»</td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>6. Diseño de proyectos formativos (4 internos + rotaciones externas) y Calendario Agroproductivo 2027</td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>7. Ejecución de las PP internas y externas con acompañamiento tutorial (200 hs reloj por estudiante)</td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>8. Registro semanal en Bitácora Digital y monitoreo mensual de horas y asistencias en la App</td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>9. Evaluación conjunta con rúbricas de capacidades y encuestas de satisfacción a alumnos y entidades</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>10. Aplicación del primer relevamiento digital de seguimiento de egresados (cohortes 2024-2026)</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
            <td class="num-col"></td>
          </tr>
          <tr>
            <td>11. Elaboración del Informe Anual de Evaluación y Jornada de Socialización con la comunidad y entidades</td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col"></td>
            <td class="num-col">●</td>
            <td class="num-col">●</td>
          </tr>
        </tbody>
      </table>
      <p class="apa-table-note"><em>Nota.</em> Elaboración propia. ● = bimestre de ejecución programada.</p>
    </div>

    <!-- ==================== 8. RESULTADOS Y PRODUCTOS ==================== -->
    <h2 class="apa-level-1">8. Resultados y productos</h2>

    <h3 class="apa-level-2">Productos tangibles</h3>
    <ul class="apa-list">
      <li><strong>Mapa georreferenciado de actores del territorio</strong> actualizado para el corredor La Ramada – Burruyacú.</li>
      <li><strong>Cartera de convenios marco y actas acuerdo firmadas y registradas ante la DETyFP/SEE</strong> (renovación con Cooperativa Unión y Progreso, formalización con APRONOR, INTA y EEAOC, e incorporación de al menos dos nuevas entidades locales).</li>
      <li><strong>Protocolo Institucional de Prácticas Profesionalizantes</strong> de la E.A. Mariano Ramos (circuito operativo, roles de tutoría bajo relación 1:20, seguro escolar y calendario agroproductivo sincronizado).</li>
      <li><strong>Banco estandarizado de Proyectos Formativos</strong> (articulando los 4 proyectos internos de «La Agronomía» y las prácticas externas) y <strong>Rúbrica Conjunta de Evaluación de Capacidades</strong>.</li>
      <li><strong>Aplicación Web Institucional de Gestión de PP de la E.A. Mariano Ramos</strong> (integrada al Portal Provincial de PP de la DETyFP), con módulos operativos de nómina, trazabilidad de las 200 horas reloj, bitácora digital, matriz de actores, calendario productivo y seguimiento de egresados.</li>
      <li><strong>Línea de base institucional consolidada</strong> (matrícula y repitencia de 1.º a 7.º año) y primer informe de seguimiento de egresados.</li>
      <li><strong>Informe Anual de Evaluación 2027</strong> socializado con la comunidad educativa y las entidades socioproductivas.</li>
    </ul>

    <h3 class="apa-level-2">Resultados esperados</h3>
    <ul class="apa-list">
      <li>El 100% de los estudiantes del último año de la orientación Técnico en Producción Agropecuaria (Res. Min. N.º 106/5) realiza sus 200 horas reloj de PP bajo proyectos planificados, articulados con las asignaturas del ciclo superior y co-evaluados mediante rúbricas.</li>
      <li>Los vínculos históricos con las entidades del entorno agroproductivo quedan institucionalizados mediante actas acuerdo refrendadas por la SEE/DETyFP, superando la dependencia de contactos personales.</li>
      <li>La institución dispone de información sistemática y en tiempo real para fortalecer la retención en el Ciclo Superior (reduciendo el desgranamiento observado entre 3.º y 7.º año) y acompañar la inserción laboral o continuidad de estudios superiores de sus egresados.</li>
      <li>Se consolida un modelo de gestión escolar de PP —físico y digital— transferible a las otras 15 escuelas agrotécnicas de la provincia de Tucumán.</li>
    </ul>

    <!-- ==================== 9. BIBLIOGRAFÍA ==================== -->
    <h2 class="apa-level-1">9. Bibliografía</h2>

    <p class="apa-bib-item">Bolsa de Comercio de Rosario. (2018, 6 de julio). <em>Tucumán y su potencial agrícola y agroindustrial</em>. https://bcr.com.ar/es/print/pdf/node/72684</p>
    <p class="apa-bib-item">City Population. (s.f.). <em>La Ramada (Burruyacú, Tucumán)</em> [A partir de datos del INDEC]. Recuperado el 31 de octubre de 2026, de https://citypopulation.de/en/argentina/tucuman/burruyacú/90007050__la_ramada/</p>
    <p class="apa-bib-item">Consejo Federal de Educación. (2008). <em>Resolución CFE N.º 47/08: Lineamientos y criterios para la organización institucional y curricular de la educación técnico profesional correspondiente a la educación secundaria y la educación superior</em>. https://unipe.edu.ar/jctedesco/images/47-08.pdf</p>
    <p class="apa-bib-item">Consejo Federal de Educación. (2014). <em>Resolución CFE N.º 229/14: Criterios federales para la organización institucional y lineamientos curriculares de la educación técnico profesional de nivel secundario y superior</em>. https://des-juj.infd.edu.ar/sitio/upload/229-14_01.pdf</p>
    <p class="apa-bib-item">Consejo Federal de Educación. (2016). <em>Resolución CFE N.º 283/16: Mejora continua de la educación técnico profesional</em>.</p>
    <p class="apa-bib-item">Contexto Tucumán. (2026). <em>La tasa de informalidad entre asalariados es del 44,8% en Tucumán</em>. https://www.contextotucuman.com/nota/411995/la-tasa-de-informalidad-entre-asalariados-es-del-44-8_por_ciento-en-tucuman.html</p>
    <p class="apa-bib-item">Contexto Tucumán. (s.f.). <em>El mercado laboral en Tucumán: Preocupan la informalidad y el porcentaje de jóvenes sin empleo</em>. Recuperado el 31 de octubre de 2026, de https://www.contextotucuman.com/nota/348783/el-mercado-laboral-en-tucuman-preocupan-la-informalidad-y-el-porcentaje-de-jovenes-sin-empleo.html</p>
    <p class="apa-bib-item">Del Castillo, A. y Garay, A. (2023). Situación educativa y laboral de las juventudes rurales de Burruyacu (Tucumán, Argentina). <em>Folia Histórica del Nordeste</em>, (46), 89-114. https://doi.org/10.30972/fhn.4605903</p>
    <p class="apa-bib-item">Departamento de Estadística Educativa. (s.f.). <em>Evolución de la matrícula según departamento</em>. Dirección de Planeamiento y Calidad Educativa, Ministerio de Educación de Tucumán. Recuperado el 31 de octubre de 2026, de https://estadistica.educaciontuc.gov.ar/sistema/sistemas/pdfs/Evolucion-de-Matricula-por-departamento.pdf</p>
    <p class="apa-bib-item">Dirección de Educación Técnica y Formación Profesional. (2026a). <em>Informe de Actas Acuerdo Firmadas 2026 de Prácticas Profesionalizantes Externas y Relevamiento de Proyectos Internos de Prácticas Profesionalizantes</em> [Base de datos institucional]. Ministerio de Educación de Tucumán.</p>
    <p class="apa-bib-item">Dirección de Educación Técnica y Formación Profesional. (2026b). <em>Relevamiento de Oferta Educativa, Matrícula por Especialidad y Padrón Georreferenciado de Escuelas Técnicas, Agrotécnicas y Centros de Formación Profesional de Tucumán</em> [Base de datos institucional]. Ministerio de Educación de Tucumán.</p>
    <p class="apa-bib-item">Dirección de Estadística de la Provincia de Tucumán. (s.f.). <em>Encuesta de Condiciones de Vida de Tucumán 2023: Municipio de Burruyacú</em>. Recuperado el 27 de noviembre de 2026, de https://estadistica.tucuman.gov.ar/archivos/EncuestaCondicionesVida/2023/Burruyacu_2023.pdf</p>
    <p class="apa-bib-item">Economis. (s.f.). <em>Censo</em> [Etiqueta de noticias]. Recuperado el 31 de octubre de 2026, de https://economis.com.ar/tag/censo/</p>
    <p class="apa-bib-item">Gobierno de la República Argentina. (s.f.). <em>Servicio de Normalización de Datos Geográficos de Argentina (Georef): Localidades del departamento Burruyacú</em> [API]. Recuperado el 27 de noviembre de 2026, de https://apis.datos.gob.ar/georef/api/v2.0/localidades?provincia=tucuman&amp;departamento=burruyacu</p>
    <p class="apa-bib-item">Instituto Nacional de Estadística y Censos. (2023a). <em>Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Indicadores demográficos, por sexo y edad</em> [Cuadros 4.24 y 9.24, provincia de Tucumán]. INDEC. https://www.indec.gob.ar/indec/web/Nivel4-Tema-2-41-165</p>
    <p class="apa-bib-item">Instituto Nacional de Estadística y Censos. (2023b). <em>Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Educación</em> [Cuadros 1.24, 2.24 y 3.24, provincia de Tucumán]. INDEC. https://censo.gob.ar/index.php/datos_definitivos_tucuman/</p>
    <p class="apa-bib-item">Instituto Nacional de Estadística y Censos. (2024). <em>Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Características económicas de la población</em> [Cuadros 1, 3 y 6, provincia de Tucumán]. INDEC; Dirección de Estadística de la Provincia de Tucumán. https://estadistica.tucuman.gov.ar/index.php/censo-2022?id=394</p>
    <p class="apa-bib-item">Jacinto, C. (Comp.). (2018). <em>El secundario vale: Saberes, certificados y títulos técnicos en la inserción laboral de jóvenes</em>. Miño y Dávila.</p>
    <p class="apa-bib-item">La Voz de San Justo. (2026). <em>La crisis de la educación argentina, en números: Los chicos aprenden menos y el abandono crece en la secundaria</em>. https://www.lavozdesanjusto.com.ar/la-crisis-de-la-educacion-argentina-en-numeros-los-chicos-aprenden-menos-y-el-abandono-crece-en-la-secundaria</p>
    <p class="apa-bib-item">Ley N.º 26.058 de Educación Técnico Profesional. (2005). <em>Boletín Oficial de la República Argentina</em>.</p>
    <p class="apa-bib-item">Ley N.º 26.427 de Pasantías Educativas. (2008). <em>Boletín Oficial de la República Argentina</em>.</p>
    <p class="apa-bib-item">Matus, C. (1987). <em>Política, planificación y gobierno</em>. Fundación Altadir.</p>
    <p class="apa-bib-item">Ministerio de Educación de Tucumán. (2019). <em>Resolución Ministerial N.º 0071/5 (MEd)-19: Lineamientos y criterios para las Prácticas Profesionalizantes en la Educación Técnico Profesional de la Provincia de Tucumán</em>.</p>
    <p class="apa-bib-item">Ministerio de Educación de Tucumán. (2025a, 7 de abril). <em>Estudiantes de la Escuela Agrotécnica Mariano Ramos participaron en la Expo Apronor 2025</em>. https://www.educaciontuc.gov.ar/2025/04/07/estudiantes-de-la-escuela-agrotecnica-mariano-ramos-participaron-en-la-expo-apronor-2025/</p>
    <p class="apa-bib-item">Ministerio de Educación de Tucumán. (2025b). <em>Situación diagnóstica: Escuelas técnicas y agrotécnicas de Tucumán (Informe abril 2025)</em>. Dirección de Planeamiento y Calidad Educativa. https://estadistica.educaciontuc.gov.ar/sistema/sistemas/pdfs/SITUACI%C3%93N%20DIAGN%C3%93STICA_ESCUELAS%20T%C3%89CNICAS%20Y%20AGROT%C3%89CNICAS%20DE%20TUCUM%C3%81N_Informe%20Abril%202025_Bolet%C3%ADn%20Red.pdf</p>
    <p class="apa-bib-item">Schön, D. A. (1992). <em>La formación de profesionales reflexivos: Hacia un nuevo diseño de la enseñanza y el aprendizaje en las profesiones</em>. Paidós.</p>
    <p class="apa-bib-item">Secretaría de Educación de la Nación. (s.f.). <em>Base de datos por escuela 2024</em> [Conjunto de datos]. Datos Argentina. Recuperado el 27 de noviembre de 2026, de https://datos.gob.ar/dataset/educacion-base-datos-por-escuela-2024</p>
    <p class="apa-bib-item">Secretaría de Educación y Organización de Estados Iberoamericanos. (2025). <em>Provincia de Tucumán: Tendencias demográficas recientes e impactos en las ofertas del nivel inicial de la educación común</em>. https://oei.int/wp-content/uploads/2026/02/tucuman.pdf</p>
    <p class="apa-bib-item">Universidad Pedagógica Nacional. (2022). <em>Análisis del entorno socio productivo, económico, laboral y educativo</em> [Clase del curso La ETP en Argentina: Problemas, debates, perspectiva comparada]. Unipe Digital.</p>

  </div>
</body>
</html>
"""


# ==============================================================================
# 2. GENERADOR NATIVO DE WORD (.DOCX) CON FORMATO APA 7 (SIN DEPENDENCIAS EXTERNAS)
# ==============================================================================

def esc(text):
    return saxutils.escape(str(text))

def make_p(text="", bold=False, italic=False, align="left", indent_first=True, hanging=False, space_before=0, space_after=0, page_break_before=False):
    jc_val = {"left": "left", "center": "center", "right": "right", "both": "both"}.get(align, "left")
    ind_xml = ""
    if hanging:
        ind_xml = '<w:ind w:left="720" w:hanging="720"/>'
    elif indent_first and align == "left":
        ind_xml = '<w:ind w:firstLine="720"/>'
    else:
        ind_xml = '<w:ind w:firstLine="0"/>'

    pb_xml = '<w:pageBreakBefore/>' if page_break_before else ''
    rpr = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/>'
    if bold:
        rpr += '<w:b/>'
    if italic:
        rpr += '<w:i/>'

    return f"""
    <w:p>
      <w:pPr>
        {pb_xml}
        <w:spacing w:before="{space_before}" w:after="{space_after}" w:line="480" w:lineRule="auto"/>
        <w:jc w:val="{jc_val}"/>
        {ind_xml}
      </w:pPr>
      <w:r>
        <w:rPr>{rpr}</w:rPr>
        <w:t xml:space="preserve">{esc(text)}</w:t>
      </w:r>
    </w:p>"""

def make_apa_table(num_label, title, headers, rows, note):
    xml = make_p(num_label, bold=True, indent_first=False, space_before=240, space_after=40)
    xml += make_p(title, italic=True, indent_first=False, space_before=0, space_after=120)

    # APA 7 table borders: top and bottom horizontal lines
    tbl_xml = """
    <w:tbl>
      <w:tblPr>
        <w:tblW w:w="5000" w:type="pct"/>
        <w:tblBorders>
          <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>
          <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>
          <w:insideH w:val="none"/>
          <w:insideV w:val="none"/>
          <w:left w:val="none"/>
          <w:right w:val="none"/>
        </w:tblBorders>
        <w:tblCellMar>
          <w:top w:w="80" w:type="dxa"/>
          <w:left w:w="100" w:type="dxa"/>
          <w:bottom w:w="80" w:type="dxa"/>
          <w:right w:w="100" w:type="dxa"/>
        </w:tblCellMar>
      </w:tblPr>
    """
    # Header row
    tbl_xml += "<w:tr>"
    for h in headers:
        tbl_xml += f"""
        <w:tc>
          <w:tcPr>
            <w:tcBorders>
              <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>
            </w:tcBorders>
          </w:tcPr>
          <w:p>
            <w:pPr><w:spacing w:before="40" w:after="40" w:line="280" w:lineRule="auto"/></w:pPr>
            <w:r>
              <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:b/><w:sz w:val="21"/></w:rPr>
              <w:t xml:space="preserve">{esc(h)}</w:t>
            </w:r>
          </w:p>
        </w:tc>"""
    tbl_xml += "</w:tr>"

    for r in rows:
        tbl_xml += "<w:tr>"
        for cell in r:
            tbl_xml += f"""
            <w:tc>
              <w:p>
                <w:pPr><w:spacing w:before="30" w:after="30" w:line="280" w:lineRule="auto"/></w:pPr>
                <w:r>
                  <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="21"/></w:rPr>
                  <w:t xml:space="preserve">{esc(cell)}</w:t>
                </w:r>
              </w:p>
            </w:tc>"""
        tbl_xml += "</w:tr>"

    tbl_xml += "</w:tbl>"
    xml += tbl_xml
    xml += make_p(f"Nota. {note}", italic=False, indent_first=False, space_before=80, space_after=200)
    return xml

def build_docx(path_out: Path):
    body = ""
    # Cover Page
    body += make_p("MINISTERIO DE EDUCACIÓN DE TUCUMÁN", bold=True, align="center", indent_first=False)
    body += make_p("Profesorado en Educación Secundaria de la Modalidad Técnico Profesional en Concurrencia con Título de Base (Res. Min. N.º 1400/5 MEd)", italic=True, align="center", indent_first=False, space_after=240)
    body += make_p("PROYECTO DE MEJORA EN LA ETP – ISET", bold=True, align="center", indent_first=False)
    body += make_p("Práctica II: Proyectos de Mejora en la Educación Técnico Profesional", bold=True, align="center", indent_first=False)
    body += make_p("TRABAJO FINAL INTEGRADOR — PROYECTO DE MEJORA INSTITUCIONAL (PMI)", bold=True, align="center", indent_first=False, space_before=120)
    body += make_p("Fortalecimiento y sistematización de las Prácticas Profesionalizantes en la Escuela Agrotécnica Mariano Ramos", bold=True, align="center", indent_first=False, space_before=120, space_after=240)
    body += make_p("Integrantes: María Milagro Gálvez Palermo, Lucas Ramiro García Martínez, Rodolfo Aldo Rodríguez, Ricardo Darío Toloza y Andrés Gustavo Inga", align="center", indent_first=False)
    body += make_p("Docentes: Prof. Federico Ysla · Prof. Noelia Mercado", align="center", indent_first=False)
    body += make_p("Escuela asociada: Escuela Agrotécnica Mariano Ramos (CUE 900063400 / ESC-11) — 24 de Septiembre S/N.°, La Ramada, Burruyacú, Tucumán (Circuito I)", align="center", indent_first=False)
    body += make_p("Orientación: Técnico en Producción Agropecuaria (Res. Min. N.º 106/5) — Directora: Prof. María Paula Orse", align="center", indent_first=False)
    body += make_p("Implementación prevista: Ciclo lectivo 2027 — Cohorte 2026 — San Miguel de Tucumán, noviembre de 2026", align="center", indent_first=False)

    # Section 1
    body += make_p("1. Tema a abordar", bold=True, align="center", indent_first=False, page_break_before=True, space_after=120)
    body += make_p("Fortalecimiento y sistematización de las Prácticas Profesionalizantes como puente entre la escuela y el territorio productivo en la Escuela Agrotécnica Mariano Ramos.", bold=True, indent_first=False)
    body += make_p("El proyecto aborda la organización institucional de las Prácticas Profesionalizantes (PP) del ciclo superior de la orientación Técnico en Producción Agropecuaria (Resolución Ministerial N.º 106/5). Se propone convertir los vínculos territoriales y proyectos formativos existentes en un dispositivo institucional planificado, formalizado mediante convenios y actas acuerdo, articulado con los espacios curriculares de aulas y talleres, soportado por una aplicación digital de gestión y sistemáticamente evaluado.")

    # Section 2
    body += make_p("2. Fundamentación y antecedentes", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    body += make_p("2.1 Marco normativo", bold=True, indent_first=False)
    body += make_p("Las Prácticas Profesionalizantes son estrategias y actividades formativas que forman parte de la propuesta curricular y buscan que los estudiantes consoliden, integren y amplíen las capacidades y saberes propios del perfil profesional. Son organizadas por la institución educativa, pueden desarrollarse dentro o fuera de ella y se referencian en situaciones reales de trabajo (Consejo Federal de Educación [CFE], 2008, 2014).")
    body += make_p("Este encuadre se apoya en la Ley N.º 26.058 de Educación Técnico Profesional (2005), que establece la vinculación de la modalidad con el mundo del trabajo y la producción. Las PP se distinguen del régimen de pasantías regulado por la Ley N.º 26.427 (2008): no constituyen una relación laboral, sino un espacio curricular bajo responsabilidad de la escuela. La Resolución CFE N.º 283/16 (CFE, 2016) enmarca las líneas de mejora continua de la modalidad.")
    body += make_p("En el plano jurisdiccional, la Resolución Ministerial N.º 0071/5 (MEd)-19 del Ministerio de Educación de Tucumán regula las PP en las escuelas técnicas y agrotécnicas de la provincia. Fija una carga obligatoria de 200 horas reloj como requisito para la titulación y una relación máxima de un docente tutor cada 20 estudiantes (Ministerio de Educación de Tucumán, 2019).")

    body += make_p("2.2 Marco teórico", bold=True, indent_first=False, space_before=160)
    body += make_p("La práctica docente en la escuela técnica transcurre en lo que Schön (1992) llama «zonas de pantano»: situaciones inciertas, singulares y conflictivas que no se resuelven aplicando técnicas previamente establecidas. Para su diseño se adopta la planificación estratégica situacional de Matus (1987) en cuatro momentos encadenados (Tabla 1), articulada con los aportes de Jacinto (2018) sobre inserción laboral de jóvenes técnicos y de Del Castillo y Garay (2023) sobre juventudes rurales de Burruyacú.")

    body += make_apa_table(
        "Tabla 1",
        "Momentos de la planificación estratégica situacional y apartados del PMI",
        ["Momento", "Pregunta que orienta", "Apartado del PMI"],
        [
            ["Explicativo", "¿Qué es, qué fue y qué tiende a ser?", "3. Diagnóstico y 4. Problema"],
            ["Normativo", "¿Qué debe ser?", "5. Objetivos"],
            ["Estratégico", "¿Qué puede ser y con quiénes?", "6. Estrategia y mapa de actores"],
            ["Táctico-operacional", "¿Qué hacer y cómo verificarlo?", "6.c Monitoreo y 7. Cronograma"],
        ],
        "Elaboración propia a partir de Matus (1987)."
    )

    body += make_p("2.3 Antecedentes institucionales y registros de la DETyFP", bold=True, indent_first=False, space_before=160)
    body += make_p("En la observación de campo realizada el 23 de septiembre de 2026 (Práctica I, entrevista al Ing. Jorge Latife), la escuela informó vínculos de PP con APRONOR (incluyendo la participación en Expo Apronor 2025), el INTA, la EEAOC y la Cooperativa Unión y Progreso. El cruce con el Informe de Actas Acuerdo Firmadas 2026 y de Proyectos Internos de PP de la DETyFP (2026a) permitió verificar que: (1) en PP Externas (Orden N.º 75), la E.A. Mariano Ramos registra 1 Acta Acuerdo firmada por la Secretaría de Estado de Educación (SEE) con la Cooperativa Unión y Progreso Ltda. de La Ramada (Ruta Prov. 317 Km 7,5, a 1,26 km de la escuela) para 10 estudiantes; (2) los vínculos con APRONOR, INTA y EEAOC aún no figuran con acta acuerdo externa registrada para la escuela en el padrón 2026 de la DETyFP; y (3) en PP Internas (Orden N.º 12), la escuela registra 4 proyectos internos de PP en el predio productivo «La Agronomía».")

    # Section 3
    body += make_p("3. Diagnóstico, caracterización de la institución y su entorno", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    body += make_p("3.1 Caracterización de la institución y matrícula por año de estudio", bold=True, indent_first=False)
    body += make_p("La Escuela Agrotécnica Mariano Ramos (CUE 900063400 / ESC-11, Circuito I) se ubica en calle 24 de Septiembre S/N.°, localidad de La Ramada, Comuna Rural La Ramada y La Cruz, departamento Burruyacú (coordenadas -26.687221, -64.946104), bajo la dirección de la Prof. María Paula Orse. Funciona en doble escolaridad con comedor y cuenta a media cuadra con el predio productivo «La Agronomía». La Tabla 2 presenta la matrícula real y la repitencia por año de estudio relevadas por la DETyFP (2026b).")

    body += make_apa_table(
        "Tabla 2",
        "Matrícula y repitencia por ciclo y año de estudio en la Escuela Agrotécnica Mariano Ramos (CUE 9000634)",
        ["Ciclo / Orientación", "Año", "Promov./Ingreso", "Repitentes", "Total", "Repitencia (%)", "Peso (%)"],
        [
            ["Ciclo Básico", "1.º año", "58", "12", "70", "17,1", "30,4"],
            ["Ciclo Básico", "2.º año", "49", "9", "58", "15,5", "25,2"],
            ["Ciclo Básico", "3.º año", "36", "7", "43", "16,3", "18,7"],
            ["Subtotal Ciclo Básico", "1.º a 3.º", "143", "28", "171", "16,4", "74,3"],
            ["Ciclo Superior (Res. 106/5)", "4.º año", "25", "0", "25", "0,0", "10,9"],
            ["Ciclo Superior (Res. 106/5)", "5.º año", "12", "0", "12", "0,0", "5,2"],
            ["Ciclo Superior (Res. 106/5)", "6.º año", "12", "1", "13", "7,7", "5,7"],
            ["Ciclo Superior (Res. 106/5)", "7.º año (PP)", "9", "0", "9", "0,0", "3,9"],
            ["Subtotal Ciclo Superior", "4.º a 7.º", "58", "1", "59", "1,7", "25,7"],
            ["Total Institucional", "1.º a 7.º", "201", "29", "230", "12,6", "100,0"],
        ],
        "Elaboración propia a partir del Relevamiento de Oferta Educativa de la DETyFP (2026b)."
    )

    body += make_p("3.2 Población y territorio", bold=True, indent_first=False, space_before=160)
    body += make_p("Burruyacú pasó de 36.951 habitantes en 2010 a 45.476 en 2022 (+23,1% frente al 19,6% provincial), con 4.933 adolescentes de 12 a 17 años (10,8%) y una edad mediana de 27 años (INDEC, 2023a). La localidad de La Ramada creció un 62,7% (de 1.409 a 2.293 habitantes). El departamento concentra el 44,3% de los granos de Tucumán (Bolsa de Comercio de Rosario, 2018), pero sus explotaciones agropecuarias se redujeron de 1.416 en 1988 a 238 en 2018 (Del Castillo y Garay, 2023).")

    body += make_apa_table(
        "Tabla 3",
        "Indicadores demográficos de Burruyacú y de la provincia de Tucumán (Censo 2022)",
        ["Indicador", "Burruyacú", "Tucumán", "Año", "Fuente"],
        [
            ["Población (hab.)", "36.951", "1.448.188", "2010", "INDEC"],
            ["Población (hab.)", "45.476", "1.731.820", "2022", "INDEC"],
            ["Variación intercensal (%)", "23,1", "19,6", "2010-2022", "Elaboración propia"],
            ["Crecimiento anual medio (por mil)", "18,0", "15,5", "2010-2022", "Elaboración propia"],
            ["Población de 0 a 14 años (%)", "26,4", "23,2", "2022", "Elaboración propia s/INDEC"],
            ["Población de 12 a 17 años (%)", "10,8", "9,7", "2022", "Elaboración propia s/INDEC"],
            ["Edad mediana (años)", "27", "30", "2022", "INDEC"],
            ["Índice de dependencia potencial", "54", "51", "2022", "INDEC"],
        ],
        "Elaboración propia a partir de INDEC (2023a)."
    )

    body += make_p("3.3 Estructura del sistema educativo y posición en la red ETP provincial", bold=True, indent_first=False, space_before=160)
    body += make_p("Las escuelas técnicas de Tucumán registran un abandono interanual del 10,0% (con picos de 10,2% en 3.º año y 14,4% en 4.º año) y una tasa de egreso del 50,0%, diez puntos inferior al total del nivel secundario (59,94%) (Ministerio de Educación de Tucumán, 2025b). En el padrón 2026 de la DETyFP (39 escuelas secundarias de ETP: 23 técnicas y 16 agrotécnicas, con 1.735 estudiantes en 7.º año, de los cuales 366 corresponden a agrotécnicas), la E.A. Mariano Ramos es la única escuela secundaria técnica o agrotécnica de Burruyacú y presenta la cohorte de 7.º año más reducida entre las agrotécnicas consolidadas (9 alumnos frente a un promedio sectorial de 26,1).")

    body += make_apa_table(
        "Tabla 4",
        "Posicionamiento de la E.A. Mariano Ramos en la red provincial de ETP y de Prácticas Profesionalizantes (2026)",
        ["Dimensión comparada (DETyFP 2026)", "Total ETP Tucumán", "Escuelas Agrotécnicas", "E.A. Mariano Ramos"],
        [
            ["Establecimientos secundarios de ETP", "39", "16", "1 (única en Burruyacú)"],
            ["Matrícula en 7.º año (alumnos en PP)", "1.735", "366", "9 (2,5% del sector agro)"],
            ["Promedio de alumnos de 7.º año por escuela", "46,9", "26,1", "9,0 (menor cohorte agro)"],
            ["Proyectos internos de PP registrados (2026)", "179", "62", "4 (en «La Agronomía»)"],
            ["Actas acuerdo de PP externas en SEE (2026)", "98", "8", "1 (Coop. Unión y Progreso)"],
        ],
        "Elaboración propia a partir de DETyFP (2026a, 2026b)."
    )

    body += make_p("3.4 Nivel educativo de la población y 3.5 Mercado de trabajo", bold=True, indent_first=False, space_before=160)
    body += make_p("Burruyacú registra el ICSE más alto de privación social en Tucumán (0,396). La asistencia escolar de 15 a 17 años cae al 77,1% (vs. 86,0% provincial) y entre los 18 y 24 años al 26,5% (vs. 46,1%). Solo el 23,0% de la población de 25 años y más completó el secundario o nivel superior (vs. 47,2% provincial) (INDEC, 2023b). En el mercado laboral, el 60,9% de los ocupados son asalariados y la rama agropecuaria concentra el 32,3% de los ocupados con rama declarada (3.586 personas, 82,6% asalariadas), cinco veces la proporción provincial del 6,1% (INDEC, 2024), con una informalidad urbana del 44,6% (Dirección de Estadística de la Provincia de Tucumán, s.f.).")

    # Section 4
    body += make_p("4. Identificación del problema", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    body += make_p("Problema central: las Prácticas Profesionalizantes de la Escuela Agrotécnica Mariano Ramos se apoyan en cuatro proyectos internos en «La Agronomía», un acta acuerdo externa con la Cooperativa Unión y Progreso y vínculos valiosos con actores científicos y productivos del territorio (APRONOR, INTA y EEAOC), pero no cuentan con un dispositivo institucional integral que formalice la totalidad de la red externa, articule las prácticas con los espacios curriculares del ciclo superior y con el calendario agroproductivo, y sistematice digitalmente el registro de las 200 horas reloj, la evaluación de capacidades y el seguimiento de egresados.")

    # Section 5
    body += make_p("5. Objetivos", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    body += make_p("Objetivo general: Fortalecer y sistematizar las Prácticas Profesionalizantes de la Escuela Agrotécnica Mariano Ramos mediante un dispositivo institucional y una aplicación digital de gestión que formalicen la totalidad de los vínculos con el entorno socioproductivo, articulen los proyectos internos y externos con la enseñanza del ciclo superior y el calendario agrícola, y garanticen el seguimiento de las 200 horas reloj y su evaluación durante el ciclo lectivo 2027.")
    body += make_p("Objetivos específicos: (1) Formalizar y ampliar la red de entidades del territorio que reciben estudiantes en PP (renovando el acta acuerdo con la Cooperativa Unión y Progreso, suscribiendo actas en SEE con APRONOR, INTA y EEAOC, e incorporando al menos dos nuevas entidades locales); (2) Diseñar e implementar, junto con el equipo docente e instructores de «La Agronomía», un circuito institucional de planificación articulado con los espacios curriculares del ciclo superior y con el calendario agroproductivo; y (3) Implementar un sistema digital e institucional de registro de las 200 horas reloj, bitácora del estudiante, evaluación conjunta por rúbricas y seguimiento de egresados integrado al Portal Provincial de PP de la DETyFP.")

    # Section 6
    body += make_p("6. Descripción de la estrategia, mapa de actores y monitoreo", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    body += make_p("El dispositivo articula a once actores estratégicos (Equipo Directivo, Docentes e Instructores, Estudiantes de 6.º y 7.º año, Familias, DETyFP/Supervisión Circuito I, Cooperativa Unión y Progreso, APRONOR, INTA y EEAOC, Comuna Rural La Ramada y La Cruz, Productores/Empacadoras citrícolas e Instituto Superior «Integración de las Américas» / Misión Monotécnica N.º 11) y se monitorea mediante seis indicadores con línea de base 2026 verificada (Tabla 5).")

    body += make_apa_table(
        "Tabla 5",
        "Matriz de indicadores de monitoreo y evaluación con línea de base 2026 y metas 2027",
        ["Indicador", "Línea de base 2026 (DETyFP)", "Meta 2027", "Fuente", "Frecuencia"],
        [
            ["Entidades con acta acuerdo firmada en SEE", "1 firmada (Coop. Unión y Progreso) + 3 sin acta", "4 actuales formalizadas + ≥ 2 nuevas", "Registro DETyFP / App", "Cuatrimestral"],
            ["Estudiantes de 7.º año con PP registrada y ≥ 200 hs", "9 alumnos en 7.º año (2026)", "100% de la cohorte 2027 (13 alumnos)", "Bitácora digital en App", "Mensual"],
            ["Proyectos formativos articulados con asignaturas", "4 proyectos internos + 1 externo", "100% articulados con ≥ 2 asignaturas", "Proyectos formativos", "Cuatrimestral"],
            ["PP con evaluación conjunta docente-entidad", "Sin registro estandarizado", "Al menos 85% co-evaluados", "Rúbricas digitales", "Cierre de PP"],
            ["Valoración de estudiantes y entidades", "Sin medición previa", "Promedio ≥ 4,0 sobre 5,0", "Encuesta anual", "Anual"],
            ["Retención interanual en Ciclo Superior", "59 alumnos en Ciclo Superior", "Reducción de ≥ 5 pp en desgranamiento", "Relevamiento Anual", "Anual"],
        ],
        "Elaboración propia a partir de DETyFP (2026a, 2026b)."
    )

    # Section 7 & 8
    body += make_p("7. Cronograma y 8. Resultados y productos", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    body += make_p("El cronograma se despliega en los seis bimestres del ciclo lectivo 2027 (Feb-Mar a Dic) e incluye la puesta en marcha de la Aplicación Web Institucional de Gestión de PP de la E.A. Mariano Ramos, el protocolo institucional, la firma de convenios y actas acuerdo, la bitácora digital de 200 horas reloj, las rúbricas conjuntas, el primer relevamiento de egresados y el informe anual de evaluación.")

    # Section 9
    body += make_p("9. Bibliografía", bold=True, align="center", indent_first=False, space_before=240, space_after=120)
    bib_entries = [
        "Bolsa de Comercio de Rosario. (2018, 6 de julio). Tucumán y su potencial agrícola y agroindustrial. https://bcr.com.ar/es/print/pdf/node/72684",
        "Consejo Federal de Educación. (2008). Resolución CFE N.º 47/08: Lineamientos y criterios para la organización institucional y curricular de la educación técnico profesional.",
        "Consejo Federal de Educación. (2014). Resolución CFE N.º 229/14: Criterios federales para la organización institucional y lineamientos curriculares de la ETP.",
        "Consejo Federal de Educación. (2016). Resolución CFE N.º 283/16: Mejora continua de la educación técnico profesional.",
        "Del Castillo, A. y Garay, A. (2023). Situación educativa y laboral de las juventudes rurales de Burruyacu (Tucumán, Argentina). Folia Histórica del Nordeste, (46), 89-114. https://doi.org/10.30972/fhn.4605903",
        "Dirección de Educación Técnica y Formación Profesional. (2026a). Informe de Actas Acuerdo Firmadas 2026 de Prácticas Profesionalizantes Externas y Relevamiento de Proyectos Internos de PP. Ministerio de Educación de Tucumán.",
        "Dirección de Educación Técnica y Formación Profesional. (2026b). Relevamiento de Oferta Educativa, Matrícula por Especialidad y Padrón Georreferenciado de Escuelas Técnicas y Agrotécnicas de Tucumán. Ministerio de Educación de Tucumán.",
        "Instituto Nacional de Estadística y Censos. (2023a). Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Indicadores demográficos, por sexo y edad [Cuadros 4.24 y 9.24]. INDEC.",
        "Instituto Nacional de Estadística y Censos. (2023b). Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Educación [Cuadros 1.24, 2.24 y 3.24]. INDEC.",
        "Instituto Nacional de Estadística y Censos. (2024). Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Características económicas de la población [Cuadros 1, 3 y 6]. INDEC.",
        "Jacinto, C. (Comp.). (2018). El secundario vale: Saberes, certificados y títulos técnicos en la inserción laboral de jóvenes. Miño y Dávila.",
        "Ley N.º 26.058 de Educación Técnico Profesional. (2005). Boletín Oficial de la República Argentina.",
        "Ley N.º 26.427 de Pasantías Educativas. (2008). Boletín Oficial de la República Argentina.",
        "Matus, C. (1987). Política, planificación y gobierno. Fundación Altadir.",
        "Ministerio de Educación de Tucumán. (2019). Resolución Ministerial N.º 0071/5 (MEd)-19: Prácticas Profesionalizantes.",
        "Ministerio de Educación de Tucumán. (2025a, 7 de abril). Estudiantes de la Escuela Agrotécnica Mariano Ramos participaron en la Expo Apronor 2025.",
        "Ministerio de Educación de Tucumán. (2025b). Situación diagnóstica: Escuelas técnicas y agrotécnicas de Tucumán (Informe abril 2025). Dirección de Planeamiento y Calidad Educativa.",
        "Schön, D. A. (1992). La formación de profesionales reflexivos: Hacia un nuevo diseño de la enseñanza y el aprendizaje en las profesiones. Paidós.",
        "Secretaría de Educación y Organización de Estados Iberoamericanos. (2025). Provincia de Tucumán: Tendencias demográficas recientes e impactos en las ofertas del nivel inicial.",
        "Universidad Pedagógica Nacional. (2022). Análisis del entorno socio productivo, económico, laboral y educativo. Unipe Digital."
    ]
    for b in bib_entries:
        body += make_p(b, indent_first=False, hanging=True, space_after=80)

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {body}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>"""

    content_types_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

    rels_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

    with zipfile.ZipFile(path_out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)


if __name__ == "__main__":
    HTML_PRINT_OUT.write_text(HTML_APA7_CONTENT, encoding="utf-8")
    print("HTML APA 7 escrito en:", HTML_PRINT_OUT)
    build_docx(DOCX_OUT)
    print("DOCX APA 7 escrito en:", DOCX_OUT)
