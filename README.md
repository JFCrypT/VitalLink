# VitalLink

Sistema wearable de posicionamiento y monitorización fisiológica para la seguridad del personal en ambientes geográficos remotos.

## Descripción

VitalLink es un proyecto de investigación y desarrollo en Ingeniería Electrónica que integra sistemas embebidos, optoelectrónica, comunicaciones inalámbricas, radionavegación, procesamiento digital de señales y sistemas de control.

El proyecto está inicialmente orientado al Ejército Argentino, con el objetivo de contribuir a la seguridad del personal durante actividades de instrucción no hostiles, ascensiones, andinismo, marchas y salidas al terreno, principalmente en ambientes de montaña, sin excluir otros ambientes geográficos a campo abierto.

El desarrollo comprende dos líneas de investigación complementarias:

- Posicionamiento y estimación de estados cinemáticos.
- Monitorización y estimación de estados fisiológicos.

Ambas líneas se desarrollan incrementalmente durante Ingeniería Electrónica y se profundizan matemáticamente en la Especialización en Sistemas de Control.

## Contexto académico

**Facultad de Ingeniería del Ejército (FIE)**

### Ingeniería Electrónica

Orientación: Sistemas de Control.

Título tentativo de tesis:

> Diseño e Implementación de un Sistema Wearable de Monitorización Fisiológica y Posicionamiento Terrestre mediante LoRa.

El trabajo comprende el diseño, implementación, integración y validación experimental de una plataforma wearable que incorpora posicionamiento terrestre, instrumentación optoelectrónica, comunicaciones inalámbricas, estimación de estados cinemáticos y fisiológicos, y una central de supervisión.

El aporte principal es tecnológico y experimental, con una componente matemática basada en la modelización dinámica, la observabilidad y la estimación de estados.

### Especialización en Sistemas de Control

Título tentativo del Trabajo Final Integrador (TFI):

> Diseño y Análisis de Estimadores No Lineales Robustos y Adaptativos para la Reconstrucción de Estados Cinemáticos y Fisiológicos con Mediciones Inciertas e Intermitentes.

El trabajo comprende la investigación matemática de sistemas dinámicos no lineales, observabilidad variable, estimación estocástica, observadores robustos y adaptativos, estabilidad y convergencia del error.

El aporte principal es matemático y experimental, tomando como referencia los modelos, estimadores convencionales y resultados experimentales obtenidos durante Ingeniería Electrónica.

## Objetivo general

Diseñar, implementar y validar experimentalmente un sistema wearable de posicionamiento terrestre y monitorización fisiológica, basado en comunicaciones inalámbricas, instrumentación optoelectrónica y técnicas de estimación de estados cinemáticos y fisiológicos.

## Objetivos específicos

- Estudiar y comparar técnicas de posicionamiento terrestre TWR y TDoA.
- Desarrollar una plataforma microcontrolada de adquisición y comunicaciones.
- Diseñar y caracterizar un sensor fotopletismográfico discreto.
- Comparar sensores fotopletismográficos discretos e integrados.
- Modelar sistemas cinemáticos y fisiológicos mediante ecuaciones diferenciales y espacio de estados.
- Analizar la observabilidad de los modelos dinámicos.
- Implementar estimadores convencionales mediante filtrado de Kalman.
- Evaluar experimentalmente las alternativas tecnológicas.
- Desarrollar una central de supervisión con interfaz cartográfica.
- Investigar técnicas de estimación no lineal robusta y adaptativa.
- Analizar la estabilidad y convergencia de los estimadores propuestos.

## Líneas de investigación

### Línea cinemática

- Two-Way Ranging (TWR).
- Time Difference of Arrival (TDoA).
- Trilateración.
- Geometría circular e hiperbólica.
- Radionavegación terrestre.
- Cinemática y sistemas de referencia.
- Orientación y cuaterniones.
- Navegación inercial e integrada.
- Modelado mediante espacio de estados.
- Observabilidad.
- Filtrado de Kalman extendido (EKF).
- Propagación de errores e incertidumbre.
- Estimación no lineal robusta y adaptativa.
- Estabilidad y convergencia de observadores.

