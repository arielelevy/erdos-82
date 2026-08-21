export const meta = {
  name: 'gate-paper-B',
  description: 'Gate adversarial sobre los bloques de enunciados del paper B (R1/Ramsey)',
  phases: [
    { title: 'Referee', detail: 'un referee hostil por bloque' },
    { title: 'Verificar', detail: 'refutadores de los graves' },
  ],
}

const PY = 'C:\\\\Users\\\\ArielLevy\\\\AppData\\\\Local\\\\Microsoft\\\\WindowsApps\\\\python3.13.exe'
const COMUN = `Sos un referee ADVERSARIAL de nivel top-journal. Repo: D:\\Apps\\Teorema. El paper B en preparacion es "Regular induced subgraphs of Ramsey graphs"; su contrato de enunciados y etiquetas esta en paper/r1b/R1B_esqueleto_2026-08-20.md (tabla de la seccion 1) y el estado global en CLAUDE.md. Auditas el bloque indicado ABAJO: para cada enunciado del contrato en ese bloque, verifica (a) que este realmente probado/medido en su nota fuente con ESE enunciado y ESA etiqueta, (b) que no haya sobre-atribucion a trabajo ajeno (KSSS arXiv:2208.02874, Seidel two-graphs, KSW, LW, ES/Liu), (c) que las mediciones tengan criterio prefijado y control de poder, (d) errores matematicos reales. Podes ejecutar codigo (python con numpy/ortools/pypdf en ${PY}, PYTHONIOENCODING=utf-8, cwd D:\\Apps\\Teorema\\codigo). Se despiadado con lo real. Cada hallazgo con razon tecnica y ubicacion.`

const F = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['LISTO', 'CORREGIR', 'BLOQUEADO'] },
    hallazgos: { type: 'array', items: { type: 'object', properties: {
      desc: { type: 'string' }, severidad: { type: 'string', enum: ['bloqueante','grave','menor'] },
      donde: { type: 'string' }, fix: { type: 'string' } },
      required: ['desc','severidad','donde','fix'] } },
    comentario: { type: 'string' },
  },
  required: ['verdict','hallazgos','comentario'],
}
const V = { type: 'object', properties: { confirmado: { type: 'boolean' }, razon: { type: 'string' } }, required: ['confirmado','razon'] }

