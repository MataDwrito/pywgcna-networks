"""import PyWGCNA

# Cargar la matriz de expresión (las filas son muestras, las columnas son transcritos)
geneExp = '/home/afmedinaa/Articulo/pywgcna/PyWGCNA_expression_matrix.csv'
sampleInfo = '/home/afmedinaa/Articulo/pywgcna/PyWGCNA_sample_metadata.csv'
geneInfo = '/home/afmedinaa/Articulo/pywgcna/PyWGCNA_gene_metadata.csv'

pyWGCNA_papita = PyWGCNA.WGCNA(
     name='Solanum_tuberosum_Phureja',
     species='Solanum tuberosum Grupo Phureja',
     geneExpPath=geneExp,  # Ruta al archivo de expresión
     outputPath='/home/afmedinaa/Articulo/pywgcna/output_pywgcna',  # Carpeta para resultados
     level='transcript',
     figureType="png",
     save=True)
print(pyWGCNA_papita.geneExpr.to_df().head(16))

pyWGCNA_papita.preprocess()

pyWGCNA_papita.findModules()

pyWGCNA_papita.updateSampleInfo( 
    path='/home/afmedinaa/Articulo/pywgcna/PyWGCNA_sample_metadata.csv',
    sep=',')

pyWGCNA_papita.setMetadataColor('Genotype', {
    "MV6-17": "green",
    "MV6-39": "red",
    'MV6-43': 'blue',
    'Colombia': 'yellow',
    'Florblanca': 'orange'
})

pyWGCNA_papita.setMetadataColor('Stage', {
    'meristemo': 'purple',
    'floracion': 'violet',
    '25dias': 'plum'
})  


pyWGCNA_papita.updateGeneInfo(
    path='/home/afmedinaa/Articulo/pywgcna/PyWGCNA_gene_metadata.csv', 
    sep=',')    

pyWGCNA_papita.analyseWGCNA()

pyWGCNA_papita.saveWGCNA()
"""

# ============================================================
# PyWGCNA OPTIMIZADO
#
# OBJETIVOS:
# - Limitar RAM/CPU
# - Reducir block size
# - Mostrar resultados
# - Guardar logs
# - Evitar caídas
# - Analizar coexpresión ARNlnc/ARNc
# ============================================================

# ============================================================
# LIMITAR CPU/RAM
# IMPORTANTE:
# ejecutar ANTES de importar PyWGCNA
# ============================================================

import os

os.environ["OPENBLAS_NUM_THREADS"] = "4"
os.environ["OMP_NUM_THREADS"] = "4"
os.environ["MKL_NUM_THREADS"] = "4"
os.environ["NUMEXPR_NUM_THREADS"] = "4"
os.environ["VECLIB_MAXIMUM_THREADS"] = "4"
os.environ["BLIS_NUM_THREADS"] = "4"

print("================================================")
print("LIMITE DE HILOS ACTIVADO")
print("================================================")

# ============================================================
# LIBRERÍAS
# ============================================================

import PyWGCNA
import pandas as pd
import datetime

# ============================================================
# ARCHIVO LOG
# ============================================================

log_file = "/home/afmedinaa/Articulo/pywgcna/PyWGCNA_run.log"

log = open(log_file, "w")

def escribir(msg):

    print(msg)

    log.write(str(msg) + "\n")

    log.flush()

# ============================================================
# INICIO
# ============================================================

escribir("\n================================================")
escribir("INICIO PyWGCNA")
escribir("================================================")

escribir(datetime.datetime.now())

# ============================================================
# RUTAS
# ============================================================

geneExp = "/home/afmedinaa/Articulo/pywgcna/PyWGCNA_expression_matrix_filtrada.csv"

sampleInfo = "/home/afmedinaa/Articulo/pywgcna/PyWGCNA_sample_metadata.csv"

geneInfo = "/home/afmedinaa/Articulo/pywgcna/PyWGCNA_gene_metadata_filtrado.csv"

# ============================================================
# CREAR OBJETO WGCNA
# ============================================================

escribir("\n================================================")
escribir("CREANDO OBJETO WGCNA")
escribir("================================================")

