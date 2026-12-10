# Tarea 3: Agentes, Ejercicio 2. Descripción de PEAS de agentes inteligentes.

### 1. Asistente virtual de voz (en un altavoz inteligente)

#### Performance:
Reconocer el/los comandos vocalizados por el usuario con precisión, y completar las tareas/acciones correspondientes de forma correcta.

#### Environment:
El entorno principal es físicamente escuchando en una habitación (recámara, cocina, oficina, etc.). También tiene acceso a algunas aplicaciones a través de una conexión a internet.

Analizando el entorno principal, la bocina se encontraría estática en una habitación, escuchando a través del micrófono a espera de la palabra de activación. *Podríamos decir que el entorno es el canal de audio que recibe*.

- **Completamente observable**. El canal de audio recibido por el micrófono provee toda la información que necesita para actuar.
- **No determinista**. Las acciones del agente no tienen efecto sobre el entorno o lo alteran en alguna forma.
- **Episódico**. Existe una forma simple de abstraer el agente:está en reposo hasta escuchar la palabra de activación, entonces recibe una instrucción, si es un comando válido lo realiza (ej. anota en mi calendario una junta a las 12 p.m.) y vuelve a su estado de reposo. Si no fuera un comando válido o "no alcanza a entender", simplemente lo ignora y regresa a su estado de reposo.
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

- Parcialmente observable. El agente únicamente podría "ver" a través de sus propias cámaras, pudiendo ser obstaculizada fácilmente.
- Estocástico. Pueden intervenir personas, mascotas, otros vehículos o dispositivos, incluso incidentes como un vaso tirado por accidente.
- Secuencial.
- Dinámico

#### Actuators:
Cepillos, escobillas, motores para moverse sobre el piso.

#### Sensors:
Cámaras, cámaras/sensores infrarojos, micrófonos.


### 3. Sistema de recomendación de streaming
#### Performance:
Las películas o series recomendadas son del interés o agrado del usuario.

#### Environment:

#### Actuators:

#### Sensors:


### 4. Vehículo autónomo en ciudad
#### Performance:
Completa los viajes en tiempo y forma. Ofrece una experiencia de viaje agradable para los usuarios.

#### Environment:
Calles/avenidas/carreteras/estacionamientos en la ciudad.

#### Actuators:
Acelerador, frenos.

#### Sensors:
Sistemas LiDAR, sensores de proximidad, cámaras, GPS, velocímetro, tacómetro, combustible/bateria restante.


### 5. Agente de trading algorítmico en bolsa
#### Performance:
El portafolio de inversiones tiene un rendimiento positivo a largo y mediano plazo.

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
