# EMSR856 Flood in  Albania and Montenegro: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`, `notAnalysedA`) of the Copernicus EMS Rapid Mapping activation [EMSR856](https://mapping.emergency.copernicus.eu/activations/EMSR856/), Flood in  Albania and Montenegro (Flood, Albania, Montenegro; event 2026-01-06, activated 2026-01-09): 62 features from 19 product package(s), AOI 01 Velipoje, 02 Spiten, 03 Balldren, 04 Fusje-Mamurrass, 05 Durres, 06 Bishan, 07 Skadar Lake, 08 Seman River, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North, 13 Golubovci. Rows by `source_layer`: imageFootprintA (42), areaOfInterestA (19), notAnalysedA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR856. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR856] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr856-analysis-extent.parquet` (GeoParquet), `emsr856-analysis-extent.pmtiles` (tiles, layer `emsr856-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (42), `areaOfInterestA` (19), `notAnalysedA` (1) |
| `product_type` | `DEL` (34), `GRA` (28) |
| `obj_type` | `Image Footprint` (38), `<null>` (19), `Not Analysed - No data` (4), `Not Analysed` (1) |
| `or_src_name` | `<null>` (19), `Sentinel-2` (10), `WorldView-2` (9), `ESRI World Imagery` (9) |

## Provenance

From the EMS Rapid Mapping API record of EMSR856 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-analysis-extent/collection.json).
