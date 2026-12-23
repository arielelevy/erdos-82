"""Pruebas del control de enlaces de la ola 2, con carpetas temporales. No escribe en git."""
import importlib.util, pathlib, tempfile, unittest

RUTA = pathlib.Path(__file__).resolve().parents[1] / "53b93a1e3d57-ola-2-enlaces.py"
spec = importlib.util.spec_from_file_location("enlaces", RUTA)
enlaces = importlib.util.module_from_spec(spec)
spec.loader.exec_module(enlaces)

BASE = {"README.md", "MAPA.md", "AGENTS.md", "review/nota.md", "review", "."}


class Enlaces(unittest.TestCase):
    def revisar(self, texto, en_git=BASE):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "review").mkdir()
            for n in ("README.md", "MAPA.md", "AGENTS.md"):
                (root / n).write_text("", encoding="utf-8")
            (root / "review/nota.md").write_text(texto, encoding="utf-8")
            (root / "review/suelto.md").write_text("", encoding="utf-8")
            return enlaces.revisar(root, en_git)

    def test_enlaces_sanos(self):
        texto = "[a](../MAPA.md#seccion) [b](#ancla) [c](https://x.org/y) [d](../review)"
        self.assertEqual(self.revisar(texto), (5, 2, []))

    def test_destino_inexistente(self):
        self.assertEqual(self.revisar("[a](no-existe.md)")[2], ["ROTO review/nota.md -> no-existe.md"])

    def test_destino_sin_versionar(self):
        # El caso real de la ola 2: verde en la carpeta de trabajo y rojo en la copia del commit.
        self.assertEqual(self.revisar("[a](suelto.md)")[2], ["SIN VERSIONAR review/nota.md -> suelto.md"])

    def test_origen_sin_versionar_no_exige_destino_versionado(self):
        self.assertEqual(self.revisar("[a](suelto.md)", BASE - {"review/nota.md"})[2], [])

    def test_versionados_lee_git(self):
        en_git = enlaces.versionados(RUTA.parents[2])
        self.assertLessEqual({"README.md", "review/factory", "review"}, en_git)


if __name__ == "__main__":
    unittest.main()
