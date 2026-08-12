import unittest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from inventario import Producto


class TestInventario(unittest.TestCase):

    def test_producto_perecible_con_datos_validos(self):
        producto = Producto(
            "Leche",
            perecible=True,
            lote="L001",
            fecha_caducidad="2026-12-31"
        )
        self.assertEqual(producto.lote, "L001")
        self.assertEqual(producto.fecha_caducidad, "2026-12-31")

    def test_producto_perecible_sin_lote(self):
        with self.assertRaises(ValueError):
            Producto(
                "Yogur",
                perecible=True,
                fecha_caducidad="2026-10-15"
            )

    def test_producto_perecible_sin_fecha_caducidad(self):
        with self.assertRaises(ValueError):
            Producto(
                "Queso",
                perecible=True,
                lote="L002"
            )

    def test_datos_en_reporte_y_exportacion(self):
        producto = Producto(
            "Leche",
            perecible=True,
            lote="L003",
            fecha_caducidad="2026-11-30"
        )

        reporte = producto.obtener_datos_reporte()
        exportacion = producto.exportar_datos()

        self.assertEqual(reporte["lote"], "L003")
        self.assertEqual(reporte["fecha_caducidad"], "2026-11-30")
        self.assertEqual(exportacion["lote"], "L003")


if __name__ == "__main__":
    unittest.main()
