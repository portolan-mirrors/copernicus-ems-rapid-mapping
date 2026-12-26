# EMSR793 Tropical Cyclone JUDE in Mozambique: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR793](https://mapping.emergency.copernicus.eu/activations/EMSR793/), Tropical Cyclone JUDE in Mozambique (Storm, Mozambique): 18 features from 4 product package(s), AOI 01 Monapo, 02 Mogincual. Rows by `source_layer`: imageFootprintA (14), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR793. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR793] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr793-analysis-extent.parquet` (GeoParquet), `emsr793-analysis-extent.pmtiles` (tiles, layer `emsr793-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (14), `areaOfInterestA` (4) |
| `product_type` | `DEL` (18) |
| `obj_type` | `Image Footprint` (12), `<null>` (4), `Not Analysed - No data` (2) |
| `or_src_name` | `Sentinel-2` (8), `COSMO-SkyMed Second Generation` (5), `<null>` (4), `Not Applicable` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR793 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR793_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR793_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR793_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR793_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr793/emsr793-analysis-extent/collection.json).