### Línea fisiológica

- Fotopletismografía (PPG).
- Instrumentación optoelectrónica.
- Emisión y detección óptica.
- Amplificación de transimpedancia.
- Acondicionamiento analógico.
- Adquisición y procesamiento digital de señales.
- Estimación de frecuencia pulsátil.
- Modelado dinámico no lineal.
- Modelado mediante espacio de estados.
- Observabilidad.
- Filtrado de Kalman extendido (EKF).
- Ruido y artefactos de movimiento.
- Estimación no lineal robusta y adaptativa.
- Estabilidad y convergencia de observadores.

La frecuencia del pulso constituye la única variable fisiológica obligatoria del proyecto.

## Trayectoria académica

El proyecto se desarrolla incrementalmente mediante la integración de las asignaturas de Ingeniería Electrónica, la Práctica Profesional Supervisada y el Trabajo Final Integrador de Especialización en Sistemas de Control.

| Instancia académica | Línea cinemática | Línea fisiológica | Aporte y entregable |
|---|---|---|---|
| Simulación inicial | Simulación de movilidad, TWR, EKF, trayectorias e incertidumbre. | Generación de señales PPG sintéticas, artefactos de movimiento y estimación espectral del pulso. | Simulador integrado y dashboard base. |
| Técnicas Digitales II | Arquitectura microcontrolada, memorias, programación, interrupciones, timers, GPIO, SPI, UART, ADC, watchdog y adquisición de mediciones. | Adquisición digital de señales PPG, interfaces ADC e I2C, muestreo, almacenamiento y firmware. | Plataforma microcontrolada modular de adquisición y comunicaciones. |
| Optoelectrónica | — | Diseño de sensor PPG discreto, emisión y detección óptica, transimpedancia, acondicionamiento y filtrado. Comparación con sensores integrados. | Banco optoelectrónico y caracterización experimental de sensores. |
| Control Avanzado I | Modelización físico-matemática del movimiento, ecuaciones diferenciales, variables de estado, geometrías circular e hiperbólica y modelos temporales. | Modelización dinámica de señales PPG mediante ecuaciones diferenciales y variables de estado de fase, frecuencia, amplitud y nivel basal. | Modelos matemáticos cinemáticos y fisiológicos y sus simulaciones. |
| Control Avanzado II | Espacio de estados, discretización, linealización mediante jacobianos, observabilidad, estabilidad y observadores convencionales. | Espacio de estados, discretización, linealización, observabilidad, estabilidad y observadores fisiológicos convencionales. | Diseño y simulación de observadores de referencia, con análisis del error. |
| Navegación y Guiado | Sensores de navegación, sistemas de referencia, orientación, cuaterniones, ecuaciones cinemáticas, propagación de errores, navegación inercial e integrada y EKF. Comparación de TWR y TDoA. | Estudio del movimiento como fuente de artefactos, señales auxiliares inerciales y estimación fisiológica mediante EKF. | Algoritmos de navegación y estimación fisiológica con evaluación comparativa. |
| Práctica Profesional Supervisada (PPS) | Evaluación experimental comparativa de TWR y TDoA, considerando precisión, robustez, disponibilidad, latencia y viabilidad. | Evaluación experimental de sensores PPG, calidad de señal y precisión de los estimadores frente a referencias independientes. | Informe experimental, datasets y selección fundamentada de alternativas tecnológicas. |
| Proyecto de Promoción y Síntesis | Integración de posicionamiento, comunicaciones, modelización cinemática, EKF y visualización cartográfica. | Integración del sensor PPG, electrónica de adquisición, procesamiento de señales, modelización fisiológica y EKF. | Prototipo integrado, central de supervisión, tesis de Ingeniería Electrónica y defensa. |
| TFI de Especialización en Sistemas de Control | Observabilidad variable e intermitente, estimación cinemática no lineal robusta y adaptativa, estabilidad y convergencia del error. | Observabilidad, estimación fisiológica no lineal robusta y adaptativa frente a ruido, artefactos y mediciones intermitentes, estabilidad y convergencia. | Investigación matemática, desarrollo de estimadores avanzados y validación frente a los EKF de referencia. |

