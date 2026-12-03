TEST 08 - DIAGNOSTICO DE FUGA DE INFORMACION

Estudiante: Viviana Perez Tapia
Asignatura: Herramientas Computacionales para Ingenieria II
Fecha: 03-12-2026

1. ARCHIVOS DEL PROYECTO
- datos_vigas_test08.csv: datos de entrada.
- pipeline_para_auditar.py: codigo original defectuoso.
- pipeline_corregido.py: codigo corregido.
- resultados_referencia_fisica.csv: resultados verificables.
- T08_VivianaPerezTapia.tex: fuente del informe.
- referencias.bib: bibliografia.
- T08_VivianaPerezTapia.pdf: informe final.

2. REPRODUCCION
Requisitos:
- Python 3.13.18
- Pandas 2.2.3
- Scikit-learn 1.6.1
- NumPy 2.4.6

Ejecutar desde la carpeta del proyecto:
python pipeline_corregido.py

El programa lee datos_vigas_test08.csv y genera
resultados_referencia_fisica.csv.

3. CONTROLES
La particion se realiza por beam_id.
El escalador se ajusta exclusivamente con train.
Se comprueba que no existan vigas repetidas entre
entrenamiento, validacion y prueba.

4. REPOSITORIO
https://github.com/vivianaperezt-ops/test08-diagnostico-fuga-informacion

Commit inicial: c3caea3

5. USO DE INTELIGENCIA ARTIFICIAL
Se utilizo asistencia de IA generativa para apoyar
la comprension, revision y documentacion.
El codigo y los resultados fueron ejecutados y
comprobados en Google Colab.