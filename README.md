# Empresarial Axis — Página web de ventas

Landing de una sola página para **conseguir clientes por WhatsApp** que buscan asesoría en EPS, medicina prepagada, planes complementarios y ARL.

Es HTML, CSS y JavaScript puros: no hay nada que instalar ni compilar. Se publica gratis en Netlify, Vercel, Cloudflare Pages o GitHub Pages.

---

## 🎯 Cómo convierte visitas en clientes

| Elemento | Qué hace |
| --- | --- |
| **Héroe** | Promesa clara (“Tu afiliación a EPS, ARL y medicina prepagada. Sin enredos.”), botón de WhatsApp y una conversación de ejemplo que muestra cómo es la atención |
| **Quiz “Encuentra tu opción”** | 3 preguntas (para quién, qué busca, nombre y ciudad). Abre WhatsApp con el caso ya escrito, así el asesor responde directo |
| **¿Te suena familiar?** | Nombra los problemas del cliente (citas demoradas, letra pequeña, trámites) |
| **Servicios** | 6 tarjetas; cada una abre WhatsApp con un mensaje distinto, así se sabe qué le interesa a cada cliente |
| **Comparativo EPS vs. complementario vs. prepagada** | Contenido útil que genera confianza y posiciona en Google |
| **3 pasos + Por qué nosotros** | Quita miedo al proceso |
| **Preguntas frecuentes** | Responde objeciones (costo, preexistencias, traslados, ARL) |
| **Formulario** | Nombre, ciudad, servicio y detalle → WhatsApp con el mensaje listo |
| **Botón flotante (computador) y barra fija (celular)** | WhatsApp y Llamar siempre a un toque |

Todos los botones de WhatsApp (16) llevan un mensaje distinto. Cuando escriba un cliente, el mensaje te dice desde qué parte de la página llegó.

---

## 📄 Páginas por servicio

Además de la portada, el sitio tiene páginas propias para Google y para pauta:

| Página | Para quién busca… |
| --- | --- |
| `medicina-prepagada.html` | medicina prepagada, planes para familias |
| `planes-complementarios.html` | mejorar su EPS con un plan complementario |
| `afiliacion-eps.html` | afiliarse a una EPS (empleado, independiente, beneficiarios) |
| `traslado-eps.html` | cómo cambiarse de EPS (360 días, excepciones, trámite) |
| `arl-independientes.html` | ARL como contratista: obligatoriedad, 40 %, tarifas por riesgo |
| `salud-para-empresas.html` | ARL y salud para empresas y pymes |
| `documentos-afiliacion.html` | guía gratis para marcar e imprimir (anzuelo para escribir por WhatsApp) |

Estas páginas **se generan** con `tools/paginas.py`: toma el encabezado, el pie y los botones de `index.html`, y el contenido de cada servicio está escrito dentro del script. Para cambiar un texto de esas páginas, edítalo en el script y vuelve a generar:

```bash
python tools/paginas.py .
```

Si cambias el teléfono, el menú o el pie en `index.html`, vuelve a correr el comando para que las páginas internas queden iguales.

En cada página aparece la asesora, **Nini Johanna Hernández Chacón** (10 años de experiencia). Sin foto por ahora: se muestran sus iniciales.

---

## ✏️ Cómo editar

| Quiero cambiar… | Dónde |
| --- | --- |
| Número de WhatsApp, mensaje por defecto, teléfono | `config/site.config.js` **y** busca `3184479028` en `index.html` (Ctrl+F → reemplazar todo) |
| Horario | `config/site.config.js` → `schedule` (aviso automático “Estamos atendiendo ahora” / “te respondemos mañana…”) **y** los textos de horario en `index.html` |
| Entidades | `index.html`, sección `ENTIDADES` |
| Asesora | `index.html` (bloque `asesora`) y `tools/paginas.py` (línea «Te atiende…») |
| Textos, servicios, preguntas frecuentes | `index.html` (cada sección está marcada con un comentario `<!-- ===== -->`) |
| Colores | `css/styles.css`, al inicio (`--navy-900`, `--wa`, etc.) |
| **Salario mínimo de la calculadora (cada enero)** | `config/site.config.js` → `salarioMinimo` (valor y año), y el texto bajo la calculadora en `index.html` |
| Google Analytics / Pixel de Meta | `config/site.config.js` → `analytics.ga4Id` y `analytics.metaPixelId` |
| Correo y datos del responsable de datos | `index.html` y `politica-de-privacidad.html` |

