#!/usr/bin/env python3

import os
import pandas as pd
import py4cytoscape as p4c

# =========================================================
# CONECTAR A CYTOSCAPE
# =========================================================

p4c.cytoscape_ping()

# =========================================================
# DIRECTORIOS
# =========================================================

red_dir = "redes_modulos"

out_dir = os.path.join(red_dir, "cytoscape")

os.makedirs(out_dir, exist_ok=True)

# =========================================================
# BUSCAR MODULOS
# =========================================================

modulos = sorted(
    set(
        f.replace("_edges.csv", "")
        for f in os.listdir(red_dir)
        if f.endswith("_edges.csv")
    )
)

# =========================================================
# PROCESAR MODULOS
# =========================================================

for modulo in modulos:

    print(f"Procesando {modulo}")

    edge_file = os.path.join(red_dir, f"{modulo}_edges.csv")
    node_file = os.path.join(red_dir, f"{modulo}_nodes.csv")

    # eliminar redes previas de Cytoscape
    p4c.delete_all_networks()

    # importar red
    p4c.create_network_from_data_frames(
        pd.read_csv(edge_file),
        title=modulo
    )

    # importar atributos de nodos
    p4c.load_table_data(
        pd.read_csv(node_file),
        data_key_column="transcript_id",
        table_key_column="name"
    )

    # layout
    p4c.layout_network("force-directed")

    # colores ARNlnc vs ARNc
    p4c.set_node_color_mapping(
        'transcript_type',
        ['ARNlnc', 'codificante'],
        ['#E67E22', '#3498DB']
    )

    # tamaño por conectividad
    p4c.set_node_size_mapping(
        'connectivity',
        mapping_type='c'
    )

    # grosor de aristas
    p4c.set_edge_line_width_mapping(
        'weight',
        mapping_type='c'
    )

    # etiquetas
    p4c.set_node_label_mapping(
        'transcript_id'
    )

    # =====================================================
    # EXPORTAR
    # =====================================================

    pdf_file = os.path.join(out_dir, f"{modulo}.pdf")
    svg_file = os.path.join(out_dir, f"{modulo}.svg")

    p4c.export_image(
        filename=pdf_file,
        type="PDF"
    )

    p4c.export_image(
        filename=svg_file,
        type="SVG"
    )

    print(f"Exportado: {modulo}")

print("\nTodas las redes exportadas")
print(f"Resultados guardados en: {out_dir}")
