# EMSR757 Flood in March, Morava Basins, Slovakia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR757](https://mapping.emergency.copernicus.eu/activations/EMSR757/), Flood in March, Morava Basins, Slovakia (Flood, Slovakia): 19 features from 5 product package(s), AOI 01 Morava, 02 Myjava. Rows by `source_layer`: imageFootprintA (14), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR757. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR757] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr757-analysis-extent.parquet` (GeoParquet), `emsr757-analysis-extent.pmtiles` (tiles, layer `emsr757-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (14), `areaOfInterestA` (5) |
| `product_type` | `DEL` (19) |
| `obj_type` | `Image Footprint` (10), `<null>` (5), `Not Analysed - No data` (4) |
| `or_src_name` | `Sentinel-2` (6), `COSMO-SkyMed Second Generation` (5), `<null>` (5), `RADARSAT-2` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR757 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR757_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR757_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR757_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR757_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR757_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr757/emsr757-analysis-extent/collection.json).
