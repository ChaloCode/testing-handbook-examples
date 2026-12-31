# Pruebas de software con IA

[Español](#español) · [English](#english) · [Agentes / Agents](#agentes--agents) · [Ejemplos / Examples](#ejemplos--examples)

| Español | English |
| :---: | :---: |
| [<img src="covers/es.png" width="190" alt="Pruebas de software con IA">](https://a.co/d/0dANMM9P) | [<img src="covers/en.png" width="190" alt="Software Testing with AI">](https://a.co/d/00R8IcPL) |
| [Comprar en Amazon](https://a.co/d/0dANMM9P) | [Buy on Amazon](https://a.co/d/00R8IcPL) |

## Español

Este repositorio acompaña al libro *Pruebas de software con IA*. Reúne **11 agentes de IA** en español y cinco ejemplos ejecutables en Python, JavaScript y Java. Cada agente es un bloque de instrucciones que se puede copiar en un asistente de IA. También se pueden ejecutar los ejemplos sin asistente.

### Primera práctica

1. Copiar la carpeta [python](python/) y abrir una terminal dentro de la copia. Ejecutar `python -B -m unittest -v`. La prueba de VIP-1 debe pasar.
2. Abrir el [agente de pruebas unitarias](agents/unit-testing.md). Copiar el bloque completo en una conversación nueva y proporcionar los dos archivos de la copia.
3. Añadir esta petición.

   > El envío es gratuito desde 100 euros o si el código del producto empieza por VIP. El programa trabaja en céntimos. ¿Qué error podría pasar inadvertido con la prueba actual? Proponer una prueba adicional en `test_envio.py` y explicar qué debería detectar. Conservar la regla de envío.

4. Revisar el cambio, aplicarlo en la copia y repetir el comando. Deben pasar dos pruebas. Para comprobar si la nueva detecta el error, cambiar temporalmente `>=` por `>` en `envio.py`. Solo debería fallar la prueba nueva. Restaurar `>=` y confirmar que ambas vuelven a pasar.

Usar datos ficticios y limitar los permisos del asistente a la copia de práctica. Si el asistente solo propone un resultado, comprobarlo con el comando correspondiente.

## English

This companion repository for *Software Testing with AI* contains **11 AI agents** and five runnable examples in Python, JavaScript, and Java. Each agent is a set of instructions in Spanish that can be pasted into an AI assistant. The examples also run without an assistant.

### First exercise

1. Copy the [python](python/) folder, open a terminal in the copy, and run `python -B -m unittest -v`. The VIP-1 test should pass.
2. Open the [unit testing agent](agents/unit-testing.md). Paste the entire instruction block into a new conversation and provide both files from the copy.
3. Add this request.

   > Please answer in English. Shipping is free for orders of €100 or more or for product codes starting with VIP. The program uses cents. What error could the existing test miss? Propose one additional test in `test_envio.py` and explain what it should detect. Leave the shipping rule unchanged.

4. Review the change, apply it to the copy, and rerun the command. Both tests should pass. Temporarily replace `>=` with `>` in `envio.py` and run the tests again. Only the new test should fail. Restore `>=` and confirm that both tests pass again.

Use fictional data and restrict the assistant's access to the practice copy. Verify predictions by running the tests locally.

## Agentes / Agents

| Instrucciones · Instructions | Objetivo · Goal |
| --- | --- |
| [Pruebas unitarias · Unit testing](agents/unit-testing.md) | Aislar una regla · Isolate a rule |
| [Integración · Integration](agents/integration-testing.md) | Comprobar datos guardados · Check persisted data |
| [Aceptación · Acceptance](agents/acceptance-testing.md) | Verificar el resultado visible · Verify user-visible behavior |
| [Contratos · Contracts](agents/contract-testing.md) | Contrastar consumidor y proveedor · Check both sides of a contract |
| [Pirámide de pruebas · Testing pyramid](agents/testing-pyramid.md) | Elegir el alcance · Choose the test scope |
| [Cobertura · Code coverage](agents/code-coverage.md) | Identificar resultados sin comprobar · Identify unchecked outcomes |
| [Mutación · Mutation testing](agents/mutation-testing.md) | Comprobar si una prueba detecta un defecto · Check whether a test catches a defect |
| [TDD · Test-driven development](agents/tdd.md) | Diseñar la primera prueba que falla · Design the first failing test |
| [BDD · Behavior-driven development](agents/bdd.md) | Aclarar reglas con ejemplos · Clarify rules through examples |
| [SDD · Spec-driven development](agents/sdd.md) | Relacionar requisitos y pruebas · Map requirements to tests |
| [EDD · Eval-driven development](agents/edd.md) | Comparar resultados de agentes · Compare agent results |

## Ejemplos / Examples

Ejecutar cada comando dentro de la carpeta indicada. Solo hace falta el entorno del ejemplo elegido. En Java, volver a compilar después de cada cambio.

Run each command inside the listed folder. Only the selected runtime or JDK is required. For Java, recompile after each change.

| Carpeta · Folder | Entorno · Runtime | Comando · Command |
| --- | --- | --- |
| [Envío · Shipping](python/) | Python 3 | `python -B -m unittest -v` |
| [Envío · Shipping](javascript/) | Node.js | `node --test` |
| [Envío · Shipping](java/) | JDK | `javac Envio.java EnvioTest.java` → `java EnvioTest` |
| [Persistencia · Persistence](integracion/) | Python 3 + SQLite | `python -B -m unittest -v` |
| [Contratos · Contracts](contratos/) | Node.js | `node --test` |

## Licencia / License

[MIT](LICENSE) · Copyright © 2026 Chalo Code
