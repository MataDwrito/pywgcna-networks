#!/usr/bin/env python3

import os
import pandas as pd

# =====================================================
# Mapeo color -> identificador del artículo
# =====================================================

module_map = {
    "aliceblue": "M1",
    "lime": "M8",
    "mediumaquamarine": "M10",
    "brown": "M11",
    "linen": "M12",
    "tan": "M14",
    "steelblue": "M15",
    "aquamarine": "M16",
    "beige": "M18",
    "dodgerblue": "M19",
    "lightgrey": "M21",
    "papayawhip": "M23",
    "lightsalmon": "M24",
    "darkolivegreen": "M26",
    "snow": "M29",
    "lawngreen": "M30",
    "lightskyblue": "M31",
    "darkseagreen": "M33",
    "paleturquoise": "M34",
    "mediumturquoise": "M38",
    "darkcyan": "M39"
}

# =====================================================
# Directorio de módulos completos
# =====================================================

MOD_DIR = "modules"

resumen = []

# =====================================================
# Recorrer módulos
# =====================================================

for archivo in sorted(os.listdir(MOD_DIR)):

    if not archivo.endswith("_transcripts.csv"):
        continue

    color = archivo.replace("_transcripts.csv", "")

    identificador = module_map.get(color, "NA")

    ruta = os.path.join(MOD_DIR, archivo)

    df = pd.read_csv(ruta)

    # -----------------------------------------
    # Conteo ARNlnc
    # -----------------------------------------

    n_lnc = (
        df["transcript_type"]
        .astype(str)
        .str.strip()
        .eq("ARNlnc")
        .sum()
    )

    # -----------------------------------------
    # Conteo ARN codificantes
    # -----------------------------------------

    n_coding = (
        df["transcript_type"]
        .astype(str)
        .str.strip()
        .eq("codificante")
        .sum()
    )

    # -----------------------------------------
    # Hub principal del módulo completo
    # -----------------------------------------

    hub = df.loc[df["connectivity"].idxmax()]

    resumen.append({
        "Identificador": identificador,
        "Color": color,
        "ARNlnc": int(n_lnc),
        "ARNc": int(n_coding),
        "Hub_principal": hub["transcript_id"],
        "Conectividad_maxima": round(
            float(hub["connectivity"]),
            3
        ),
        "Transcritos_totales": len(df)
    })

# =====================================================
# Crear tabla
# =====================================================

tabla = pd.DataFrame(resumen)

tabla = tabla.sort_values(
    by="Conectividad_maxima",
    ascending=False
)

# =====================================================
# Guardar
# =====================================================

tabla.to_csv(
    "Tabla_resumen_modulos_articulo.csv",
    index=False
)

# =====================================================
# Mostrar
# =====================================================

print(tabla)

print("\nArchivo generado:")
print("Tabla_resumen_modulos_articulo.csv")