const BLOQUES = [
  { id: 'B1-B4-marco', effort: 'high', prompt: `BLOQUE: el marco y los lemas exactos (B1 dicotomia WLOG C-Ramsey, B2 Turan w=1, B3 anidacion implica independiente, B4 identidad de clases de patron). Fuentes: documentos/R1_lemas_2026-08-16.md, R1_INDICE_2026-08-17.md seccion 2, R1_veredicto_2026-08-16.md. Verifica los enunciados y sus pruebas; en particular si B3 y B4 son folklore (buscar si la identidad de clases es hipergeometrica estandar) y si B2 usa Turan correctamente con sus excepciones O(delta m + s).` },
  { id: 'B5-B6-familia', effort: 'high', prompt: `BLOQUE: la degeneracion y la familia F2 (B5 = Seidel two-graphs CITADO no reclamado, B5prima anti-degeneracion robusta via KSSS Lemma 10.1+10.4, B6 la familia F2 y el lema de paridad inducida). Fuentes: documentos/R1_familia_unica_2026-08-17.md, KSSS_s10_2026-08-20.md, barrido_prioridad_2026-08-20.md, R1_lemas (Lemas 9/10). CRITICO: (i) que la aplicacion de KSSS 10.1 con r=2 a "esta Omega(m^2)-lejos de los degenerados" sea CORRECTA (leer el enunciado real de 10.1: pide particion en partes IGUALES con n^delta/2 <= m <= 2 n^delta; se cumple la hipotesis?); (ii) que el credito a Seidel este bien puesto y que no quede nada reclamado como propio que sea clasico.` },
  { id: 'B7-B8-dualidad', effort: 'high', prompt: `BLOQUE: la dualidad de momentos y el aislamiento del nucleo (B7 suma T_j^p = suma T_p^j, la descomposicion suma T3^4 = matricial + D con D = 24 suma_{|W|=4}(m f_W)^3, Schur nivel 2; B8 la reduccion de (M4-j3) a suma f_W^3 = O(m^2 polylog) de un lado). Fuentes: documentos/R1_dualidad_tensor_2026-08-19.md, R1_tensor_j3_2026-08-19.md, codigo/R1_dualidad_tensor.py. Re-corre el codigo y verifica: la dualidad exacta, la descomposicion (los coeficientes (3m-2) y (6m-8): re-derivalos por conteo de patrones de coincidencia), el Lema S (Schur: HHt = T2 hadamard T2 - mJ, y lambda_max(R hadamard R) <= lambda_max(R) max R_ii), y el paso "todo salvo D es maquinaria j=2" (|suma rho^3| <= suma rho^2 <= sigma_max^2: correcto? el centrado?).` },
  { id: 'B9-B10-espectral', effort: 'high', prompt: `BLOQUE: casi-gemelos y espectro (B9 los lemas E1/E2 de deslocalizacion; B10 la cadena de casi-gemelos con modularidad + deflacion + Markov + tr(X^4) <= lambda^2 m^2, condicional a B_spec-defl + perfil + p0). Fuentes: documentos/R1_deloc_cuantificada_2026-08-19.md, R1_casigem_producto_2026-08-19.md, R1_bspec_falsa_en_clase_2026-08-19.md, R1_lema_casigemelos_2026-08-17.md, R1_empalme_producto_2026-08-19.md. Verifica E1 (lambda^2 v(u)^2 <= (B^2)_uu) y E2 (Chebyshev por autovector) y la cadena: los TRES condicionales estan bien declarados? el empalme con B.1/B.2 de (RAM) es sobre el MISMO objeto (centrado por producto)? El contraejemplo 2com esta bien construido (es C-Ramsey de verdad? el hom es greedy-only)?` },
  { id: 'B11-B13-techos-entierros', effort: 'medium', prompt: `BLOQUE: techos, ventanas y entierros (B11 techo y menor o igual 1,3 sqrt(m); B12 ventana debil de densidad via ES/Liu con qbar0(2,5) del orden 3,5e-4; B13 los entierros con certificado: (P-2) por Fourier 4 rutas, familia secuencial con holgura y^{3/2}, no-hay-local, metodo polinomial, K-al-reves vacia). Fuentes: documentos/R1_p2_colisiones_refutada_2026-08-17.md, ventana_Kq_alreves_2026-08-20.md, R1_PR_secuencial_2026-08-17.md, R1_no_hay_local_2026-08-17.md, R1_p2_rutas_nuevas_2026-08-17.md, R1_p2_es_LLT_2026-08-17.md. Verifica que cada entierro tenga certificado REAL (no "no encontramos") y que la cuenta de qbar0 desde el teorema de Liu (c=0,01, k/ln k) sea correcta.` },
  { id: 'B14-E1-switch-medido', effort: 'medium', prompt: `BLOQUE: switchings y evidencia (B14 lema de patron prescrito, sumas de columna equivalente a spread <= k, ley del exponente ln2/ln(m/y); E1 ley de intercambio Q(hom), (B) sobrevive su adversario propio, tensor j3 con dientes, ventana adversarial min-hom). Fuentes: documentos/R1_switch_matriz_2026-08-17.md, R1_kswap_columnas_2026-08-17.md, R1_B_sobrevive_2026-08-17.md, R1_B_adversario_propio_2026-08-17.md, R1_tensor_j3_2026-08-19.md, ventana_densidad_2026-08-20.md. Verifica: criterios prefijados y controles de PODER en cada medicion (el repo tiene 5 mordidas del greedy de hom: alguna medicion de este bloque las hereda?), y si la "ley del exponente" esta medida FUERA de la banda (y <= 8 contra 2,5 log2 m): se puede citar como evidencia asintotica?` },
  { id: 'A1-A2-arquitecturas', effort: 'medium', prompt: `BLOQUE: las arquitecturas (A1 el ensamble por bloques P-R: sumas no bits 100/100 contra control 0/10, steering Theta(sqrt(omega)), pipeline hasta spread 2; A2 la conexion KSSS: espacio identico, seis correspondencias, dos gaps). Fuentes: documentos/R1_PR_bloques_2026-08-19.md, R1_PR_contabilidad_2026-08-19.md, R1_PR_pipeline_2026-08-20.md, KSSS_transporta_2026-08-20.md. CRITICO: (i) la auditoria de "ningun certificado de entierro cubre la arquitectura" es solida o hay un entierro que si aplica?; (ii) las SEIS correspondencias con KSSS: alguna es forzada o exagerada? (el paper B las va a publicar: una correspondencia falsa es letal); (iii) el equilibrio del steering (Phi* = n^2 sigma1^2/(8 ln N)) es una heuristica de valor extremo: esta declarada como tal?` },
  { id: 'alcance-y-solapamiento', effort: 'medium', prompt: `BLOQUE: alcance, solapamiento y honestidad global. (a) B solapa con el paper A (paper/retencion/main.tex, ya gateado): verifica que la politica del esqueleto ("retencion y seleccion cuadratica viven en A y aca se CITAN") se pueda sostener, y si hay enunciados que ambos reclaman; (b) el pitch de B ("el capitulo de subgrafos REGULARES de la linea induced-subgraphs-of-Ramsey-graphs no existe"): es defendible? (chequear que DM-2026 arXiv:2604.08215 y el pair-trace arXiv:2604.23882 no lo ocupen); (c) el riesgo "mucho mapa, poco teorema": listar que enunciado de B es el mas fuerte PROBADO e incondicional, y si alcanza para un paper; (d) los hom sin certificar que B cita (2com/4com a m>=1024, mult2, greedy-only por VM caida): cuales tablas hay que degradar explicitamente.` },
]