> Si cambias una **pregunta frecuente** en `index.html`, cámbiala también en el bloque `FAQPage` del `<head>`, para que Google muestre la misma respuesta.

### Activar testimonios

En `index.html` busca `TESTIMONIOS`. La sección está comentada para que no aparezcan textos de ejemplo. Pon testimonios **reales y autorizados**, borra las marcas de comentario (`<!--` y `-->`) y duplica el bloque `<figure>` por cada testimonio.

---

## 📊 Medir resultados

1. Crea una propiedad de **Google Analytics 4** y pega el ID (`G-XXXXXXX`) en `config/site.config.js`.
2. Si haces publicidad en Facebook o Instagram, pega el ID del **Pixel de Meta**.
3. Eventos que ya se envían:
   - `generate_lead` (GA4) / `Contact` (Meta): cada clic en WhatsApp. El parámetro `source` dice cuál botón fue (`wa_hero`, `wa_quiz`, `wa_srv_prepagada`…).
   - `click_to_call`: clics en “Llamar”.
4. En GA4 marca `generate_lead` como **evento clave** (conversión).

---

## 🚀 Publicar

### Netlify (recomendado, gratis)
1. Entra a [app.netlify.com/drop](https://app.netlify.com/drop) y arrastra la carpeta del proyecto.
2. En *Domain management* conecta el dominio (`empresarialaxis.com`).
3. Netlify activa HTTPS automáticamente. La página `404.html` se usa sola.

### Otras opciones
- **Vercel / Cloudflare Pages:** importa el repositorio. Framework: *Other*. Build command: vacío. Carpeta de salida: `.` (raíz).
- **GitHub Pages:** Settings → Pages → rama `main`, carpeta `/ (root)`.

### Si el dominio no es `empresarialaxis.com`
Reemplaza `https://empresarialaxis.com` en `index.html`, `politica-de-privacidad.html`, `sitemap.xml`, `robots.txt` y en la variable `SITIO` de `tools/paginas.py` (luego vuelve a generar las páginas).

### Después de publicar
1. Registra el sitio en [Google Search Console](https://search.google.com/search-console) y envía `sitemap.xml`.
2. Crea o actualiza el **Perfil de Empresa en Google** (Google Maps) con el enlace a la página. Es la fuente número uno de clientes locales.
3. Prueba cómo se ve al compartir el enlace con el [depurador de Facebook](https://developers.facebook.com/tools/debug/).
4. Mide velocidad y calidad con [PageSpeed Insights](https://pagespeed.web.dev/).

Para verla en tu computador basta con abrir `index.html` con doble clic.

---

## 📁 Estructura

```text
index.html                    Página principal (todo el contenido)
politica-de-privacidad.html   Política de tratamiento de datos (Ley 1581 de 2012)
404.html                      Página de error
config/site.config.js         WhatsApp, teléfono y analítica
css/styles.css                Estilos (paleta del logo, responsive)
js/main.js                    Quiz, formulario, menú, enlaces de WhatsApp y medición
assets/                       Logo, símbolo, favicons e imagen para compartir (og-image.jpg)
favicon.ico, site.webmanifest, sitemap.xml, robots.txt
```

---

## ✅ Pendientes del cliente

**Ya definido:** asesoría sin costo para el cliente · NIT 53092222 · horario L-V 7:00 a. m.–5:00 p. m. y sábados 7:00 a. m.–12:00 m. · entidades: Colmédica, MedPlus, Sanitas, Salud Total, Nueva EPS y Famisanar · correo actual `Saludtotal390@gmail.com` · +500 clientes asesorados (confirmado).

- [ ] Comprar el dominio `empresarialaxis.com` (libre al 22-dic-2026) y conectarlo.
- [ ] (Opcional) correo propio con el dominio, p. ej. `contacto@empresarialaxis.com`.
- [ ] Enlaces de Instagram, Facebook y TikTok, si existen.
- [ ] IDs de Google Analytics y Pixel de Meta.

---

**Aviso legal:** la información del sitio es orientativa; coberturas, condiciones y precios dependen de cada entidad.
