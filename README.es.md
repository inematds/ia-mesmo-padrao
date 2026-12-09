# IA con un Mismo Estándar

[![IA con un Mismo Estándar](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-mesmo-padrao/guia/es/)

Português · [English](README.en.md) · [Español](README.es.md)

## Qué es

Quieres pedir la misma tarea en Claude, en Codex y en el bot sin tener que explicar tres veces tu forma de trabajar. Este kit muestra cómo guardar un estándar en un solo lugar, usarlo en las tres vías y revisar el resultado con la misma lista de verificación. En el ejercicio se crea un aviso de mantenimiento. Puedes verificar un ejemplo de forma local o usar las CLI autenticadas para generar tus propios avisos.

[Lee la guía](https://inematds.github.io/ia-mesmo-padrao/guia/es/) · [Construye desde cero](PLAYBOOK.es.md)

### Cómo lo hizo Nei en INEMA

El 9 de diciembre de 2026, INEMA incorporó la regla compartida al archivo global de Claude. Codex recibió una copia derivada, con una rutina que la actualiza cuando cambia el archivo fuente y detecta discrepancias. El bot v3 empezó a indicarles a Claude y a Codex que lean la regla y usen la habilidad indicada para cada tarea. La actualización del bot quedó en la versión 3.51.30, commit `0f75da1`. Ambas terminales también cargan una instrucción sobre los avisos de progreso. En el bot, las etiquetas llegan como texto sin formato.

El kit reproduce el método a pequeña escala. Cada punto de entrada usa el texto de `kit/PADRAO.md` y ejecuta la misma verificación. Seguir un mismo estándar significa preservar los hechos y la estructura acordada. La redacción sigue a cargo de cada modelo.

### Solicitud para copiar

> Lee este README y el PLAYBOOK.md. Explica cómo llega el mismo estándar a Claude, a Codex y al bot. Muestra el aviso de ejemplo y qué puede medir la verificación. Espera mi confirmación antes de instalar o editar algo. Cuando te confirme, ejecuta las pruebas y muéstrame dónde podría aplicar el método en una tarea recurrente mía.

## Instalación técnica

Requiere Python 3.10 o posterior. La verificación local usa la biblioteca estándar, sin dependencias externas. Para generar avisos con IA, instala las CLI `claude` y `codex` y autentícate en sus respectivas cuentas. El kit es gratuito. El uso de las CLI depende de tu cuenta. El ejercicio no requiere ningún servicio de mensajería.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

En el modo bot, la recepción local de un mensaje activa la misma ejecución. Para conectar un bot que ya tienes, consulta el [paso 4 del manual de implementación](PLAYBOOK.es.md#4-conecta-el-bot-que-ya-tienes).

## El proceso, de principio a fin

1. 🧠 Elige una tarea recurrente y registra las reglas en `kit/PADRAO.md`. Si tienes dudas sobre la tarea del ejercicio, abre `kit/caso.json`.
2. 🤖 Claude genera el aviso y el programa lo verifica. Ejecuta `python3 kit/aviso.py claude kit/caso.json`.
3. 🤖 Codex genera el aviso y el programa lo verifica. Ejecuta `python3 kit/aviso.py codex kit/caso.json`.
4. ⚙️ El punto de entrada del bot usa la misma regla con el motor indicado. Ejecuta `python3 kit/aviso.py bot kit/caso.json --motor claude`. Cámbialo por `--motor codex` para probar la otra vía.
5. 🧠 Lee el impacto y comprueba si refleja lo que pediste. La verificación local valida la estructura, el servicio, el intervalo de mantenimiento y el canal de seguimiento. La fidelidad del resumen requiere revisión humana.
6. ⚙️ Cuando cambies el estándar, ejecuta `python3 -m unittest discover -s tests -v` y repite el mismo caso en los tres puntos de entrada. Los avisos de estado siguen [la regla compartida](kit/AVISOS.md).

## Evidencia

Las seis pruebas cubren la regla compartida en los tres puntos de entrada, el formato, los datos modificados, la entrada no válida, las variaciones de redacción y el bloqueo de resultados que no pasan la verificación. La guía ofrece la ruta de aprendizaje, el manual de implementación enseña a adaptar el método y el repositorio contiene el kit funcional.