/**
 * Datos de contacto y medición de Empresarial Axis.
 *
 * Los textos de la página viven en index.html (así Google los lee sin JavaScript).
 * Aquí solo va lo que se reutiliza en muchos botones: WhatsApp, teléfono y analítica.
 * Si cambias el número, cámbialo también en index.html (búscalo con Ctrl+F) para que
 * Google y quien navega sin JavaScript vean el mismo dato.
 */
window.SITE_CONFIG = {
  contact: {
    /** Número de WhatsApp con indicativo de país, sin + ni espacios. */
    whatsappNumber: "573184479028",
    /** Mensaje por defecto de los botones de WhatsApp. */
    whatsappDefaultMessage: "Hola, quiero asesoría en salud con Empresarial Axis.",
    phoneLink: "tel:+573184479028",
  },
  /** Horario de atención (hora de Colombia). Días: 0 = domingo … 6 = sábado. */
  schedule: [
    { days: [1, 2, 3, 4, 5], open: "07:00", close: "17:00" },
    { days: [6], open: "07:00", close: "12:00" },
  ],
  /** Calculadora de aportes. Actualiza el valor y el año cuando salga el decreto del nuevo salario mínimo. */
  salarioMinimo: { anio: 2026, valor: 1750905 },
  analytics: {
    /** ID de Google Analytics 4 (ej. "G-XXXXXXX"). Vacío = desactivado. */
    ga4Id: "",
    /** ID del Pixel de Meta (Facebook/Instagram Ads). Vacío = desactivado. */
    metaPixelId: "",
  },
};
