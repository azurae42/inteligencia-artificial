# Tarea 3: Agentes, Ejercicio 2. Descripción de PEAS de agentes inteligentes.

### 1. Asistente virtual de voz (en un altavoz inteligente)

#### Performance:
Reconocer el/los comandos vocalizados por el usuario sin equivocarse, y completar las tareas/acciones correspondientes sin demora tal como indican las ordenes del usuario.

#### Environment:
El entorno principal es físicamente escuchando en una habitación (recámara, cocina, oficina, etc.). También tiene acceso a algunas aplicaciones a través de una conexión a internet.

Analizando el entorno principal, la bocina se encontraría estática en una habitación, escuchando a través del micrófono a espera de la palabra de activación. *Podríamos decir que el entorno es el canal de audio que recibe*.

- **Parcialmente observable**. El canal de audio recibido por el micrófono puede recoger ruido de fondo, que junto con otros factores ambientales pueden obstaculizar el reconocimiento de comandos.
- **Estocástico**. El entorno es parte del *mundo real*. Por ejemplo, no se puede predecir lo que vaya a decir el usuario, o qué otro ruido puede surgir del entorno.
- **Episódico**. Existe una forma simple de abstraer el agente: está en reposo hasta escuchar la palabra de activación, entonces recibe una instrucción, si es un comando válido lo realiza (ej. anota en mi calendario una junta a las 12 p.m.) y vuelve a su estado de reposo. Si no fuera un comando válido o "no alcanza a entender", simplemente lo ignora y regresa a su estado de reposo.
- **Dinámico** y **Continuo**. El ambiente acústico en la habitación sigue cambiando, independientemente del estado del agente.
- **Único agente**.

#### Actuators:
Bocinas. API's para escribir notas, mensajería/email, alarmas, eventos en calendario, etc.

#### Sensors:
Micrófono(s). Botones de volumen, para ensordecer, etc. API's para solicitar información de provedores de información del clima, noticias, eventos en el calendario.


### 2. Robot aspirador doméstico
#### Performance:
Limpieza profunda de un espacio. Cobertura de limpieza sobre todo el espacio posible.

#### Environment:
El piso de una habitación.

- **Parcialmente observable**. Asumiendo que se usan cámaras, el agente sólo puede ver un área límitada de la totalidad del espacio que conforma su entorno.
- **Estocástico** y **Dinámico**. El entorno forma parte del *mundo real*. Pueden intervenir personas, mascotas, otros vehículos o dispositivos. El agarre de las llantas 
- **Secuencial**. Las acciones que el agente realice (limpiar una zona) afectan en las decisiones futuras (buscar otras zonas que **no** haya limpiado antes).
- **Contínuo**. El agente constantemente tiene que tomar decisiones sobre su movimiento y acciones a tomar *en el mundo real* basándose en la entrada constante de sus sensores (cámaras, sensores infrarojos, etc.).
- **Único agente**. Puede ser multiagente cooperativo si se llegan a desplegar múltiples roombas en una misma habitación/edificio.

#### Actuators:
Cepillos, escobillas, aspiradora, motores y llantas para moverse sobre el piso, bocinas para alertar sobre su precencia.

#### Sensors:
Cámaras, cámaras/sensores infrarojos, sensores de choque, micrófonos.


### 3. Sistema de recomendación de streaming
#### Performance:
Las películas o series recomendadas son del interés o agrado del usuario. Más concretamente, el usuario califica positivamente la recomendación, y/o sostiene un alto índice de retención.

#### Environment:
Virtual. Acceso a bases de datos con datos sobre los usuarios suscritos al servicio (incluyendo el usuario específico como objetivo), películas y series disponibles, así como sus reseñas/calificaciones recibidas.

