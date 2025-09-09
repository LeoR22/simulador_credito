# Simulador de Deuda Dinámico

Este proyecto implementa un simulador de deuda que calcula el estado de un crédito (saldo de capital restante, intereses acumulados y historial de pagos) en un día específico dentro de un período de 90 días, considerando pagos irregulares y tasas de interés variables. La solución está optimizada para minimizar ciclos de procesamiento, utilizando cálculos financieros directos en lugar de simulaciones día por día.

## Descripción

El objetivo es desarrollar una función o algoritmo que permita:

- Calcular el estado de un crédito en cualquier día dentro de 90 días.
- Considerar 5 pagos distribuidos irregularmente.
- Incluir cambios en la tasa de interés al inicio de cada mes.
- Garantizar un rendimiento óptimo, evitando recorridos día por día.

## Datos de Entrada

| Concepto          | Valor/Ejemplo         |
|-------------------|-----------------------|
| Capital inicial   | $2,000,000            |
| Plazo total       | 90 días               |
| Tasas de interés  | Mes 1: 26.39% (TEM)   |
|                   | Mes 2: 24.50% (TEM)   |
|                   | Mes 3: 22.00% (TEM)   |
| Pagos programados | Días: 15, 30, 45, 60, 75 |
|                   | Montos: Variables (ej. $200k, $150k, etc.) |

## Salidas Esperadas

Para un día consultado (ej. día 37), el sistema devuelve:

- Saldo de capital restante.
- Intereses acumulados hasta esa fecha.
- Historial de aplicación de pagos (cuánto se destinó a intereses y cuánto a capital).

## Restricciones de Rendimiento

- No se permite recorrer día por día (evitar O(n)).
- Se valora el uso de matemáticas financieras o álgebra matricial para cálculos directos (O(1) o O(log n)).

## Arquitectura de la Solución

La solución se basa en una arquitectura de microservicios con los siguientes componentes:

- **API Service (api_service)**: Recibe solicitudes HTTP con los datos de entrada (capital, tasas, pagos, día de consulta) y publica la consulta en un canal Redis.
- **Calculation Service (calculation_service)**: Procesa la lógica de cálculo del estado del crédito usando un enfoque basado en eventos y publica los resultados en otro canal Redis.
- **Notification Service (notification_service)**: Recibe los resultados y envía notificaciones por email al usuario.
- **Redis**: Sirve como broker de mensajes para la comunicación asíncrona entre servicios.
- **Prometheus y Grafana**: Monitoreo de métricas (número de solicitudes, tiempo de cálculo, notificaciones).
- **Mailhog**: Simula un servidor de correo para pruebas.

### Diagrama de Arquitectura
![reto](img/arquitectura.png)

#### Detalle de Componentes

1. **API Service**:
   - Puerto: 8000
   - Recibe solicitudes HTTP con datos de entrada (JSON).
   - Publica la consulta en el canal `credit_query` de Redis.
   - Registra métricas de solicitudes con Prometheus.

2. **Calculation Service**:
   - Escucha el canal `credit_query` de Redis.
   - Calcula el estado del crédito usando un enfoque basado en eventos (segmentos entre pagos y cambios de tasa).
   - Publica los resultados en el canal `credit_result` de Redis.
   - Registra métricas de cómputo con Prometheus.

3. **Notification Service**:
   - Escucha el canal `credit_result` de Redis.
   - Formatea y envía los resultados por email usando Mailhog.
   - Registra métricas de notificaciones con Prometheus.

4. **Redis**:
   - Actúa como broker de mensajes para la comunicación asíncrona entre servicios.
   - Puerto: 6379

5. **Prometheus y Grafana**:
   - Prometheus recolecta métricas de todos los servicios (puerto 9090).
   - Grafana visualiza las métricas (puerto 3000).

6. **Mailhog**:
   - Simula un servidor SMTP para enviar y recibir emails (puertos 1025 y 8025).

#### Flujo de Datos

1. El cliente envía una solicitud HTTP a la API con los parámetros del crédito.
2. La API publica la solicitud en Redis.
3. El Calculation Service procesa la solicitud y publica el resultado en Redis.
4. El Notification Service toma el resultado y envía un email al usuario.
5. Prometheus recolecta métricas de todos los servicios para monitoreo en Grafana.

## Instalación y Ejecución

1. Clona el repositorio:

```
   git clone https://github.com/LeoR22/simulador_credito
   cd simulador_credito
```

2. Configura el entorno con Docker Compose:

```
docker-compose up --build
```
3. Envía una solicitud de ejemplo usando curl:

```
bashcurl --location '<http://localhost:8000/credit_state>' \
--header 'Content-Type: application/json' \
--data-raw '{
  "initial_capital": 2000000.0,
  "rates": [0.2639, 0.2450, 0.22],
  "payment_days": [15, 30, 45, 60, 75],
  "payment_amounts": [200000, 150000, 100000, 250000, 300000],
  "query_day": 50,
  "email": "<user@example.com>"
}'
```

4. Verifica los resultados en el email (Mailhog UI en <http://localhost:8025>).

### Tecnologías Utilizadas

Lenguaje: Python
Framework: FastAPI
Base de Datos/Mensajería: Redis
Monitoreo: Prometheus, Grafana
Correo: Mailhog
Contenerización: Docker, Docker Compose

## Contribuciones

**Si deseas contribuir a este proyecto, sigue estos pasos:**

1. Haz un fork del repositorio.
2. Crea una nueva rama (`git checkout -b feature-nueva-funcionalidad`).
3. Realiza tus cambios y haz commit (`git commit -m 'Agrega nueva funcionalidad'`).
4. Sube los cambios a la rama (`git push origin feature-nueva-funcionalidad`).
5. Abre un Pull Request.

## Licencia
Este proyecto está licenciado bajo la Licencia MIT. Consulta el archivo LICENSE para más detalles.

## Contacto
Leandro Rivera: <leo.232rivera@gmail.com>

### ¡Feliz Codificación! 🚀
Si encuentras útil este proyecto, ¡dale una ⭐ en GitHub! 😊
