# Seguridad y Alta Disponibilidad — Prácticas

Materiales y actividades del módulo SAD.

Consulta los [apuntes y materiales del módulo SAD](https://www.apuntesinformaticafp.com/modulos/sad.html).

## Contenido

- **ud00/**: [entrevista inicial](ud00/entrevista.md) para conocer tu punto de partida.
- **ud01/**: análisis inicial de seguridad de AulaFP.
  - [Enunciado](ud01/enunciado.md).
  - [Rúbrica de autoevaluación](ud01/rubrica.md).
- **ud02/**: criptografía, endurecimiento y seguridad activa en AulaFP.
  - [Enunciado](ud02/enunciado.md).
  - [Rúbrica de autoevaluación](ud02/rubrica.md).
  - [Guiones de ejemplo](ud02/ejemplos/README.md).
  - Laboratorios inocuos de observación de comportamientos y detección con
    ClamAV y una regla local, sin descargar malware.
- **ud03/**: acceso remoto seguro a AulaFP.
  - [Enunciado](ud03/enunciado.md).
  - [Rúbrica de autoevaluación](ud03/rubrica.md).
  - [Laboratorio guiado en máquinas virtuales privadas](ud03/ejemplos/README.md).
- **ud04/**: control de perímetro y publicación para AulaFP.
  - [Enunciado](ud04/enunciado.md).
  - [Rúbrica](ud04/rubrica.md) — propuesta de reparto pendiente de confirmación docente.
  - [Laboratorio guiado](ud04/ejemplos/README.md).

El repositorio incluye un devcontainer SAD para Codespaces. Consulta el
enunciado de cada práctica para ver si es necesario usarlo. Los archivos
generados en `ud02/lab/` son locales y no forman parte de la entrega.

## Cómo trabajar

Realiza las actividades en tu repositorio privado de prácticas.
Este repositorio contiene los materiales del docente, no tus entregas.

Para preparar tu repositorio, sigue la
[práctica 0-B](https://www.apuntesinformaticafp.com/actividades/preparacion/repositorio-practicas.html).
Después, consulta las instrucciones de cada actividad.

## Comprobaciones del material docente

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` prueba los
guiones nuevos sobre copias temporales con datos sintéticos. La prueba de
integración real del detector requiere `clamscan` (incluido en Codespaces);
sin él se indica como omitida, no como verificada. No ejecuta entregas ni
analiza archivos del equipo. Son pruebas del material docente, no otra entrega.
