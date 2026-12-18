# VitalLink — Simulador TWR + PPG v0.0.1

Derivado directamente de MountainLink Simulator v0.0.1: conserva la rama cinemática TWR + EKF y agrega una capa fisiológica exclusivamente sintética para experimentos civiles de laboratorio. **No es un dispositivo operativo, un modelo RF validado ni una implementación de TDoA.**

## Ejecutar en Ubuntu / Debian / Lubuntu

Requiere Python 3.10 o posterior. En la carpeta `vitallink_sim`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

Abrir `http://127.0.0.1:8000/` en Firefox. Para detener el servidor: Ctrl+C. El servidor se limita a localhost deliberadamente; no incorpora autenticación. No requiere GPS, hardware ni servicios externos para la simulación. Las dependencias se descargan durante la instalación si no están disponibles localmente.

## Operación

- Tres móviles, cuatro estaciones fijas y gateway independiente. La simulación empieza automáticamente a 20×, con pasos de 5 s simulados. Cambiar velocidad, pausar, continuar o reiniciar con una semilla reproducible.
- Desactivar una o varias estaciones y observar pérdidas, degradación y crecimiento de incertidumbre. Interrumpir gateway: el estimador local sigue funcionando y la central conserva su último paquete con antigüedad explícita.
- Activar SOS simulado: el móvil transmite su estado de emergencia y la central lo indica si llega; no se implementa un protocolo de confirmación bidireccional.
- La posición real, el error y el histórico local son instrumentos de laboratorio. Los marcadores llenos representan la última posición estimada recibida en central, no el estado actual del móvil si hay pérdida de telemetría. Los círculos vacíos muestran verdad sintética. Las líneas discontinuas de radio muestran las últimas referencias recibidas, no un mapa físico de cobertura.
- Exportar CSV para analizar el error, antigüedad, NIS y batería por instante y patrulla. La gráfica y las trayectorias muestran los últimos 500 pasos; la exportación incluye todo el ensayo en memoria desde el último reinicio.

## Cartografía y movimiento

El escenario es un sector de 2,6 × 2,0 km centrado en una referencia geográfica aproximada del Paso Tromen (PN Lanín, Neuquén). Marco local este-norte, conversión equirectangular válida como aproximación local. La capa predeterminada offline muestra curvas de nivel generadas por una superficie matemática sintética. No representa un DEM real, límites oficiales ni senderos habilitados. Las posiciones de infraestructura y las rutas son hipotéticas, no emplazamientos recomendados.

El botón «Mapa OSM en línea» solicita únicamente las teselas visibles del sector a OpenStreetMap (requiere conexión). Se conserva el relieve esquemático como respaldo. Para visualizar cartografía vectorial real offline, copiar un archivo GeoJSON WGS84 a `data/cartografia.geojson` antes de cargar la página (FeatureCollection/Feature/Geometry; líneas, polígonos y puntos). El archivo no viene incluido. Mantener las atribuciones y licencias del proveedor. Esta capa no cambia automáticamente la superficie de elevación del motor: para simular pendientes y obstrucciones reales habrá que sustituir `Terrain` por un proveedor DEM. No se ha validado la capa OSM en este entorno sin acceso de red.

Las rutas ficticias se recorren con velocidades dependientes de la pendiente (función de Tobler), carga/terreno, pausas, fatiga y variabilidad seudoaleatoria. Los cambios de rumbo siguen los segmentos de los caminos simulados. No hay planificación sobre senderos reales ni un modelo biomecánico individual. No hay IMU/barómetro físicos ni simulados: el EKF usa un modelo cinemático de velocidad constante y rangos radioeléctricos sintéticos.

## Matemática

Estado `x = [e, n, ve, vn]`. F = [[I, dt I], [0, I]]. Q = sigma_a² GGᵀ con G = [[dt² I / 2], [dt I]], bajo aceleración aleatoria constante durante un paso. La posición inicial se obtiene con mínimos cuadrados no lineales a partir de al menos tres referencias no colineales, sin verdad de referencia.

Medición TWR sintética: rango oblicuo `d_i = sqrt(||p-a_i||² + (z(p)+1.6-z(a_i)-5)²) + error`. Se supone superficie conocida por el estimador. La jacobiana incorpora el gradiente de elevación. EKF con actualización de Joseph, R nominal constante; no utiliza la etiqueta real LOS/NLOS. La predicción sigue aun sin rangos. El modelo no incluye IMU ni estado de orientación. Elipse horizontal: `5.991 P_xy`, región nominal del 95 % bajo hipótesis adecuadas; no garantía de cobertura real con NLOS.

El canal simula distancia límite, obstrucción de línea de vista por relieve, ruido, sesgo positivo NLOS y pérdidas aleatorias. No se simula forma de onda, protocolo RF, TDMA, interferencia, Fresnel, difracción ni hardware. Los tiempos de ranging y telemetría son variables sintéticas, no prestaciones SX1280/SX1262. Los rangos de un ciclo se procesan como un lote simultáneo y sus latencias se registran como información diagnóstica. La telemetría utiliza una cola de entregas; el reloj de simulación discretiza la recepción. La batería es un indicador sintético, no un modelo eléctrico ni una medición de autonomía.

## Módulos

