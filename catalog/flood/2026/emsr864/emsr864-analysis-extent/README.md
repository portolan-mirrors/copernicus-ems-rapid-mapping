# EMSR864 Flood in Portugal and Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR864](https://mapping.emergency.copernicus.eu/activations/EMSR864/), Flood in Portugal and Spain (Flood, Portugal): 154 features from 43 product package(s), AOI 01 Ermidas Sado, 02 Rio de Moinhos, 03 Salvaterra de Magos, 04 Leiria, 05 Coimbra, 06 Aveiro, 11 Barcelos, 12 Ponte de Lima, 13 Chaves, 14 Tomar, 15 Mertola, 17 Mira River, 18 Minho river, 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira. Rows by `source_layer`: imageFootprintA (111), areaOfInterestA (43). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR864. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR864] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr864-analysis-extent.parquet` (GeoParquet), `emsr864-analysis-extent.pmtiles` (tiles, layer `emsr864-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (111), `areaOfInterestA` (43) |
| `product_type` | `DEL` (133), `GRA` (21) |
| `obj_type` | `Image Footprint` (84), `<null>` (43), `Not Analysed - No data` (27) |
| `or_src_name` | `<null>` (43), `Sentinel-2` (25), `Sentinel-1` (22), `ESRI World Imagery` (14) |

## Provenance

From the EMS Rapid Mapping API record of EMSR864 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR864_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR864_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR864_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR864_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR864_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR864_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR864_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR864_AOI03_DEL_MONIT01_v2.zip`: AOI 03, Delineation, monitoring 1, version 2
- `EMSR864_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR864_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR864_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR864_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR864_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR864_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR864_AOI05_DEL_MONIT02_v1.zip`: AOI 05, Delineation, monitoring 2, version 1
- `EMSR864_AOI05_DEL_MONIT03_v1.zip`: AOI 05, Delineation, monitoring 3, version 1
- `EMSR864_AOI05_DEL_MONIT04_v1.zip`: AOI 05, Delineation, monitoring 4, version 1
- `EMSR864_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR864_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR864_AOI06_DEL_MONIT02_v1.zip`: AOI 06, Delineation, monitoring 2, version 1
- `EMSR864_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2
- `EMSR864_AOI11_DEL_MONIT01_v1.zip`: AOI 11, Delineation, monitoring 1, version 1
- `EMSR864_AOI11_DEL_PRODUCT_v1.zip`: AOI 11, Delineation, first product, version 1
- `EMSR864_AOI12_DEL_MONIT01_v1.zip`: AOI 12, Delineation, monitoring 1, version 1
- `EMSR864_AOI12_DEL_MONIT02_v1.zip`: AOI 12, Delineation, monitoring 2, version 1
- `EMSR864_AOI12_DEL_PRODUCT_v1.zip`: AOI 12, Delineation, first product, version 1
- `EMSR864_AOI13_DEL_MONIT01_v1.zip`: AOI 13, Delineation, monitoring 1, version 1
- `EMSR864_AOI13_DEL_MONIT02_v1.zip`: AOI 13, Delineation, monitoring 2, version 1
- `EMSR864_AOI13_DEL_PRODUCT_v1.zip`: AOI 13, Delineation, first product, version 1
- `EMSR864_AOI14_DEL_MONIT01_v1.zip`: AOI 14, Delineation, monitoring 1, version 1
- `EMSR864_AOI15_DEL_MONIT01_v1.zip`: AOI 15, Delineation, monitoring 1, version 1
- `EMSR864_AOI15_DEL_PRODUCT_v1.zip`: AOI 15, Delineation, first product, version 1
- `EMSR864_AOI17_DEL_MONIT01_v2.zip`: AOI 17, Delineation, monitoring 1, version 2
- `EMSR864_AOI17_DEL_MONIT02_v1.zip`: AOI 17, Delineation, monitoring 2, version 1
- `EMSR864_AOI17_DEL_PRODUCT_v2.zip`: AOI 17, Delineation, first product, version 2
- `EMSR864_AOI18_DEL_PRODUCT_v1.zip`: AOI 18, Delineation, first product, version 1
- `EMSR864_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR864_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR864_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR864_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR864_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR864_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR864_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-analysis-extent/collection.json).
