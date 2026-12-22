"""Genera las páginas por servicio de Empresarial Axis a partir de index.html.

Usa el mismo ícono-sprite, encabezado, pie, botón flotante y barra del celular de la portada,
así cualquier cambio de contacto en index.html se replica volviendo a correr este script:

    python3 paginas.py <carpeta-del-sitio>
"""
import html
import json
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1])
SITIO = "https://empresarialaxis.com"
WA = "https://wa.me/573184479028"
idx = RAIZ.joinpath("index.html").read_text(encoding="utf-8")


def entre(a: str, b: str) -> str:
    i = idx.index(a)
    return idx[i:idx.index(b, i)]


sprite = entre('    <svg width="0" height="0" class="sprite"', '    <a class="skip-link"')
header = entre('    <header class="topbar">', '    <main id="contenido">')
pie = idx[idx.index('    <footer class="footer">'):idx.index('  </body>')]
calculadora = entre('      <!-- ============ CALCULADORA', '      <!-- ============ QUIZ')
for k in ["#servicios", "#calculadora", "#comparar", "#como-funciona", "#preguntas"]:
    header = header.replace(f'href="{k}"', f'href="index.html{k}"')
header = header.replace('href="#inicio"', 'href="index.html"')
e = html.escape


def wa(msg: str, track: str, txt: str, cls: str = "btn btn-wa btn-lg") -> str:
    return (f'<a class="{cls}" href="{WA}" data-wa="{e(msg)}" data-track="{track}" target="_blank" rel="noopener">'
            f'<svg class="icon" aria-hidden="true"><use href="#i-wa" /></svg> {txt}</a>')


SERVICIOS = [
    ("medicina-prepagada.html", "Medicina prepagada", "i-hospital"),
    ("planes-complementarios.html", "Planes complementarios", "i-plus"),
    ("afiliacion-eps.html", "Afiliación a EPS", "i-steth"),
    ("traslado-eps.html", "Traslado de EPS", "i-compare"),
    ("arl-independientes.html", "ARL para independientes", "i-shield"),
    ("salud-para-empresas.html", "Salud y ARL para empresas", "i-briefcase"),
    ("documentos-afiliacion.html", "Guía de documentos", "i-doc"),
]

