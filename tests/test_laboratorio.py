"""Pruebas de material docente con datos sintéticos, nunca entregas del alumnado."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EJEMPLOS = ROOT / "ud02/ejemplos"


class Laboratorio(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory(prefix="sad-lab-test-")
        self.addCleanup(self.temporal.cleanup)
        self.repo = Path(self.temporal.name) / "repo"
        self.ejemplos = self.repo / "ud02/ejemplos"
        self.ejemplos.mkdir(parents=True)
        subprocess.run(["git", "init", "--quiet", str(self.repo)], check=True)
        for nombre in ("04-amenazas-controladas.sh", "05-deteccion-local.sh"):
            shutil.copyfile(EJEMPLOS / nombre, self.ejemplos / nombre)

    def ejecutar(self, nombre, entorno=None):
        return subprocess.run(
            ["bash", str(self.ejemplos / nombre)],
            cwd=self.repo,
            env=entorno,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def motor_ficticio(self, codigo):
        carpeta = Path(self.temporal.name) / "bin"
        carpeta.mkdir()
        motor = carpeta / "clamscan"
        motor.write_text(
            f'#!/bin/sh\nif [ "$1" = "--version" ]; then exit 0; fi\nexit {codigo}\n'
        )
        motor.chmod(0o700)
        return dict(os.environ, PATH=f"{carpeta}:{os.environ['PATH']}")

    def test_simulaciones_conservan_original_y_comparan_efectos(self):
        resultado = self.ejecutar("04-amenazas-controladas.sh")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        lab = next((self.repo / "ud02/lab").glob("amenazas-controladas.*"))
        original = (lab / "original/contrato.txt").read_bytes()
        self.assertEqual(original, b"Contrato ficticio AulaFP: importe 100 unidades.\n")
        self.assertEqual(original, (lab / "copia-local/contrato.txt").read_bytes())
        self.assertNotEqual(original, (lab / "alteracion/contrato.txt").read_bytes())
        self.assertIn("no malware", resultado.stdout)
        self.assertEqual(lab.stat().st_mode & 0o777, 0o700)

    def test_repetir_no_sobrescribe_simulaciones(self):
        for _ in range(2):
            resultado = self.ejecutar("04-amenazas-controladas.sh")
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(
            len(list((self.repo / "ud02/lab").glob("amenazas-controladas.*"))), 2
        )

    def test_error_del_motor_no_se_presenta_como_analisis_limpio(self):
        resultado = self.ejecutar("05-deteccion-local.sh", self.motor_ficticio(2))
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("obtenido=2", resultado.stdout)
        self.assertIn("no se interpreta como análisis limpio", resultado.stderr)

    def test_motor_que_no_detecta_marcador_hace_fallar_la_comprobacion(self):
        resultado = self.ejecutar("05-deteccion-local.sh", self.motor_ficticio(0))
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("deteccion: código esperado=1, obtenido=0", resultado.stdout)
        self.assertNotIn("OK: marcador retirado", resultado.stdout)

    @unittest.skipUnless(
        shutil.which("clamscan"), "requiere ClamAV para la integración real"
    )
    def test_deteccion_real_cuarentena_y_ampliacion_de_regla(self):
        resultado = self.ejecutar("05-deteccion-local.sh")
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        lab = next((self.repo / "ud02/lab").glob("deteccion-local.*"))
        self.assertFalse((lab / "entrada/marcador.bin").exists())
        self.assertEqual(
            (lab / "referencia.bin").read_bytes(),
            (lab / "cuarentena/marcador.bin").read_bytes(),
        )
        self.assertTrue((lab / "entrada/normal.txt").exists())
        self.assertTrue((lab / "entrada/variante.bin").exists())
        self.assertEqual(lab.stat().st_mode & 0o777, 0o700)
        for log in ("normal", "deteccion", "variante", "aislamiento", "comprobacion"):
            self.assertTrue((lab / f"{log}.log").is_file())

        regla = lab / "reglas.ndb"
        original = regla.read_text().strip()
        self.assertTrue(original.endswith("31"))
        nueva = original.replace("MarcadorDidactico", "VarianteDidactica")[:-2] + "32"
        regla.write_text(original + "\n" + nueva + "\n")
        variante = subprocess.run(
            [
                "clamscan",
                "--no-summary",
                f"--database={regla}",
                str(lab / "entrada/variante.bin"),
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(variante.returncode, 1, variante.stdout + variante.stderr)
        control = subprocess.run(
            [
                "clamscan",
                "--no-summary",
                f"--database={regla}",
                str(lab / "entrada/normal.txt"),
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(control.returncode, 0, control.stdout + control.stderr)


if __name__ == "__main__":
    unittest.main()
