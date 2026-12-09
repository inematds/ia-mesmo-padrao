# Configura tu IA con un Mismo Estándar

Vas a usar una regla escrita para generar un aviso en Claude, en Codex y desde la entrada de un bot, con una sola verificación antes de entregarlo.

```mermaid
flowchart LR
  P["Regla y datos de la solicitud"] --> C["Claude"]
  P --> X["Codex"]
  P --> B["El bot elige uno de los motores"]
  C --> V["Misma verificación"]
  X --> V
  B --> V
  V --> R["Aviso revisado o error explicado"]
```

## Antes de empezar

Instala Python 3.10 o una versión más reciente. Para la etapa con los motores, usa las CLI de Claude Code y Codex con sesión iniciada. Este kit es gratuito y la verificación local no requiere conexión a internet. El consumo de las CLI se carga a tu cuenta. El procedimiento local se verificó en Linux el 09/12/2026.

## Archivos del kit

```text
kit/PADRAO.md       Regla de redacción del aviso
kit/AVISOS.md       Mensajes de progreso en la terminal y en el bot
kit/caso.json       Datos ficticios del aviso
kit/exemplo.txt     Salida de referencia
kit/aviso.py        Entradas, generación y verificación
modelos/CLAUDE.md   Instrucción inicial de Claude Code
modelos/AGENTS.md   Instrucción inicial de Codex
tests/test_aviso.py Pruebas automatizadas
```

## 1. Abre una carpeta para la prueba

🧠 Tú.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
```

Verifica que aparezcan `Ran 6 tests` y `OK`. La prueba usa una respuesta de referencia, por eso funciona sin ejecutar las CLI.

## 2. Escribe la regla en una página

🧠 Tú.

Abre [PADRAO.md](kit/PADRAO.md). El aviso pide el servicio, la ventana de mantenimiento, el impacto y el siguiente paso. La ventana se copia literalmente para que el lector reciba el horario de mantenimiento correcto. La frase sobre el impacto puede variar. En el proyecto de Nei, el mismo principio se aplica a tareas más grandes, como preparar una guía o publicar un proyecto.

```bash
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

Revisa las cuatro líneas. Si el resultado muestra `Falhou`, verifica los prefijos, el servicio, la ventana de mantenimiento y el canal de seguimiento.

## 3. Configura ambas terminales para que usen la misma regla

🤖 Claude Code o Codex, con tu aprobación.

> Abre kit/PADRAO.md y kit/AVISOS.md. Lee modelos/CLAUDE.md y modelos/AGENTS.md. Muéstrame cómo cada herramienta encontrará la regla en mi proyecto. Conserva mis instrucciones actuales. Solo después de que te dé el visto bueno, agrega la referencia a la regla compartida y ejecuta el caso de ejemplo.

En un proyecto nuevo sin archivos de instrucciones, copia los dos modelos. Si el proyecto ya tiene instrucciones, agrega la referencia y el paso de verificación a los archivos que ya usas.

Ejecuta estos comandos desde la raíz del repositorio clonado para probar las dos vías. En otro proyecto, copia también la carpeta `kit/` a la raíz o adapta las dos referencias a la ubicación de tu regla. Reinicia las sesiones interactivas y pídeles que muestren los cuatro campos antes de redactar el aviso.

```bash
cp -n modelos/CLAUDE.md CLAUDE.md
cp -n modelos/AGENTS.md AGENTS.md
python3 kit/aviso.py claude kit/caso.json
python3 kit/aviso.py codex kit/caso.json
```

Ambos comandos deben devolver el mismo servicio, la misma ventana de mantenimiento y el mismo canal de seguimiento. En la demostración, el programa envía la regla explícitamente a ambos motores. Los archivos de ejemplo muestran cómo dar la instrucción equivalente en las sesiones interactivas.

## 4. Conecta el bot que ya tienes

⚙️ Tu bot reenvía la solicitud después de recibir los cuatro datos. Comprueba que la entrada funcione antes de conectar la aplicación de mensajería.

```bash
python3 kit/aviso.py bot kit/caso.json --motor claude
python3 kit/aviso.py bot kit/caso.json --motor codex
```

Verifica que se use el mismo formato. Cada vez que tu bot reciba una solicitud del tipo elegido, convierte los cuatro campos en un objeto, llama a `processar` del módulo `kit.aviso` y pásale una función que llame al motor configurado. Usa el texto devuelto como respuesta al usuario. Si ocurre un error, explica que el aviso necesita revisión. La aplicación de mensajería, su configuración y el control de quién puede solicitar tareas siguen a cargo de tu bot.

Para importar desde tu bot, añade la raíz del repositorio clonado al `PYTHONPATH` del servicio.

```python
from kit.aviso import executar, processar

def gerar_aviso(dados):
    return processar(dados, lambda pedido: executar("claude", pedido))
```

Elige el motor en la configuración del servicio. Mantén la decisión de publicar fuera de la función de generación. En las tareas que generan archivos, verifica esos archivos antes de habilitar el flujo de publicación.

## 5. Estandariza la respuesta sin mezclar el mensaje con la entrega

🧠 Tú defines cuándo termina la tarea. ⚙️ El bot informa el estado observado.

Lee [AVISOS.md](kit/AVISOS.md). Incluye una referencia a esa regla en las instrucciones interactivas de ambas terminales y en la capa de mensajería de tu bot. Comprueba el comportamiento con un caso válido y otro al que le falten campos. El primero entrega el aviso. El segundo explica el motivo de la falla. El mensaje “Terminei” solo corresponde después de pasar la verificación.

El archivo `kit/AVISOS.md` orienta la capa de mensajes. La demostración imprime solo el aviso si todo sale bien. Ejecuta `python3 kit/aviso.py conferir kit/caso-incompleto.json kit/exemplo.txt`. El resultado debe comenzar con `Falhou: o pedido precisa dos quatro campos` y terminar con código 1.

## Programación y monitoreo

La demostración se ejecuta bajo demanda y termina después de mostrar el resultado. Si tu bot usa una cola, registra el identificador de la solicitud, la versión de la regla, el motor, el estado y el motivo de cualquier falla. Cuando cambie la versión de la regla, abre sesiones nuevas o vuelve a cargar el contexto y repite el mismo caso en las tres entradas. Si necesitas mantener una copia separada, genérala a partir de la fuente y compara el resultado antes de poner la versión en producción.

## Cuando algo falle

- Cambió el horario. La verificación rechaza el aviso e indica el motivo. Corrige el resultado a partir de la solicitud original.
- El programa no encontró la CLI o la sesión. Ejecuta el comando de la CLI en tu terminal y verifica qué cuenta se usará.
- El resumen del impacto quedó mal. Compáralo con el texto de la solicitud. Agrega verificaciones específicas para los datos que exige tu caso.
- El bot siguió otro camino. Verifica que llame a la misma función de revisión antes de enviar la respuesta.

## Próxima adaptación

Elige un informe, una respuesta de atención al cliente o una publicación. Define qué campos deben coincidir, conserva una entrada de prueba conocida y haz que las tres herramientas completen esa tarea antes de ampliar el flujo.