PAGINAS = [
    {
        "archivo": "medicina-prepagada.html",
        "titulo": "Medicina prepagada: compara y cotiza | Empresarial Axis",
        "desc": "Comparamos planes de medicina prepagada según tu edad, familia y ciudad: clínicas, preexistencias y valor mensual. Asesoría sin costo por WhatsApp.",
        "miga": "Medicina prepagada",
        "kicker": "Medicina prepagada",
        "h1": "Medicina prepagada <span class=\"accent\">sin letra pequeña</span>",
        "lead": "Antes de firmar, te mostramos lado a lado qué cubre cada plan, qué clínicas incluye, qué no cubre y cuánto vas a pagar al mes. Tú decides con toda la información.",
        "wa": ("Hola, quiero cotizar medicina prepagada.", "wa_pg_prepagada", "Cotizar mi prepagada"),
        "puntos": ["Comparamos varias entidades", "Para ti o para toda tu familia", "Asesoría sin costo"],
        "para_quien_t": "¿Para quién es?",
        "para_quien": [
            ("i-family", "Familias con niños", "Quieren pediatra y urgencias con agilidad, sin depender solo de la EPS."),
            ("i-steth", "Quien quiere ir directo al especialista", "En la mayoría de planes no necesitas remisión del médico general."),
            ("i-clock", "Agendas apretadas", "Más opciones de horario y de médicos para no perder días de trabajo."),
            ("i-hospital", "Quien busca una red de clínicas más amplia", "Acceso a clínicas y consultorios privados según el plan."),
        ],
        "revisar_t": "Lo que revisamos contigo antes de que firmes",
        "revisar": [
            ("Red de clínicas y médicos", "Que las clínicas y especialistas que te importan estén en el plan y en tu ciudad."),
            ("Preexistencias y exclusiones", "Qué condiciones de salud que ya tienes quedan por fuera o con restricciones."),
            ("Periodos de espera", "Desde cuándo puedes usar cada servicio después de afiliarte."),
            ("Valor mensual y reajustes", "Cuánto pagas hoy, cómo cambia con la edad y qué pasa al renovar."),
            ("Bonos o copagos", "Cuánto pagas cada vez que usas una consulta o un servicio."),
            ("Beneficiarios", "A quién puedes incluir y cómo cambia el valor por cada persona."),
        ],
        "nota": "Para tener medicina prepagada en Colombia debes seguir afiliado a una EPS y al día con tus aportes: la prepagada es un plan adicional, no reemplaza a la EPS.",
        "faq": [
            ("¿Cuánto cuesta la medicina prepagada?", "Depende de la entidad, el plan, la edad de cada persona y la ciudad. Por eso no hay un precio único: te cotizamos varias opciones con tus datos y te explicamos la diferencia entre ellas."),
            ("¿Necesito estar en una EPS?", "Sí. La medicina prepagada es adicional: debes seguir afiliado a una EPS y al día con tus aportes a salud."),
            ("¿Me cubren las enfermedades que ya tengo?", "Puede que no. Al afiliarte llenas una declaración de salud y la entidad puede excluir preexistencias o ponerles condiciones. Te explicamos qué revisar para que no te lleves sorpresas."),
            ("¿Puedo afiliar a toda mi familia?", "Sí. Puedes incluir a tu pareja, hijos y en algunos casos a otros familiares. Cada persona tiene su valor según la edad y el plan."),
            ("¿Cobran por la asesoría?", "No. La asesoría es sin costo para ti; solo pagas el plan que elijas, directamente a la entidad."),
        ],
        "cta_t": "Cotiza tu medicina prepagada hoy",
        "cta_p": "Dinos quiénes necesitan el plan, sus edades y en qué ciudad están. Te respondemos por WhatsApp.",
        "servicio": "Asesoría en medicina prepagada",
    },
    {
        "archivo": "planes-complementarios.html",
        "titulo": "Plan complementario de salud EPS | Empresarial Axis",
        "desc": "Mejora la atención de tu EPS con un plan complementario. Te explicamos qué incluye, si te conviene y te ayudamos a afiliarte, sin costo.",
        "miga": "Planes complementarios",
        "kicker": "Planes complementarios",
        "h1": "Mejora tu EPS <span class=\"accent\">sin pagar una prepagada</span>",
        "lead": "El plan complementario lo ofrece tu misma EPS: pagas un valor mensual adicional y recibes una atención más cómoda. Te decimos si es la mejor opción para ti o si te conviene otra.",
        "wa": ("Hola, quiero información sobre planes complementarios de salud.", "wa_pg_complementario", "Quiero un plan complementario"),
        "puntos": ["Lo ofrece tu propia EPS", "Valor mensual adicional", "Te acompañamos en la afiliación"],
        "para_quien_t": "¿Para quién es?",
        "para_quien": [
            ("i-plus", "Quien quiere más comodidad", "Mejorar la atención de su EPS sin dar el salto a una prepagada."),
            ("i-family", "Familias", "Una opción para todos en casa con un valor más moderado."),
            ("i-clock", "Quien necesita más agilidad", "Según el plan, citas más rápidas o con más opciones de horario."),
            ("i-compare", "Quien está entre dos opciones", "Te comparamos el complementario con la prepagada para que elijas bien."),
        ],
        "revisar_t": "Lo que revisamos contigo",
        "revisar": [
            ("Qué incluye el plan", "Qué mejora frente a tu EPS: red, agilidad, comodidades de hospitalización, según la entidad."),
            ("Valor mensual", "Cuánto pagas por cada persona y cómo cambia con la edad."),
            ("Preexistencias", "Si alguna condición de salud tiene restricciones dentro del plan."),
            ("Periodos de espera", "Desde cuándo puedes usar cada beneficio."),
            ("Red de atención", "Qué clínicas y centros médicos adicionales tienes cerca."),
            ("Complementario o prepagada", "Cuál de los dos tiene más sentido para tu caso y tu presupuesto."),
        ],
        "nota": "Para tener un plan complementario debes estar afiliado a la EPS que lo ofrece y al día con tus aportes. Los beneficios exactos dependen de cada EPS y de cada plan.",
        "faq": [
            ("¿Qué diferencia hay con la medicina prepagada?", "El plan complementario lo ofrece tu propia EPS y mejora la comodidad del servicio. La medicina prepagada la ofrece una empresa especializada y suele dar acceso directo a especialistas y a una red más amplia; normalmente cuesta más."),
            ("¿Puedo tener un complementario de otra EPS?", "No. El plan complementario es de la misma EPS en la que estás afiliado."),
            ("¿Cuánto cuesta?", "Depende de la EPS, el plan y la edad de cada persona. Te cotizamos con tus datos."),
            ("¿Cobran por la asesoría?", "No. La asesoría es sin costo para ti."),
        ],
        "cta_t": "Averigua si un complementario te conviene",
        "cta_p": "Cuéntanos en qué EPS estás y quiénes necesitan el plan. Te respondemos por WhatsApp.",
        "servicio": "Asesoría en planes complementarios de salud",
    },
    {
        "archivo": "afiliacion-eps.html",
        "titulo": "Afiliación a EPS: requisitos y trámite | Empresarial Axis",
        "desc": "Cómo afiliarte a una EPS como empleado, independiente o beneficiario: requisitos, documentos y aportes. Te acompañamos en el trámite sin costo.",
        "miga": "Afiliación a EPS",
        "kicker": "Afiliación a EPS",
        "h1": "Afíliate a tu EPS <span class=\"accent\">sin reprocesos</span>",
        "lead": "Te decimos cómo te corresponde afiliarte, qué documentos necesitas, a quién puedes incluir y qué EPS tiene buena red en tu ciudad. Y te acompañamos en el trámite.",
        "wa": ("Hola, quiero afiliarme a una EPS. ¿Me ayudan con el trámite?", "wa_pg_afiliacion", "Afiliarme a una EPS"),
        "puntos": ["Empleados e independientes", "Incluye a tu familia", "Te acompañamos en el trámite"],
        "para_quien_t": "¿Cuál es tu caso?",
        "para_quien": [
            ("i-briefcase", "Empiezas un trabajo", "Tú eliges la EPS y tu empleador reporta el ingreso y paga los aportes contigo."),
            ("i-laptop", "Eres independiente", "Te afilias como cotizante y pagas tu aporte cada mes por la planilla PILA."),
            ("i-family", "Quieres incluir a tu familia", "Pareja, hijos y, en algunos casos, padres pueden quedar como beneficiarios."),
            ("i-help", "No sabes en qué estado estás", "Revisamos contigo si sigues activo en una EPS antes de iniciar el trámite."),
        ],
        "revisar_t": "Lo que debes saber antes de afiliarte",
        "revisar": [
            ("Tú eliges la EPS", "La elección es libre: ni tu empleador ni nadie más puede escogerla por ti."),
            ("Aporte si eres empleado", "Por regla general es el 12,5 % de tu salario: 4 % lo pones tú y 8,5 % tu empleador."),
            ("Aporte si eres independiente", "Pagas el 12,5 % sobre tu base de cotización. En contratos de prestación de servicios, la base es el 40 % del valor mensual y nunca menos de un salario mínimo."),
            ("Beneficiarios", "Tu cónyuge o compañero permanente, los hijos menores de 25 años que dependan de ti y los hijos con incapacidad permanente."),
            ("Tus padres", "Pueden ser beneficiarios si dependen de ti y no tienes cónyuge, compañero permanente ni hijos con derecho."),
            ("Elige por la red", "Mira qué clínicas e IPS te quedan cerca antes de decidir por el nombre."),
        ],
        "nota": "Información general basada en la normativa del Sistema General de Seguridad Social en Salud (Decreto 780 de 2016). Revisamos tu caso concreto antes de iniciar cualquier trámite.",
        "faq": [
            ("¿Qué documentos necesito para afiliarme a una EPS?", "El Formulario Único de Afiliación, tu documento de identidad y el de tus beneficiarios, más los que prueban el parentesco, como el registro civil. En nuestra guía de documentos tienes la lista para imprimir."),
            ("¿Puedo afiliarme a una EPS como independiente?", "Sí. Te afilias como cotizante independiente y pagas tu aporte mensual por la planilla PILA."),
            ("¿Hasta qué edad puedo tener a mis hijos como beneficiarios?", "Hasta que cumplan 25 años si dependen económicamente de ti. Si tienen una incapacidad permanente y dependen de ti, no hay límite de edad."),
            ("¿Mi empresa puede escoger la EPS por mí?", "No. La elección de la EPS es libre y la haces tú."),
            ("Ya tengo EPS, ¿debo afiliarme otra vez?", "No. Si quieres otra EPS, lo que corresponde es un traslado y tiene sus propios requisitos."),
            ("¿Cobran por la asesoría?", "No. La asesoría es sin costo para ti; tus aportes se pagan por los canales oficiales."),
        ],
        "cta_t": "Empieza tu afiliación hoy",
        "cta_p": "Dinos si eres empleado o independiente, en qué ciudad vives y a quién quieres incluir. Te respondemos por WhatsApp.",
        "servicio": "Asesoría en afiliación a EPS",
    },
    {
        "archivo": "traslado-eps.html",
        "titulo": "Traslado de EPS: requisitos y trámite | Empresarial Axis",
        "desc": "Cómo cambiarte de EPS: 360 días de permanencia, excepciones y trámite. Revisamos si ya puedes trasladarte y te acompañamos sin costo.",
        "miga": "Traslado de EPS",
        "kicker": "Traslado de EPS",
        "h1": "Cámbiate de EPS <span class=\"accent\">sin enredos</span>",
        "lead": "Te decimos si ya puedes trasladarte, cuál EPS tiene mejor red en tu ciudad y te guiamos paso a paso en el trámite, para que tú y tu familia queden bien afiliados.",
        "wa": ("Hola, quiero cambiarme de EPS. ¿Me ayudan a revisar si ya puedo?", "wa_pg_traslado", "Revisar si puedo cambiarme"),
        "puntos": ["Revisamos si ya cumples", "Comparamos EPS en tu ciudad", "Te guiamos en el trámite"],
        "para_quien_t": "¿Te pasa algo de esto?",
        "para_quien": [
            ("i-clock", "Las citas tardan demasiado", "Quieres una EPS con mejor oportunidad de citas en tu zona."),
            ("i-pin", "Te cambiaste de ciudad o de barrio", "Necesitas una EPS con buena red cerca de donde vives ahora."),
            ("i-family", "Vas a afiliar a tu familia", "Pareja, hijos o padres como beneficiarios en tu EPS."),
            ("i-doc", "Es tu primera afiliación", "Empiezas a trabajar o a cotizar como independiente."),
        ],
        "revisar_t": "Lo que debes saber antes de trasladarte",
        "revisar": [
            ("Tiempo mínimo en tu EPS", "Por regla general debes llevar 360 días en tu EPS actual para trasladarte. La norma prevé algunas excepciones (Decreto 780 de 2016, art. 2.1.7.3)."),
            ("Dónde se hace el trámite", "La solicitud se hace en el Sistema de Afiliación Transaccional del Ministerio de Salud (miseguridadsocial.gov.co) o ante la EPS."),
            ("Tu familia se va contigo", "El traslado incluye a tu grupo familiar inscrito como beneficiario."),
            ("Nadie internado", "Para trasladarte, ni tú ni tus beneficiarios pueden estar hospitalizados en ese momento."),
            ("Elige por la red, no por el nombre", "Lo que más importa es qué IPS y clínicas te quedan cerca y qué tan rápido dan citas."),
            ("Fecha en que quedas", "La EPS nueva te confirma desde cuándo empiezas a recibir atención con ella."),
        ],
        "nota": "Información general basada en la normativa vigente del Sistema General de Seguridad Social en Salud. Revisamos tu caso concreto antes de iniciar cualquier trámite.",
        "faq": [
            ("¿Cuánto tiempo debo llevar en mi EPS para cambiarme?", "Por regla general, 360 días en la misma EPS. Hay excepciones previstas en la norma; revisamos si alguna aplica a tu caso."),
            ("¿Cómo se hace el traslado?", "Se solicita en el Sistema de Afiliación Transaccional del Ministerio de Salud (miseguridadsocial.gov.co) o directamente con la EPS. Te guiamos en cada paso."),
            ("¿Mis beneficiarios también se trasladan?", "Sí. Tu grupo familiar inscrito como beneficiario se traslada contigo."),
            ("¿Qué documentos necesito?", "El Formulario Único de Afiliación y la copia del documento de identidad tuyo y de tus beneficiarios, más los que prueban el parentesco. Mira nuestra guía de documentos para imprimir."),
            ("¿Cuál es la mejor EPS?", "Depende de tu ciudad y de lo que necesites. Comparamos la red de atención cerca de tu casa o trabajo para recomendarte la que más te sirve."),
            ("¿Cobran por la asesoría?", "No. La asesoría es sin costo para ti."),
        ],
        "cta_t": "Revisemos si ya te puedes cambiar",
        "cta_p": "Dinos en qué EPS estás, desde cuándo y en qué ciudad vives. Te respondemos por WhatsApp.",
        "servicio": "Asesoría en traslado de EPS",
    },
    {
        "archivo": "arl-independientes.html",
        "titulo": "Afiliación a ARL para independientes | Empresarial Axis",
        "desc": "ARL para independientes y contratistas: cuándo es obligatoria, tarifas por nivel de riesgo y cómo afiliarte. Asesoría sin costo por WhatsApp.",
        "calculadora": True,
        "miga": "ARL para independientes",
        "kicker": "ARL para independientes",
        "h1": "Tu ARL como independiente, <span class=\"accent\">bien hecha</span>",
        "lead": "Te decimos si estás obligado, qué nivel de riesgo te corresponde, cuánto vas a pagar y te ayudamos a afiliarte para que tu contrato no se detenga.",
        "wa": ("Hola, soy independiente y necesito afiliarme a una ARL.", "wa_pg_arl", "Afiliarme a ARL"),
        "puntos": ["Nivel de riesgo correcto", "Cálculo de tu aporte", "Afiliación acompañada"],
        "para_quien_t": "¿Cuándo es obligatoria?",
        "para_quien": [
            ("i-doc", "Contrato de más de un mes", "Si tienes contrato de prestación de servicios superior a un mes, la afiliación es obligatoria."),
            ("i-alert", "Actividades de alto riesgo", "Si tu actividad es de riesgo IV o V, es obligatoria aunque el contrato sea corto."),
            ("i-briefcase", "Varios contratos a la vez", "Te ayudamos a organizar la afiliación y los aportes de cada uno."),
            ("i-shield", "Independiente sin contrato", "Puedes afiliarte de forma voluntaria para estar protegido."),
        ],
        "revisar_t": "Cómo funciona el aporte",
        "revisar": [
            ("Base de cotización", "Para contratos de prestación de servicios es el 40 % de tus honorarios mensuales; nunca menos de un salario mínimo ni más de 25."),
            ("Riesgo I, II y III", "El aporte lo pagas tú como contratista."),
            ("Riesgo IV y V", "El aporte lo paga el contratante."),
            ("Nivel de riesgo correcto", "Depende de la actividad que realizas. Un nivel mal escogido puede dejarte sin cobertura o hacerte pagar de más."),
            ("Antes de empezar", "Lo ideal es estar afiliado antes de iniciar el contrato, para estar cubierto desde el primer día."),
            ("Pago mensual", "El aporte se paga cada mes junto con salud y pensión en la planilla."),
        ],
        "tabla": {
            "titulo": "Tarifas de cotización a ARL por nivel de riesgo",
            "cols": ["Nivel de riesgo", "% sobre la base de cotización"],
            "filas": [
                ["I · Mínimo", "0,522 %"],
                ["II · Bajo", "1,044 %"],
                ["III · Medio", "2,436 %"],
                ["IV · Alto", "4,350 %"],
                ["V · Máximo", "6,960 %"],
            ],
            "nota": "El nivel exacto depende de la actividad económica registrada. Te ayudamos a identificar el tuyo.",
        },
        "nota": "Información general según el Decreto 1072 de 2015 y la normativa del Sistema General de Riesgos Laborales. Revisamos tu caso antes de afiliarte.",
        "faq": [
            ("¿Tengo que pagar ARL si soy independiente?", "Es obligatoria si tienes un contrato de prestación de servicios de más de un mes, o si tu actividad es de riesgo IV o V aunque el contrato sea más corto. Si no, puedes afiliarte de forma voluntaria."),
            ("¿Sobre qué valor se calcula?", "Sobre el 40 % de tus honorarios mensuales, sin que sea menos de un salario mínimo ni más de 25 salarios mínimos."),
            ("¿Quién paga la ARL?", "En riesgos I, II y III la pagas tú. En riesgos IV y V la paga el contratante."),
            ("¿Qué ARL me conviene?", "Te comparamos opciones según tu actividad y lo que necesitas, y te acompañamos en la afiliación."),
            ("¿Cobran por la asesoría?", "No. La asesoría es sin costo para ti."),
        ],
        "cta_t": "Afíliate a tu ARL sin errores",
        "cta_p": "Cuéntanos tu actividad, la duración de tu contrato y el valor de tus honorarios. Te respondemos por WhatsApp.",
        "servicio": "Asesoría en afiliación a ARL para independientes",
    },
    {
        "archivo": "salud-para-empresas.html",
        "titulo": "Afiliación a ARL y salud para empresas | Empresarial Axis",
        "desc": "Afilia a tus trabajadores a la ARL con el riesgo correcto, mantén a tus contratistas al día y ofrece planes de salud a tu equipo. Asesoría sin costo.",
        "miga": "Empresas y pymes",
        "kicker": "Empresas y pymes",
        "h1": "Tu equipo protegido <span class=\"accent\">y tu empresa al día</span>",
        "lead": "Te ayudamos a afiliar a tus trabajadores a la ARL con el nivel de riesgo correcto, a revisar que tus contratistas estén al día y a ofrecer planes de salud como beneficio para tu gente.",
        "wa": ("Hola, tengo una empresa y quiero asesoría en ARL y salud para mi equipo.", "wa_pg_empresas", "Asesoría para mi empresa"),
        "puntos": ["ARL con el riesgo correcto", "Contratistas al día", "Beneficios de salud para tu equipo"],
        "para_quien_t": "¿En qué te ayudamos?",
        "para_quien": [
            ("i-shield", "Afiliación a ARL", "Trabajadores afiliados antes de empezar a trabajar y con el nivel de riesgo que corresponde."),
            ("i-doc", "Contratistas", "Revisar que tus contratistas estén afiliados a salud, pensión y ARL según su contrato."),
            ("i-family", "Planes de salud como beneficio", "Planes complementarios o de medicina prepagada para tu equipo."),
            ("i-compare", "Comparar opciones", "Te mostramos alternativas de varias entidades para que decidas con claridad."),
        ],
        "revisar_t": "Lo que revisamos contigo",
        "revisar": [
            ("Nivel de riesgo por cargo", "Cada trabajador debe quedar en el nivel que corresponde a su actividad."),
            ("Fechas de afiliación", "La afiliación a ARL debe quedar lista antes de que la persona empiece a trabajar."),
            ("Contratistas", "En riesgos IV y V el aporte a ARL del contratista lo paga la empresa contratante."),
            ("Beneficios para el equipo", "Planes de salud adicionales que ayudan a atraer y retener talento."),
            ("Novedades", "Ingresos, retiros y cambios que deben reportarse a tiempo."),
            ("Un solo contacto", "Te acompañamos para que no tengas que averiguar entidad por entidad."),
        ],
        "nota": "Información general. Las obligaciones exactas dependen del tipo de vinculación de cada persona y de la actividad de tu empresa.",
        "faq": [
            ("¿Cuándo debo afiliar a un trabajador a la ARL?", "Antes de que empiece a trabajar, para que esté cubierto desde el primer día."),
            ("¿Quién paga la ARL de un contratista?", "Si la actividad es de riesgo I, II o III la paga el contratista; si es de riesgo IV o V, la paga la empresa contratante."),
            ("¿Pueden ofrecer medicina prepagada a mi equipo?", "Sí. Te mostramos opciones de planes de salud adicionales para empresas según el tamaño de tu equipo."),
            ("¿Cobran por la asesoría?", "No. La asesoría es sin costo para tu empresa."),
        ],
        "cta_t": "Pongamos al día a tu empresa",
        "cta_p": "Cuéntanos cuántas personas tiene tu equipo y a qué se dedica tu empresa. Te respondemos por WhatsApp.",
        "servicio": "Asesoría en salud y ARL para empresas",
    },
]