## Diferenciación académica

| Aspecto | Ingeniería Electrónica | Especialización en Sistemas de Control |
|---|---|---|
| Disciplina principal | Comunicaciones, radionavegación e instrumentación electrónica | Sistemas de Control |
| Línea cinemática | Modelización y estimación convencional | Estimación no lineal robusta y adaptativa |
| Línea fisiológica | Instrumentación, modelización y estimación convencional | Estimación no lineal robusta y adaptativa |
| Hardware | Diseño e implementación | Reutilización de la plataforma experimental |
| Modelos dinámicos | Desarrollo y caracterización | Profundización matemática |
| Observabilidad | Análisis de los modelos | Análisis bajo mediciones inciertas e intermitentes |
| Estimadores | Implementación de métodos convencionales | Diseño y análisis de estimadores avanzados |
| Estabilidad | Análisis de observadores convencionales | Análisis avanzado de estabilidad y convergencia |
| Aporte principal | Tecnológico y experimental | Matemático y experimental |

## Arquitectura conceptual

VitalLink comprende los siguientes componentes:

- Dispositivo wearable.
- Instrumentación optoelectrónica.
- Sistema microcontrolado de adquisición.
- Fuentes de mediciones de posicionamiento.
- Comunicaciones inalámbricas experimentales.
- Procesamiento y estimación de estados cinemáticos.
- Procesamiento y estimación de estados fisiológicos.
- Central de supervisión.
- Almacenamiento y análisis de datos.

Las líneas cinemática y fisiológica se desarrollan mediante una arquitectura modular, permitiendo la evaluación independiente de los modelos, sensores, algoritmos y fuentes de información.

Ambas líneas convergen en una única central de supervisión.

## Posicionamiento y navegación

Se estudiarán dos métodos de posicionamiento terrestre:

- Two-Way Ranging (TWR).
- Time Difference of Arrival (TDoA).

Ambas alternativas serán modeladas matemáticamente y evaluadas mediante simulaciones y ensayos experimentales autorizados.

La selección del método definitivo estará fundamentada en los resultados de precisión, robustez, disponibilidad, latencia y viabilidad obtenidos durante su evaluación.

La arquitectura seleccionada proporcionará el modelo cinemático de referencia para los desarrollos de estimación avanzada de la Especialización en Sistemas de Control.

## Instrumentación optoelectrónica

Se estudiarán dos alternativas de instrumentación fotopletismográfica.

### Sensor discreto

- LED de emisión óptica.
- Fotodiodo PIN.
- Amplificador de transimpedancia.
- Acondicionamiento analógico.
- Filtrado.
- Conversión analógica-digital.

### Sensor integrado

- MAX30101.
- MAX30102.

Ambas implementaciones serán comparadas experimentalmente considerando calidad de señal, ruido, repetibilidad, disponibilidad y precisión de la estimación de frecuencia pulsátil.

La selección definitiva estará fundamentada en los resultados experimentales.

## Modelado y estimación de estados

### Modelo cinemático

Representación inicial del estado:

$$
\mathbf{x}_c =
\begin{bmatrix}
p_x & p_y & v_x & v_y
\end{bmatrix}^{T}
$$

Donde las variables representan posición y velocidad en un sistema de referencia local.

### Modelo fisiológico

Representación inicial del estado:

$$
\mathbf{x}_f =
\begin{bmatrix}
\phi & \omega & A & b
\end{bmatrix}^{T}
$$

Donde:

- $\phi$: fase de la señal pulsátil.
- $\omega$: frecuencia angular pulsátil.
- $A$: amplitud de la señal.
- $b$: nivel basal.

La frecuencia del pulso se obtendrá mediante:

$$
FP = \frac{60\omega}{2\pi}
$$

Ambos modelos constituirán una referencia inicial, sujeta a caracterización y revisión experimental.

### Estimación convencional — Ingeniería Electrónica

- Modelado mediante espacio de estados.
- Discretización de sistemas dinámicos.
- Linealización de modelos no lineales.
- Análisis de observabilidad.
- Filtrado de Kalman.
- Filtrado de Kalman extendido (EKF).
- Evaluación de incertidumbre y error de estimación.

