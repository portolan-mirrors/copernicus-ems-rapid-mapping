# EMSR783 Flood in Scotland, United Kingdom: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR783](https://mapping.emergency.copernicus.eu/activations/EMSR783/), Flood in Scotland, United Kingdom (Flood, United Kingdom): 18 features from 5 product package(s), AOI 01 Aviemore, 03 Crieff, 04 Aberfoyle. Rows by `source_layer`: imageFootprintA (13), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR783. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR783] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr783-analysis-extent.parquet` (GeoParquet), `emsr783-analysis-extent.pmtiles` (tiles, layer `emsr783-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (13), `areaOfInterestA` (5) |
| `product_type` | `DEL` (18) |
| `obj_type` | `Image Footprint` (10), `<null>` (5), `Not Analysed - No data` (3) |
| `or_src_name` | `<null>` (5), `Sentinel-2` (5), `Sentinel-1` (3), `RCM` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR783 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR783_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR783_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR783_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3
- `EMSR783_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR783_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr783/emsr783-analysis-extent/collection.json).