def relacionados(actual: str) -> str:
    items = []
    for archivo, nombre, icono in SERVICIOS:
        if archivo == actual:
            continue
        items.append(f'<li><a class="rel-link" href="{archivo}"><span class="service-icon"><svg class="icon" aria-hidden="true"><use href="#{icono}" /></svg></span>{nombre}<svg class="icon rel-arrow" aria-hidden="true"><use href="#i-arrow" /></svg></a></li>')
    return "\n".join(items)


def pagina(p: dict) -> str:
    url = f"{SITIO}/{p['archivo']}"
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    otros_ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": p["servicio"], "serviceType": p["miga"], "url": url,
         "provider": {"@type": "InsuranceAgency", "@id": f"{SITIO}/#negocio", "name": "Empresarial Axis", "url": f"{SITIO}/", "telephone": "+57 318 447 9028"}, "areaServed": {"@type": "Country", "name": "Colombia"},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "COP", "description": "Asesoría sin costo"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITIO}/"},
            {"@type": "ListItem", "position": 2, "name": p["miga"], "item": url}]},
    ]}
    msg, track, txt = p["wa"]
    quien = "\n".join(
        f'<article class="pain card"><span class="service-icon"><svg class="icon" aria-hidden="true"><use href="#{i}" /></svg></span><h3>{t}</h3><p>{d}</p></article>'
        for i, t, d in p["para_quien"])
    revisar = "\n".join(
        f'<li><svg class="icon" aria-hidden="true"><use href="#i-check" /></svg><div><strong>{t}</strong><span>{d}</span></div></li>'
        for t, d in p["revisar"])
    tabla = ""
    if p.get("tabla"):
        t = p["tabla"]
        filas = "\n".join("<tr>" + f'<th scope="row">{f[0]}</th>' + "".join(f"<td>{c}</td>" for c in f[1:]) + "</tr>" for f in t["filas"])
        tabla = f'''
      <section class="section section-soft" aria-labelledby="tabla-title">
        <div class="container">
          <header class="section-head"><p class="kicker">Tarifas</p><h2 id="tabla-title">{t["titulo"]}</h2></header>
          <div class="table-scroll">
            <table class="compare">
              <thead><tr>{"".join(f'<th scope="col">{c}</th>' for c in t["cols"])}</tr></thead>
              <tbody>
{filas}
              </tbody>
            </table>
          </div>
          <p class="fine center">{t["nota"]}</p>
        </div>
      </section>'''
    faq = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    puntos = "\n".join(f'<li><svg class="icon" aria-hidden="true"><use href="#i-check" /></svg> {x}</li>' for x in p["puntos"])

    return f'''<!doctype html>
<html lang="es-CO">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{p["titulo"]}</title>
    <meta name="description" content="{e(p["desc"])}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{url}" />
    <meta name="theme-color" content="#073b55" />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="es_CO" />
    <meta property="og:site_name" content="Empresarial Axis" />
    <meta property="og:title" content="{e(p["titulo"])}" />
    <meta property="og:description" content="{e(p["desc"])}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{SITIO}/assets/og-image.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:image" content="{SITIO}/assets/og-image.jpg" />
    <link rel="icon" href="favicon.ico" sizes="48x48" />
    <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png" />
    <link rel="apple-touch-icon" href="assets/apple-touch-icon.png" />
    <link rel="manifest" href="site.webmanifest" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap" media="print" onload="this.media='all'" />
    <link rel="stylesheet" href="css/styles.css" />
    <script type="application/ld+json">{json.dumps(otros_ld, ensure_ascii=False)}</script>
    <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
    <script defer src="config/site.config.js"></script>
    <script defer src="js/main.js"></script>
  </head>
  <body>
{sprite}    <a class="skip-link" href="#contenido">Saltar al contenido</a>

{header}    <main id="contenido">
      <!-- Generada con tools/paginas.py: edita el contenido allí y vuelve a generar. -->
      <section class="hero page-hero" aria-labelledby="hero-title">
        <div class="container">
          <nav class="crumbs" aria-label="Ruta"><a href="index.html">Inicio</a> <span aria-hidden="true">›</span> <span aria-current="page">{p["miga"]}</span></nav>
          <p class="eyebrow"><span class="dot" aria-hidden="true"></span> {p["kicker"]} · Asesoría sin costo</p>
          <h1 id="hero-title">{p["h1"]}</h1>
          <p class="lead">{p["lead"]}</p>
          <div class="hero-actions">
            {wa(msg, track, txt)}
            <a class="btn btn-ghost btn-lg" href="tel:+573184479028" data-track="call_{track[3:]}"><svg class="icon" aria-hidden="true"><use href="#i-phone" /></svg> Llamar</a>
          </div>
          <ul class="hero-points">
{puntos}
          </ul>
          <p class="firma"><span class="asesora-avatar" aria-hidden="true">NJ</span><span>Te atiende <strong>Nini Johanna Hernández Chacón</strong>, asesora en salud con 10 años de experiencia.</span></p>
          <p class="open-status open-status-dark" data-open-status hidden></p>
        </div>
      </section>

      <section class="section" aria-labelledby="quien-title">
        <div class="container">
          <header class="section-head"><p class="kicker">{p["kicker"]}</p><h2 id="quien-title">{p["para_quien_t"]}</h2></header>
          <div class="pains page-cards">
{quien}
          </div>
        </div>
      </section>

      <section class="section section-dark" aria-labelledby="revisar-title">
        <div class="container">
          <header class="section-head"><p class="kicker kicker-light">Con nosotros</p><h2 id="revisar-title">{p["revisar_t"]}</h2></header>
          <ul class="why-list page-list">
{revisar}
          </ul>
          <p class="page-note"><svg class="icon" aria-hidden="true"><use href="#i-alert" /></svg> {p["nota"]}</p>
          <div class="center">{wa(msg, track + "_mid", "Escríbenos por WhatsApp", "btn btn-wa")}</div>
        </div>
      </section>
{calculadora if p.get("calculadora") else ""}{tabla}
      <section class="section" aria-labelledby="pasos-title">
        <div class="container">
          <header class="section-head"><p class="kicker">Así de fácil</p><h2 id="pasos-title">Cómo te acompañamos</h2></header>
          <ol class="steps">
            <li class="step"><span class="step-icon"><svg class="icon" aria-hidden="true"><use href="#i-chat" /></svg></span><h3>Nos cuentas tu caso</h3><p>Por WhatsApp o llamada, en pocos minutos.</p></li>
            <li class="step"><span class="step-icon"><svg class="icon" aria-hidden="true"><use href="#i-compare" /></svg></span><h3>Te mostramos opciones</h3><p>Con sus diferencias reales, en palabras simples.</p></li>
            <li class="step"><span class="step-icon"><svg class="icon" aria-hidden="true"><use href="#i-doc" /></svg></span><h3>Te acompañamos</h3><p>En los documentos y el trámite hasta que quede listo.</p></li>
          </ol>
        </div>
      </section>

      <section class="section section-soft" id="preguntas" aria-labelledby="faq-title">
        <div class="container narrow">
          <header class="section-head"><p class="kicker">Preguntas frecuentes</p><h2 id="faq-title">Resolvemos tus dudas</h2></header>
          <div class="faq">
{faq}
          </div>
        </div>
      </section>

      <section class="section" aria-labelledby="rel-title">
        <div class="container">
          <header class="section-head"><p class="kicker">También te ayudamos con</p><h2 id="rel-title">Otros servicios</h2></header>
          <ul class="rel-list">
{relacionados(p["archivo"])}
          </ul>
        </div>
      </section>

      <section class="final-cta" aria-labelledby="cta-title">
        <div class="container final-inner">
          <h2 id="cta-title">{p["cta_t"]}</h2>
          <p>{p["cta_p"]}</p>
          <div class="hero-actions center">
            {wa(msg, track + "_final", "Escribir por WhatsApp")}
            <a class="btn btn-ghost btn-lg" href="tel:+573184479028" data-track="call_{track[3:]}_final"><svg class="icon" aria-hidden="true"><use href="#i-phone" /></svg> 318 447 9028</a>
          </div>
        </div>
      </section>
    </main>

{pie}  </body>
</html>
'''



