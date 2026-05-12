# Databricks notebook source
"""
Helper de configuración para los notebooks del workshop AI Pioneers.
Lee catálogo y esquema desde widgets o parámetros del job.
"""


def get_config(spark, dbutils):
    """Devuelve (catalog, schema) leyendo widgets con valores por defecto."""
    dbutils.widgets.text("catalog", "workshop_ai_dy", "Catálogo de Unity Catalog")
    dbutils.widgets.text("schema", "ai_pioneers_workshop", "Esquema del workshop")

    catalog = dbutils.widgets.get("catalog")
    schema = dbutils.widgets.get("schema")
    return catalog, schema


def full_table(catalog, schema, table_name):
    """Devuelve el nombre completo de una tabla: catalog.schema.table"""
    return f"{catalog}.{schema}.{table_name}"


def volume_path(catalog, schema, volume_name="workshop_docs"):
    """Devuelve la ruta del volumen: /Volumes/catalog/schema/volume"""
    return f"/Volumes/{catalog}/{schema}/{volume_name}"
