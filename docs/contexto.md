# Contexto vivo del proyecto

## Estado actual
- Sprint: 1 (semanas 1–2) · 21 nov – 5 dic 2026 · Objetivo: motor mínimo + cargador JSON
- S1-00, S1-01, S1-02, S1-03, S1-03b, S1-04, S1-05, S1-06, S1-07, S1-08, S1-09, S1-10, S1-11, S1-12 y S1-17 cerradas y fusionadas (15 de 20 tarjetas); 5 en Ready, nada en In Progress ni en In Review; `main` sincronizada (merge de S1-11).
- Existe en src/: `mina.py` (`Nodo`, `Arista` y `Mina`) y `cargador.py` (`cargar_mina`); sin pruebas todavía.
- Semana 1: umbrales, nivelación de Python, Git/PR, JSON y motor (teoría) listos; S1-09 cerrada.

## Comandos
- (se agregan cuando existan)

## Convenciones de código
- Los módulos de `src/` se importan siempre desde la raíz del repo y con el paquete: `from src.mina import Mina`, `from src.cargador import cargar_mina`. Nunca `from mina import ...`: si conviven los dos caminos, Python carga dos copias del módulo (dos clases `Nodo` distintas) e `isinstance` o la comparación de hechos fallan sin error visible.

## Trampas y lecciones
- Seguir el orden del plan (kanban): no saltar a otra actividad o issue (SX-0Y), sin embargo en caso de que sea necesario, debe sugerirse y el por qué.
- Al pasar de un issue a otro, avisar y explicar el porqué de la secuencia (dependencias, aprendizaje justo a tiempo, trabajo en pareja), no solo el ID.
- El asistente no ejecuta comandos de Git ni lee el tablero: guía al equipo, que los escribe y entiende; al inicio de cada sesión el equipo le pega la salida de `git status -sb`, `git branch -a` y `git log --oneline -5`, más el estado de In Progress, In Review y Done.
- En Python `False` vale 0: un hecho `(tunel, cerrado, False)` significa que el túnel NO está cerrado. Filtrar por atributo antes de comparar o sumar valores.
- No usar nombres de funciones incorporadas (`max`, `sum`, `list`, `dict`) como variables; se pierde la función.
- Los ejercicios de nivelación se escriben en una carpeta local fuera del repositorio; `src/` se reserva para el código del proyecto.
- Las tarjetas de aprendizaje con ejercicios (S1-01, S1-02, S1-05, S1-06) se cierran con un PR que solo toca documentación (bitácora/capítulo), porque el ejercicio vive en una carpeta local fuera del repositorio.
- La automatización "PR con `Closes #N` → Done" funciona: S1-02 (PR #27) pasó sola a Done. S1-01 y S1-04 se habían cerrado a mano; no hace falta repetirlo.
- Los enlaces de dependencia se crean en la tarjeta que espera ("Blocked by"). Un enlace invertido en una tarjeta de cierre (S1-18) bloquea en silencio a media columna: al revisar el tablero, comprobar que ninguna tarjeta de cierre bloquee a otras.
- Cuando una decisión mueve una tarea de sprint, actualizar los cuatro lugares: tabla de `sprints.md`, cronograma, tabla del sprint en `kanban.md` y títulos del Backlog. "Varios mineros" estaba en Nivel 1 en `alcance.md` y en el Sprint 3 en `sprints.md` a la vez.
- Al cerrar una tarjeta, comprobar el contenido de `contexto.md` en `main` después del merge (`git show origin/main:docs/contexto.md`), no solo que exista el commit que dice "actualizar contexto". Ya falló dos veces: 516f52d (2026-11-25) y el PR #35 (2026-11-26), que dejó el estado en 10 de 20 al cerrar S1-12. Tercera vez: 9f48d88 (PR #37, 2026-11-27) dejó el estado en 12 de 20 al cerrar S1-17.
- El número de issue no coincide con el ID de la tarjeta (S1-17 = #19, S1-15 = #17): confirmar el número en el tablero antes de escribir `Closes #N`; no copiarlo de la tabla del kanban.
- El "siguiente paso exacto" de la última entrada de la bitácora puede quedar obsoleto si el PR se fusiona antes de cerrar la sesión (pasó con S1-10: la entrada pedía el commit y el PR #39 ya estaba en `main`). Contrastar siempre con `git log` antes de planificar; si no coincide, agregar una línea "Corrección (fecha: ...)" en esa entrada, como se hizo el 2026-11-24 y el 2026-11-27.
- En un `@dataclass(frozen=True)`, un atributo creado con `object.__setattr__` en `__post_init__` no es un campo: no está en `__init__`, ni en `__repr__`, ni en `__eq__`. Declarar el campo y pasarlo. Y un id derivado de otros campos crea dos verdades y cambia según el orden (pasó con `Arista.id` en S1-10).

## Pendientes que no son del sprint actual
- Ramas remotas `luis/motor-python`, `luis/pulir-prototipo-web` y `revert-23-luis/nivel-1-entrega`: **ignorar por ahora**. No estorban, no bloquean el sprint 1 y no se revisan, fusionan ni borran hasta que el equipo lo mencione.