GUIA = [
    ("Para todos", [
        "Formulario Único de Afiliación y Registro de Novedades al SGSSS, diligenciado y firmado (lo da la EPS o se hace en línea).",
        "Copia del documento de identidad del cotizante.",
        "Copia del documento de identidad de cada beneficiario.",
    ]),
    ("Si afilias a tu cónyuge", ["Registro civil de matrimonio."]),
    ("Si afilias a tu compañero(a) permanente", [
        "Documento que declare la unión marital: escritura pública, acta de conciliación o sentencia judicial.",
    ]),
    ("Si afilias a tus hijos", [
        "Menores de 18 años: registro civil de nacimiento.",
        "Hijos con incapacidad permanente: copia del dictamen de incapacidad emitido por la autoridad competente.",
    ]),
    ("Si te vas a trasladar de EPS", [
        "Llevar 360 días en tu EPS actual, o cumplir una de las excepciones de la norma.",
        "Que ni tú ni tus beneficiarios estén hospitalizados al momento de pedir el traslado.",
        "Hacer la solicitud en miseguridadsocial.gov.co (Sistema de Afiliación Transaccional) o ante la EPS.",
    ]),
]


def guia() -> str:
    archivo = "documentos-afiliacion.html"
    url = f"{SITIO}/{archivo}"
    bloques = "\n".join(
        f'<section class="doc-block card"><h2>{t}</h2><ul class="doc-list">'
        + "".join(f'<li><label><input type="checkbox" /> <span>{x}</span></label></li>' for x in items)
        + "</ul></section>"
        for t, items in GUIA)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITIO}/"},
        {"@type": "ListItem", "position": 2, "name": "Guía de documentos", "item": url}]}
    titulo = "Documentos para afiliarse a una EPS | Empresarial Axis"
    desc = ("Lista de documentos para afiliarte a una EPS, incluir beneficiarios (cónyuge, compañero permanente, hijos) "
            "o trasladarte de EPS. Gratis y para imprimir.")
    msg = "Hola, estoy revisando la guía de documentos y quiero que me ayuden con mi caso."
    return f'''<!doctype html>
<html lang="es-CO">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{titulo}</title>
    <meta name="description" content="{e(desc)}" />
    <meta name="robots" content="index, follow" />
    <link rel="canonical" href="{url}" />
    <meta name="theme-color" content="#073b55" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="es_CO" />
    <meta property="og:site_name" content="Empresarial Axis" />
    <meta property="og:title" content="{e(titulo)}" />
    <meta property="og:description" content="{e(desc)}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{SITIO}/assets/og-image.jpg" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:image" content="{SITIO}/assets/og-image.jpg" />
    <link rel="icon" href="favicon.ico" sizes="48x48" />
    <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png" />
    <link rel="apple-touch-icon" href="assets/apple-touch-icon.png" />
    <link rel="manifest" href="site.webmanifest" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap" media="print" onload="this.media='all'" />
    <link rel="stylesheet" href="css/styles.css" />
    <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
    <script defer src="config/site.config.js"></script>
    <script defer src="js/main.js"></script>
  </head>
  <body>
{sprite}    <a class="skip-link" href="#contenido">Saltar al contenido</a>

{header}    <main id="contenido">
      <!-- Generada con tools/paginas.py: edita el contenido allí y vuelve a generar. -->
      <section class="hero page-hero" aria-labelledby="hero-title">
        <div class="container">
          <nav class="crumbs" aria-label="Ruta"><a href="index.html">Inicio</a> <span aria-hidden="true">›</span> <span aria-current="page">Guía de documentos</span></nav>
          <p class="eyebrow"><span class="dot" aria-hidden="true"></span> Guía gratuita · Para imprimir</p>
          <h1 id="hero-title">Documentos para afiliarte <span class="accent">o cambiarte de EPS</span></h1>
          <p class="lead">Marca lo que ya tienes. Si te falta algo o no sabes cuál aplica a tu caso, escríbenos y lo revisamos contigo sin costo.</p>
          <div class="hero-actions">
            {wa(msg, "wa_pg_guia", "Revisar mi caso")}
            <button class="btn btn-ghost btn-lg" type="button" data-print><svg class="icon" aria-hidden="true"><use href="#i-doc" /></svg> Imprimir o guardar PDF</button>
          </div>
        </div>
      </section>

      <section class="section" aria-label="Lista de documentos">
        <div class="container narrow doc-grid">
{bloques}
          <p class="fine">Lista general según el Formulario Único de Afiliación (Resolución 974 de 2016) y el Decreto 780 de 2016. La EPS solo puede pedir los documentos que establece la norma. Revisa con nosotros tu caso concreto.</p>
        </div>
      </section>

      <section class="section section-soft" aria-labelledby="rel-title">
        <div class="container">
          <header class="section-head"><p class="kicker">Te ayudamos con</p><h2 id="rel-title">Nuestros servicios</h2></header>
          <ul class="rel-list">
{relacionados(archivo)}
          </ul>
        </div>
      </section>

      <section class="final-cta" aria-labelledby="cta-title">
        <div class="container final-inner">
          <h2 id="cta-title">¿Te falta algo o tienes dudas?</h2>
          <p>Escríbenos con lo que tienes y te decimos exactamente qué hace falta.</p>
          <div class="hero-actions center">{wa("Hola, quiero que me ayuden a revisar mis documentos de afiliación.", "wa_pg_guia_final", "Escribir por WhatsApp")}</div>
        </div>
      </section>
    </main>

{pie}  </body>
</html>
'''

if __name__ == "__main__":
    for p in PAGINAS:
        RAIZ.joinpath(p["archivo"]).write_text(pagina(p), encoding="utf-8", newline="\n")
        print("ok", p["archivo"])
    RAIZ.joinpath("documentos-afiliacion.html").write_text(guia(), encoding="utf-8", newline="\n")
    print("ok documentos-afiliacion.html")