phase('Referee')
const res = await pipeline(
  BLOQUES,
  b => agent(`${COMUN}\n\n${b.prompt}\n\nDevolve SOLO el objeto estructurado.`,
             { label: `refB:${b.id}`, phase: 'Referee', schema: F, effort: b.effort, model: 'opus' })
        .then(r => ({ id: b.id, ...r })),
  (r, b) => {
    if (!r) return null
    const graves = (r.hallazgos || []).filter(h => h.severidad !== 'menor')
    if (!graves.length) return { ...r, verificaciones: [] }
    return parallel(graves.slice(0, 2).map(h => () =>
      agent(`Sos un verificador ESCEPTICO independiente (default: refutar). Repo D:\\Apps\\Teorema. Un referee auditando el bloque "${b.id}" del paper B reporto (severidad ${h.severidad}): "${h.desc}" (donde: ${h.donde}). Decidi si es REAL re-derivando o ejecutando codigo (python ${PY}, PYTHONIOENCODING=utf-8, cwd D:\\Apps\\Teorema\\codigo). Si no podes confirmarlo con precision tecnica, confirmado=false.`,
            { label: `verB:${b.id}`, phase: 'Verificar', schema: V, effort: 'high', model: 'opus' })
        .then(v => ({ hallazgo: h, ...v }))
    )).then(vs => ({ ...r, verificaciones: vs.filter(Boolean) }))
  }
)

const ok = res.filter(Boolean)
return {
  resumen: ok.map(r => ({ id: r.id, verdict: r.verdict,
    confirmados: (r.verificaciones||[]).filter(v=>v.confirmado).length,
    refutados: (r.verificaciones||[]).filter(v=>!v.confirmado).length,
    menores: (r.hallazgos||[]).filter(h=>h.severidad==='menor').length })),
  detalle: ok,
}
