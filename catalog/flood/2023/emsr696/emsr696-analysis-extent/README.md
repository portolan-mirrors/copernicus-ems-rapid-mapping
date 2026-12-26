# EMSR696 Flood in Libya: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR696](https://mapping.emergency.copernicus.eu/activations/EMSR696/), Flood in Libya (Flood, Libya; event 2023-09-11, activated 2023-09-12): 97 features from 6 product package(s), AOI 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah. Rows by `source_layer`: imageFootprintA (91), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR696. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR696] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr696-analysis-extent.parquet` (GeoParquet), `emsr696-analysis-extent.pmtiles` (tiles, layer `emsr696-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (91), `areaOfInterestA` (6) |
| `product_type` | `GRA` (97) |
| `obj_type` | `Not Analysed` (77), `Image Footprint` (14), `<null>` (6) |
| `or_src_name` | `Pleiades-1A-1B` (42), `GeoEye-1` (32), `WorldView-2` (12), `<null>` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR696 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-analysis-extent/collection.json).