### Estimación avanzada — Especialización en Sistemas de Control

- Estimación no lineal y estocástica.
- Observabilidad variable e intermitente.
- Observadores robustos.
- Observadores adaptativos.
- Caracterización de perturbaciones.
- Tratamiento de mediciones inciertas y valores atípicos.
- Adaptación de covarianzas.
- Análisis de estabilidad mediante Lyapunov.
- Análisis de convergencia del error.
- Comparación experimental con estimadores convencionales.

La investigación avanzada abarcará tanto el modelo cinemático como el fisiológico.

## Central de supervisión

El dashboard desarrollado para el simulador constituye la base visual y funcional permanente del software de la central VitalLink.

La misma interfaz evolucionará durante todo el trayecto académico, incorporando progresivamente fuentes de información, instrumentación experimental y nuevos algoritmos de estimación.

Se contemplan tres perfiles de funcionamiento:

- Simulación.
- Reproducción de registros experimentales.
- Adquisición experimental de datos reales.

### Funcionalidades

- Visualización cartográfica.
- Posición y trayectoria estimadas.
- Visualización de incertidumbre.
- Frecuencia pulsátil individual.
- Señales fotopletismográficas.
- Calidad y disponibilidad de las mediciones.
- Estado de comunicaciones.
- Registro y análisis de datos.
- Visualización de métricas experimentales.

![VitalLink Dashboard](data/dashboard.png)

## Cartografía

VitalLink contempla la incorporación de cartografía OpenStreetMap (OSM), almacenamiento offline y modelos digitales de elevación (DEM).

El catálogo cartográfico comprende los siguientes sectores geográficos:

1. **Parques nacionales de la República Argentina:** totalidad de los parques nacionales incluidos en el catálogo oficial vigente.
2. **Campos de instrucción del Ejército Argentino:** campos autorizados y áreas de instrucción habilitadas.
3. **Campo de Instrucción Baterías:** Armada Argentina.
4. **Islas Malvinas:** totalidad del archipiélago.
5. **Sector Antártico Argentino:** cartografía del territorio antártico argentino.

Cada sector contará con paquetes cartográficos independientes, almacenados localmente y seleccionables desde el dashboard de la central.

El escenario inicial de simulación corresponde a una representación sintética de un sector del Parque Nacional Lanín, provincia del Neuquén.

La disponibilidad cartográfica no implica cobertura radioeléctrica, autorización de acceso ni validación experimental en dichos sectores.

## Tecnologías

| Área | Tecnologías |
|---|---|
| Simulación y estimación | Python, NumPy, SciPy |
| Modelado matemático | GNU Octave, SymPy |
| Firmware | C/C++ |
| Desarrollo embebido | PlatformIO |
| Microcontroladores | ESP32, candidato inicial |
| Optoelectrónica discreta | LED, fotodiodo BPW34, amplificador OPA381 |
| Optoelectrónica integrada | MAX30101, MAX30102 |
| Comunicaciones | LoRa, tecnología candidata |
| Backend | FastAPI, WebSockets |
| Frontend | HTML, CSS, JavaScript |
| Cartografía | OpenStreetMap, Leaflet, MBTiles |
| Geoprocesamiento | QGIS |
| Almacenamiento | CSV, SQLite |
| Versionado | Git, GitHub |
| Validación de software | Pruebas automatizadas |

Los componentes de hardware y las tecnologías candidatas están sujetos a evaluación experimental y selección definitiva.

## Roadmap

