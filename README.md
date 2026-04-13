# Proyecto: Registro de Actividades de Salud
**Alumno:** Carolina Hermosillo
**Materia:** Diseño y Arquitectura de Software
**Fecha:** Abril 2026

---

## ¿Qué problema resuelve mi aplicación?
Es una aplicación web donde los usuarios pueden registrar las actividades físicas o tareas que realizan diariamente. Tiene un formulario sencillo para capturar el nombre del usuario y la actividad, guardando este registro en una base de datos para tener un control histórico.

---

## ¿Cuál era el problema del monolito?
El problema era que todo el código estaba concentrado en un solo programa. Cuando hice la prueba con Apache Benchmark y enviamos muchas peticiones al mismo tiempo, el sistema se saturaba. Como el mismo programa tenía que guardar en la base de datos y al mismo tiempo procesar la notificación, no aguantaba la carga y terminaba dando errores de conexión o poniéndose extremadamente lento.

---

## ¿Qué responsabilidad tiene cada microservicio?
**Servicio A:**
Funciona como el recepcionista, este recibe los datos del formulario web, los guarda en la tabla que se llama metas y le avisa al Servicio B que debe enviar una notificación.

**Servicio B:**
Funciona como un trabajador de fondo, que es procesar y guardar las notificaciones de una manera independiente para no hacer esperar al usuario en la página principal.

---

## ¿Cómo se comunican los servicios?
Aquí el servicio a se comunica con el servicio b mediante una petición de HTTP interna y en lugar de usar una dirección ip, se utiliza el nombre del servicio que es el servicio_b como si fuera su dominio, todo por la red interna que docker crea automáticamente para los contenedores.

---

## Tablas en la base de datos
| Tabla          | Servicio dueño | Qué guarda                                    |
|----------------|----------------|-----------------------------------------------|
| metas          | Servicio A     | El nombre del usuario y la actividad realizada|
| notificaciones | Servicio B     | Registra los mensajes enviados y su estado    |

---

## ¿Qué pasa si el Servicio B se cae?
Si el servicio B se apaga o falla, el servicio a sigue operando con normalidad. El usuario puede seguir registrando actividades y la información se guarda en la base de datos, lo que el sistema simplemente muestra un mensaje avisando que el servicio de notificaciones está en mantenimiento.

---

## Cómo levantar el proyecto
```bash
# 1. Clonar el repositorio
git clone https://github.com/Bycar1/carolina-hermosillo-microservicios.git

# 2. Entrar a la carpeta
cd carolina-hermosillo-microservicios/microservicios

# 3. Configurar las variables de entorno en docker-compose.yml
# (Verificar DB_HOST, DB_USER, DB_PASSWORD, DB_NAME)

# 4. Levantar
sudo docker-compose up --build -d

# 5. Abrir en el navegador (Usar tu IP de AWS)
http://TU_IP_PUBLICA:5000
