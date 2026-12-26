# EMSR861 Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`, `notAnalysedA`) of the Copernicus EMS Rapid Mapping activation [EMSR861](https://mapping.emergency.copernicus.eu/activations/EMSR861/), Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Flood, Spain, Portugal): 193 features from 56 product package(s), AOI 01 Cordoba, 02 Granada, 03 Mengibar, 04 Villacarrillo, 05 Coimbra, 07 Xinzo de Limia, 12 Jerez de la Frontera, 13 La Linea de la Concepcion, 14 Sevilla, 15 Marchena, 17 Badajoz, 18 Don Benito, 19 Piedrabuena, 20 Areeiras de Limia, 22 Cartajima, 23 Grazalema, 24 Jimera de Libar, 25 Alcala del Valle, 26 Coria, 27 Rio Tietar, 28 Huelva, 29 San Juan de Puerto, 30 Facinas, 31 Antequera, 32 Cadiz, 33 Benalup Casas Viejas. Rows by `source_layer`: imageFootprintA (131), areaOfInterestA (56), notAnalysedA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR861. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR861] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr861-analysis-extent.parquet` (GeoParquet), `emsr861-analysis-extent.pmtiles` (tiles, layer `emsr861-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (131), `areaOfInterestA` (56), `notAnalysedA` (6) |
| `product_type` | `DEL` (170), `GRA` (19), `FEP` (4) |
| `obj_type` | `Image Footprint` (110), `<null>` (56), `Not Analysed - No data` (21), `Not Analysed` (6) |
| `or_src_name` | `<null>` (56), `Sentinel-2` (43), `Sentinel-1` (41), `ICEYE` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR861 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR861_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR861_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR861_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR861_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR861_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR861_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR861_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR861_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR861_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR861_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR861_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR861_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1
- `EMSR861_AOI07_DEL_MONIT02_v1.zip`: AOI 07, Delineation, monitoring 2, version 1
- `EMSR861_AOI07_DEL_MONIT03_v1.zip`: AOI 07, Delineation, monitoring 3, version 1
- `EMSR861_AOI07_DEL_PRODUCT_v2.zip`: AOI 07, Delineation, first product, version 2
- `EMSR861_AOI12_DEL_MONIT02_v2.zip`: AOI 12, Delineation, monitoring 2, version 2
- `EMSR861_AOI12_DEL_MONIT03_v2.zip`: AOI 12, Delineation, monitoring 3, version 2
- `EMSR861_AOI12_DEL_MONIT04_v2.zip`: AOI 12, Delineation, monitoring 4, version 2
- `EMSR861_AOI12_DEL_MONIT05_v2.zip`: AOI 12, Delineation, monitoring 5, version 2
- `EMSR861_AOI12_DEL_PRODUCT_v1.zip`: AOI 12, Delineation, first product, version 1
- `EMSR861_AOI12_FEP_PRODUCT_v2.zip`: AOI 12, First Estimate, first product, version 2
- `EMSR861_AOI13_DEL_MONIT01_v1.zip`: AOI 13, Delineation, monitoring 1, version 1
- `EMSR861_AOI13_DEL_MONIT02_v2.zip`: AOI 13, Delineation, monitoring 2, version 2
- `EMSR861_AOI13_DEL_MONIT03_v1.zip`: AOI 13, Delineation, monitoring 3, version 1
- `EMSR861_AOI13_DEL_MONIT04_v2.zip`: AOI 13, Delineation, monitoring 4, version 2
- `EMSR861_AOI13_DEL_PRODUCT_v1.zip`: AOI 13, Delineation, first product, version 1
- `EMSR861_AOI13_FEP_PRODUCT_v1.zip`: AOI 13, First Estimate, first product, version 1
- `EMSR861_AOI14_DEL_MONIT01_v1.zip`: AOI 14, Delineation, monitoring 1, version 1
- `EMSR861_AOI14_DEL_MONIT02_v1.zip`: AOI 14, Delineation, monitoring 2, version 1
- `EMSR861_AOI14_DEL_PRODUCT_v1.zip`: AOI 14, Delineation, first product, version 1
- `EMSR861_AOI15_DEL_MONIT01_v1.zip`: AOI 15, Delineation, monitoring 1, version 1
- `EMSR861_AOI15_DEL_MONIT02_v1.zip`: AOI 15, Delineation, monitoring 2, version 1
- `EMSR861_AOI15_DEL_PRODUCT_v1.zip`: AOI 15, Delineation, first product, version 1
- `EMSR861_AOI17_DEL_MONIT01_v1.zip`: AOI 17, Delineation, monitoring 1, version 1
- `EMSR861_AOI17_DEL_PRODUCT_v1.zip`: AOI 17, Delineation, first product, version 1
- `EMSR861_AOI18_DEL_MONIT01_v2.zip`: AOI 18, Delineation, monitoring 1, version 2
- `EMSR861_AOI18_DEL_PRODUCT_v1.zip`: AOI 18, Delineation, first product, version 1
- `EMSR861_AOI19_DEL_PRODUCT_v1.zip`: AOI 19, Delineation, first product, version 1
- `EMSR861_AOI20_DEL_MONIT01_v1.zip`: AOI 20, Delineation, monitoring 1, version 1
- `EMSR861_AOI20_DEL_PRODUCT_v1.zip`: AOI 20, Delineation, first product, version 1
- `EMSR861_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR861_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR861_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR861_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1
- `EMSR861_AOI26_DEL_MONIT01_v1.zip`: AOI 26, Delineation, monitoring 1, version 1
- `EMSR861_AOI26_DEL_MONIT02_v1.zip`: AOI 26, Delineation, monitoring 2, version 1
- `EMSR861_AOI26_DEL_MONIT03_v1.zip`: AOI 26, Delineation, monitoring 3, version 1
- `EMSR861_AOI26_DEL_PRODUCT_v2.zip`: AOI 26, Delineation, first product, version 2
- `EMSR861_AOI27_DEL_MONIT01_v1.zip`: AOI 27, Delineation, monitoring 1, version 1
- `EMSR861_AOI27_DEL_PRODUCT_v1.zip`: AOI 27, Delineation, first product, version 1
- `EMSR861_AOI28_DEL_PRODUCT_v1.zip`: AOI 28, Delineation, first product, version 1
- `EMSR861_AOI29_DEL_PRODUCT_v1.zip`: AOI 29, Delineation, first product, version 1
- `EMSR861_AOI30_DEL_PRODUCT_v1.zip`: AOI 30, Delineation, first product, version 1
- `EMSR861_AOI31_DEL_PRODUCT_v3.zip`: AOI 31, Delineation, first product, version 3
- `EMSR861_AOI32_DEL_PRODUCT_v3.zip`: AOI 32, Delineation, first product, version 3
- `EMSR861_AOI33_DEL_PRODUCT_v1.zip`: AOI 33, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-analysis-extent/collection.json).
