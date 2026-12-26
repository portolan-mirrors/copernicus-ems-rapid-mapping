# EMSR866 Flood in New Aquitaine, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR866](https://mapping.emergency.copernicus.eu/activations/EMSR866/), Flood in New Aquitaine, France (Flood, France; event 2026-02-12, activated 2026-02-11): 46 features from 13 product package(s), AOI 01 Cognac, 02 Libourne, 03 Bergerac, 04 Perigueux, 05 Angouleme, 06 Bordeaux, 07 Fumel. Rows by `source_layer`: imageFootprintA (33), areaOfInterestA (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR866. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR866] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr866-analysis-extent.parquet` (GeoParquet), `emsr866-analysis-extent.pmtiles` (tiles, layer `emsr866-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (33), `areaOfInterestA` (13) |
| `product_type` | `DEL` (46) |
| `obj_type` | `Image Footprint` (28), `<null>` (13), `Not Analysed - No data` (5) |
| `or_src_name` | `Sentinel-2` (15), `Sentinel-1` (14), `<null>` (13), `TerraSAR-X` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR866 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr866/emsr866-analysis-extent/collection.json).