| Archivo | Responsabilidad |
|---|---|
| `config.py` | Parámetros, semilla, tiempos, hipótesis de ruido y alcance |
| `terrain.py` | Coordenadas, superficie, gradiente y obstrucción |
| `mobility.py` | Verdad de referencia y movilidad peatonal |
| `ranging.py` | Estaciones, contrato de proveedor de medición, TWR |
| `estimator.py` | Contrato de estimador, inicialización y EKF |
| `controller.py` | Contrato de política de adquisición, periodicidad base |
| `telemetry.py` | Gateway, transmisión, pérdida y cola de entrega |
| `simulation.py` | Composición de módulos, registro y métricas |
| `server.py` | FastAPI, WebSocket, API de control y exportación |
| `static/` | Interfaz HTML, CSS y JavaScript sin librerías externas |
| `tests/` | Pruebas de matemática y simulación |

`Simulation(cfg, provider, estimator, policy)` acepta implementaciones alternativas. La interfaz actual de medición es específica para rangos: para integrar TDoA se debe generalizar el tipo de observación a diferencias con pares de estaciones y covarianza conjunta, además del modelo de sincronización y del estimador. El contrato de política de adquisición contempla cuándo medir; para control óptimo se ampliará a elección de referencias y otros recursos. No se afirma compatibilidad TDoA/MPC sin trabajo adicional. El futuro estimador robusto y el futuro controlador pueden probarse individualmente frente a la referencia convencional.

## Pruebas

```bash
python -m unittest discover -s tests -v
python batch.py --minutes 60 --seed 42
```

Resultados del ensayo reproducible de una hora simulada, tres patrullas, semilla 42, parámetros predeterminados: RMSE 27,31 m, MAE 20,63 m, P95 54,10 m, corrección reciente 98,57 %, éxito TWR 47,83 %, entrega telemetría 94,19 %, latencia radio sintética media 1,39 s. Estos resultados no constituyen validación experimental del hardware. La tasa de corrección reciente cuenta estados con alguna corrección en los últimos 30 s, no una garantía de exactitud. Los errores se computan solo cuando existe estimación local. La tasa de entrega se calcula sobre paquetes enviados, incluyendo eventuales pendientes al finalizar.

## Capa fisiológica nueva

- `vitallink/physiology.py`: oscilador sintético de pulso con frecuencia dependiente de velocidad y pendiente, respuesta de primer orden (28 s), componente armónica, artefacto de movimiento y ruido. Parámetros ilustrativos, no fisiología humana calibrada.
- Se generan muestras PPG a 25 Hz en una ventana móvil de 15 s, asociadas a cada móvil ficticio. Una pérdida de contacto simulada genera muestras ausentes. No se miden señales reales.
- Se reutiliza la cola abstracta de telemetría original: la ventana se adjunta al paquete de laboratorio. No modela tamaño de paquete, fragmentación, caudal, tiempo en aire ni restricciones de LoRa. No es un diseño de transporte para hardware.
- La central aplica un periodograma Hann sobre las ventanas recibidas; selecciona el pico entre 0,65 y 3,5 Hz. La concentración de energía espectral alrededor del pico es un indicador de calidad sintético, no una probabilidad de exactitud. No se ha implementado el observador robusto del futuro TFI.
- Se visualizan el último pulso recibido, su antigüedad, calidad, forma de onda y evolución temporal. Las curvas de referencia se muestran únicamente con la capa de verdad de laboratorio habilitada. Si pasan más de 45 s sin una ventana nueva, la tarjeta la identifica como anterior y la curva de estimaciones se interrumpe. No hay clasificación médica, inferencia del estado de una persona ni umbrales clínicos.
- En el CSV, el error de pulso se calcula para las ventanas entregadas con referencia sintética en el instante de generación; las filas de estado también contienen la última estimación recibida y su edad. El estimador espectral usa una ventana histórica, por lo que incluye retardo de estimación.
- La cinemática conserva el estimador local del simulador original; la fisiología se procesa en central. No se toma una decisión definitiva sobre la distribución de procesamiento del futuro dispositivo.

Resultados ilustrativos de una hora: MAE de pulso 0,93 lpm, RMSE 1,62 lpm, 99,56 % de ventanas entregadas con estimación, 681 ventanas recibidas. Estos resultados solo describen el generador sintético y no son evidencia de desempeño con personas.

Se incluyen diez pruebas unitarias, datos del ensayo y una captura de la interfaz con datos de simulación. La navegación Chromium a localhost está bloqueada en el entorno de creación; se verifica la interfaz con una instantánea inyectada. La capa OSM en línea no se verifica. El futuro dashboard de central puede reutilizar la vista cartográfica y fisiológica, pero la integración de fuentes físicas, validación, privacidad y requisitos operativos queda fuera de este prototipo.

## Fuentes y continuidad

- Referencia geográfica: estudio de campo en el PN Lanín, tabla 1, Paso Tromen: https://pmc.ncbi.nlm.nih.gov/articles/PMC5143445/ .
- Cartografía oficial para futuras capas: https://sib.gob.ar/cartografia y https://www.argentina.gob.ar/parquesnacionales/mapa-de-los-parques-nacionales-de-argentina .
- Función de velocidad en pendiente: Tobler, 1993, descripción y límites en https://uni-tuebingen.de/en/91679 .
- Documentación de tecnología de ranging: https://www.semtech.com/products/wireless-rf/lora-connect/sx1280 . Los parámetros del simulador no se presentan como especificaciones del transceptor.
- Base cartográfica opcional: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright .

Siguiente etapa: incorporar GeoJSON oficial y DEM, calibrar los modelos de error con datos de campo, introducir sensores sintéticos si se decide, añadir TDoA como segundo proveedor y realizar comparaciones bajo condiciones equivalentes. Conservar EKF y periodicidad como referencia cinemática.
