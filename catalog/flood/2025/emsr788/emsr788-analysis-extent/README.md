# EMSR788 Flood in Ille-et-Vilaine, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR788](https://mapping.emergency.copernicus.eu/activations/EMSR788/), Flood in Ille-et-Vilaine, France (Flood, France; event 2025-01-30, activated 2025-01-29): 89 features from 24 product package(s), AOI 01 Ille-et-vilaine, 02 Rennes, 03 Bruz, 04 Guichen, 05 Guipry-messac, 06 Redon. Rows by `source_layer`: imageFootprintA (65), areaOfInterestA (24). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR788. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR788] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr788-analysis-extent.parquet` (GeoParquet), `emsr788-analysis-extent.pmtiles` (tiles, layer `emsr788-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (65), `areaOfInterestA` (24) |
| `product_type` | `DEL` (89) |
| `obj_type` | `Image Footprint` (48), `<null>` (24), `Not Analysed - No data` (17) |
| `or_src_name` | `<null>` (24), `PAZ-1` (12), `Sentinel-2` (10), `ESRI World Imagery` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR788 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr788/emsr788-analysis-extent/collection.json).
