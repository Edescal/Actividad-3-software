import unittest
import os
from contador import contador_lineas_archivo, contador_lineas_directorio

class TestLineas(unittest.TestCase):
    def setUp(self):
        """Crear archivos de prueba"""
        os.makedirs("test_dir/subdir", exist_ok=True)
        with open("test_dir/test1.py", "w", encoding="utf-8") as f:
            f.write("# Comentario de una línea\n")
            f.write("print('Hola')\n")
            f.write("\n")  # línea vacía
            f.write("''' Comentario multilínea\n")
            f.write("otra línea de comentario '''\n")
            f.write("x = 5\n")

    def tearDown(self):
        """Eliminar archivos de prueba"""
        import shutil
        shutil.rmtree("test_dir")

    def test_contador_lineas_archivo(self):
        """Probar conteo de un solo archivo"""
        codigo, comentarios, vacias = contador_lineas_archivo("test_dir/test1.py")
        self.assertEqual(codigo, 2)       # print y x=5
        self.assertEqual(comentarios, 3)  # # + 2 multilínea
        self.assertEqual(vacias, 1)       # línea vacía

    def test_contador_lineas_directorio(self):
        """Probar conteo de directorio completo"""
        codigo, comentarios, vacias = contador_lineas_directorio("test_dir")
        self.assertEqual(codigo, 2)
        self.assertEqual(comentarios, 3)
        self.assertEqual(vacias, 1)

if __name__ == "__main__":
    unittest.main()


