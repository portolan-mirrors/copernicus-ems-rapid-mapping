# EMSR864 Flood in Portugal and Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR864](https://mapping.emergency.copernicus.eu/activations/EMSR864/), Flood in Portugal and Spain (Flood, Portugal; event 2026-02-03, activated 2026-02-03): 154 features from 43 product package(s), AOI 01 Ermidas Sado, 02 Rio de Moinhos, 03 Salvaterra de Magos, 04 Leiria, 05 Coimbra, 06 Aveiro, 11 Barcelos, 12 Ponte de Lima, 13 Chaves, 14 Tomar, 15 Mertola, 17 Mira River, 18 Minho river, 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira. Rows by `source_layer`: imageFootprintA (111), areaOfInterestA (43). Read [AGENTS.md](AGENTS.md) for the values and a query.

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

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-analysis-extent/collection.json).