| Versión | Instancia académica | Entregable | Estado |
|---|---|---|---|
| v0.0.1 | Simulación inicial | TWR + EKF + PPG sintética + dashboard | Completada |
| v0.1 | Técnicas Digitales II y Optoelectrónica | Hardware experimental, firmware y adquisición | Pendiente |
| v0.2 | Control Avanzado I | Modelos dinámicos cinemáticos y fisiológicos | Pendiente |
| v0.3 | Control Avanzado II | Observabilidad, discretización y observadores convencionales | Pendiente |
| v0.4-TWR | Navegación y Guiado | Modelo de navegación TWR y estimación fisiológica | Pendiente |
| v0.4-TDoA | Navegación y Guiado | Modelo de navegación TDoA y estimación fisiológica | Pendiente |
| v0.5 | Práctica Profesional Supervisada | Validación experimental comparativa y selección tecnológica | Pendiente |
| v1.0 | Proyecto de Promoción y Síntesis | Sistema integrado y tesis de Ingeniería Electrónica | Pendiente |
| v2.0 | TFI de Especialización en Sistemas de Control | Estimación avanzada de estados cinemáticos y fisiológicos | Pendiente |

## Estado actual

**Versión: v0.0.1**

La versión inicial corresponde al simulador integrado de las líneas cinemática y fisiológica.

### Funcionalidades implementadas

- Simulación de movilidad terrestre.
- Generación de mediciones sintéticas TWR.
- Estimación cinemática mediante EKF.
- Generación de señales PPG sintéticas.
- Estimación espectral de frecuencia pulsátil.
- Simulación de artefactos de movimiento.
- Simulación de pérdidas de contacto óptico.
- Simulación abstracta de comunicaciones.
- Visualización cartográfica esquemática.
- Visualización de trayectorias e incertidumbre.
- Gráficos de frecuencia pulsátil y señales PPG.
- Exportación de resultados en CSV.
- Pruebas unitarias automatizadas.

### Resultados de simulación

Ensayo reproducible de 60 minutos simulados, con semilla 42.

| Métrica | Resultado |
|---|---:|
| RMSE horizontal | 27,31 m |
| MAE horizontal | 20,63 m |
| Percentil 95 del error horizontal | 54,10 m |
| Corrección reciente | 98,57 % |
| Entrega de telemetría sintética | 94,19 % |
| MAE de frecuencia pulsátil | 0,93 lpm |
| RMSE de frecuencia pulsátil | 1,62 lpm |
| Ventanas PPG recibidas con estimación válida | 99,56 % |
| Pruebas unitarias aprobadas | 10/10 |

Los resultados corresponden exclusivamente a condiciones sintéticas de simulación.

## Estructura actual del repositorio

```text
VitalLink/
├── vitallink/
│   ├── __init__.py
│   ├── config.py
│   ├── controller.py
│   ├── estimator.py
│   ├── mobility.py
│   ├── physiology.py
│   ├── ranging.py
│   ├── server.py
│   ├── simulation.py
│   ├── telemetry.py
│   └── terrain.py
├── static/
│   ├── index.html
│   ├── app.js
│   └── style.css
├── tests/
│   ├── test_physiology.py
│   └── test_simulation.py
├── data/
├── .gitignore
├── batch.py
├── requirements.txt
├── run.py
└── README.md
```

La estructura del repositorio evolucionará incrementalmente con la incorporación de hardware, firmware, modelos matemáticos, algoritmos de estimación y resultados experimentales.

## Instalación

Requiere Python 3.10 o posterior.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ejecución

```bash
source .venv/bin/activate
python run.py
```

Acceder desde el navegador a:

http://127.0.0.1:8000

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Simulación reproducible

```bash
python batch.py --minutes 60 --seed 42
```

Para exportar los resultados:

```bash
python batch.py --minutes 60 --seed 42 --csv data/ensayo_60min.csv
```

## Alcance y limitaciones

VitalLink es una plataforma académica experimental orientada a la investigación, el desarrollo tecnológico y la validación de modelos y algoritmos.

Los resultados obtenidos mediante simulación no constituyen una validación de prestaciones físicas, radioeléctricas ni clínicas.

El sistema no está destinado al diagnóstico médico ni sustituye los procedimientos establecidos de seguridad y emergencia.

La validación con personas se realizará en condiciones controladas y con consentimiento informado y autorización correspondiente.

Los títulos, entregables y alcances académicos propuestos están sujetos a aprobación institucional.

## Autor

**José Federico Castro Tramontina**

Facultad de Ingeniería del Ejército (FIE).

- Ingeniería Electrónica — Orientación Sistemas de Control.
- Especialización en Sistemas de Control.