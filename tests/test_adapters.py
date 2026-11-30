from datetime import datetime

from app.adapters.csv_adapter import CsvVentasAdapter
from app.adapters.json_adapter import JsonVentasAdapter


def crear_csv(tmp_path):
    archivo = tmp_path / "ventas.csv"
    archivo.write_text(
        "codigo,cantidad,precio,fecha\nLAP-001,3,2500.00,2026-01-15\n",
        encoding="utf-8",
    )
    return str(archivo)


def crear_json(tmp_path):
    archivo = tmp_path / "ventas.json"
    archivo.write_text(
        '[{"sku_producto": "ACC-300", "unidades": 10, '
        '"importe_unitario": 25.9, "fecha_venta": "17/01/2026"}]',
        encoding="utf-8",
    )
    return str(archivo)


def test_csv_devuelve_formato_estandar(tmp_path):
    ventas = CsvVentasAdapter(crear_csv(tmp_path)).obtener_ventas()
    assert ventas == [{
        "sku": "LAP-001", "cantidad": 3,
        "precio_unitario": 2500.0, "fecha": datetime(2026, 1, 15),
    }]


def test_json_devuelve_formato_estandar(tmp_path):
    ventas = JsonVentasAdapter(crear_json(tmp_path)).obtener_ventas()
    assert ventas == [{
        "sku": "ACC-300", "cantidad": 10,
        "precio_unitario": 25.9, "fecha": datetime(2026, 1, 17),
    }]


def test_ambos_adaptadores_tienen_las_mismas_claves(tmp_path):
    de_csv = CsvVentasAdapter(crear_csv(tmp_path)).obtener_ventas()[0]
    de_json = JsonVentasAdapter(crear_json(tmp_path)).obtener_ventas()[0]
    assert set(de_csv) == set(de_json)