- **Parcialmente observable**. Tiene acceso a *todos* los datos que han sido recolectados con el fin de generar las recomendaciones. Sin embargo, esta información es limitada. Sólo puede hacer inferencias. En pocas palabras, el agente **no puede leer la mente** del usuario. Ni siquiera puede saber si el perfil está operado por una sola persona, o son varios usuarios.
- **Estocástico**. Lo que termine haciendo, así como sus gustos particulares, son aspectos impredecibles. ej. aunque superficialmente puedan parecer similares, a alguien puede gustarle mucho Star Wars y detestar/no importarle Dune, o vice versa.
- **Secuencial**. Cada recomendación y la subsequente retroalimentación de esta va formando un perfil de los gustos del usuario.
- **Dinámico**. Incluso mientras se emite una lista de recomendaciones, la fluctuación de los temas en tendencia es altísima.
- **Discreto**. El agente trabaja con un conjunto finito de series y películas que recomendar, al igual que las métricas de retroalimentación con las que puede contar (like/dislike, 1-5 estrellas).
- **Único agente**.

#### Actuators:
Notificaciones, empujar una entrada hacia la lista de "recomendados" del usuario, mostrar el tráiler/póster de una película/serie en la pantalla de inicio.

#### Sensors:
Bases de datos, calificaciones de películas/series, perfiles de usuarios, métricas de *engagement*. Correlación de datos de los usuarios y las películas que suelen calificar más alto o tener mayor índice de *engagement*.

### 4. Vehículo autónomo en ciudad
#### Performance:
Completa los viajes en tiempo y forma. Ofrece una experiencia de viaje agradable para los usuarios. Sigue las normas de tránsito locales y evita percances.

#### Environment:
Calles/avenidas/carreteras/estacionamientos en la ciudad. En otras palabras, el *mundo real*. 

Existe una infinidad de factores, observables o no, 

- **Parcialmente observable**. Los mismos sensores tienen sus propias limitaciones.
- **Estocástico**. Hay una infinidad de factores que dan lugar a la impredictibilidad del entorno.
- **Secuencial**. La conducción requiere tomar muchas decisiones, a largo plazo (elegir la ruta principal a tomar), mediano plazo (tomar el carril correspondiente antes de dar vuelta), y corto plazo (frenar al ver que un peatón cruza la calle desprevenido).
- **Dinámico**. El tráfico se encuentra en constante movimiento.
- **Continuo**. Se trata del mundo real.
- **Multi-Agente**. El agente comparte las calles con otros conductores, principalmente humanos, notoriamente conocidos por no ser siempre *racionales*.

#### Actuators:
Acelerador, frenos, dirección, cambios de marcha (si aplica), cláxon. Luces: altas, cuartos, intermitentes, direccionales.

#### Sensors:
Sistemas LiDAR, sensores de proximidad, cámaras, GPS, velocímetro, tacómetro, combustible/bateria restante, presión de llantas, aceite, etc.


### 5. Agente de trading algorítmico en bolsa
#### Performance:
El portafolio de inversiones tiene un rendimiento positivo a largo y mediano plazo. Minimiza riesgos y pérdidas.

#### Environment:


#### Actuators:

#### Sensors:


### 6. Sistema de diagnóstico médico asistido por IA
#### Performance:
Identifica correctamente el cuadro de síntomas del paciente, y realiza un diagnóstico preliminar 

#### Environment:

#### Actuators:

#### Sensors:


### 7. Dron de inspección de infraestructura
#### Performance:
Detectar con certeza y exactitud puntos de fallo estructural. Posiblemente calificarlos en una escala de urgencia/gravedad.

#### Environment:

#### Actuators:

#### Sensors:


### 8. Agente jugador de ajedrez
#### Performance:
Llegar a condición de Jaquemate contra el oponente en el menor número de movimientos y con la menor cantidad de piezas propias perdidas.

#### Environment:
Tablero de ajedrez, 8x8 casillas.

#### Actuators:
Realizar un movimiento, nombrándolo ej. Nc6: caballo (**K**night) a C-6, Rxg4: torre (**R**ook) toma en G-4.

#### Sensors:
Estado del tablero, lista de movimientos previos y turno con o sin reloj.