pyWGCNA_papita = PyWGCNA.WGCNA(

    name='Solanum_tuberosum_Phureja',

    species='Solanum tuberosum Grupo Phureja',

    geneExpPath=geneExp,

    outputPath='output_pywgcna',

    level='transcript',

    figureType='png',

    save=True
)

escribir("Objeto WGCNA creado correctamente")

# ============================================================
# MOSTRAR MATRIZ
# ============================================================

escribir("\n================================================")
escribir("MATRIZ DE EXPRESIÓN")
escribir("================================================")

expr_preview = pyWGCNA_papita.geneExpr.to_df().head(10)

escribir(expr_preview)

# ============================================================
# CARGAR SAMPLE METADATA
# ============================================================

escribir("\n================================================")
escribir("CARGANDO SAMPLE METADATA")
escribir("================================================")

pyWGCNA_papita.updateSampleInfo(
    path=sampleInfo,
    sep=','
)

sample_df = pd.read_csv(sampleInfo)

escribir("Sample metadata cargado")

escribir(sample_df.head())

# ============================================================
# CARGAR GENE METADATA
# ============================================================

escribir("\n================================================")
escribir("CARGANDO GENE METADATA")
escribir("================================================")

pyWGCNA_papita.updateGeneInfo(
    path=geneInfo,
    sep=','
)

gene_df = pd.read_csv(geneInfo)

escribir("Gene metadata cargado")

escribir(gene_df.head())

# ============================================================
# PREPROCESS
# ============================================================

escribir("\n================================================")
escribir("PREPROCESS")
escribir("================================================")

pyWGCNA_papita.preprocess()

escribir("Preprocess completado")

escribir("\nGenes restantes:")

escribir(pyWGCNA_papita.datExpr.var.shape)

escribir("\nDimensión matriz:")

escribir(pyWGCNA_papita.datExpr.shape)

# ============================================================
# REDUCIR BLOCK SIZE
# ============================================================

escribir("\n================================================")
escribir("CONFIGURANDO BLOCK SIZE")
escribir("================================================")

pyWGCNA_papita.maxBlockSize = 300

escribir(f"maxBlockSize = {pyWGCNA_papita.maxBlockSize}")

# ============================================================
# CONFIGURAR COLORES
# ============================================================

escribir("\n================================================")
escribir("CONFIGURANDO COLORES")
escribir("================================================")

pyWGCNA_papita.setMetadataColor('Genotype', {

    "MV6-17": "green",
    "MV6-39": "red",
    "MV6-43": "blue",
    "Colombia": "yellow",
    "Florblanca": "orange"
})

pyWGCNA_papita.setMetadataColor('Stage', {

    "meristemo": "purple",
    "floracion": "violet",
    "25dias": "plum"
})

escribir("Colores configurados")

# ============================================================
# BUSCAR MÓDULOS
# ============================================================

escribir("\n================================================")
escribir("BUSCANDO MÓDULOS")
escribir("================================================")

pyWGCNA_papita.findModules()

escribir("\nMódulos encontrados:")

try:

    modulos = pyWGCNA_papita.datExpr.var['moduleColors'].value_counts()

    escribir(modulos)

except Exception as e:

    escribir("No fue posible imprimir módulos")

    escribir(e)

# ============================================================
# ANALYSE WGCNA
# ============================================================

escribir("\n================================================")
escribir("ANALYSE WGCNA")
escribir("================================================")

pyWGCNA_papita.analyseWGCNA()

escribir("Análisis completado")

# ============================================================
# MODULE EIGENGENES
# ============================================================

escribir("\n================================================")
escribir("MODULE EIGENGENES")
escribir("================================================")

try:

    escribir(pyWGCNA_papita.MEs.head())

except Exception as e:

    escribir("No fue posible imprimir eigengenes")

    escribir(e)

# ============================================================
# GUARDAR PROYECTO
# ============================================================

escribir("\n================================================")
escribir("GUARDANDO PROYECTO")
escribir("================================================")

pyWGCNA_papita.saveWGCNA()

escribir("Proyecto guardado correctamente")

# ============================================================
# FINAL
# ============================================================

escribir("\n================================================")
escribir("PROCESO FINALIZADO")
escribir("================================================")

escribir(datetime.datetime.now())

log.close()
