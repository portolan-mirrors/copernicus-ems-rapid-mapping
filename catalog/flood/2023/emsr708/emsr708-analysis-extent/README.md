# EMSR708 Flood in Belgium: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR708](https://mapping.emergency.copernicus.eu/activations/EMSR708/), Flood in Belgium (Flood, Belgium): 26 features from 8 product package(s), AOI 01 Westhoek, 02 Kachtem, 03 Moorsele Wevelgem. Rows by `source_layer`: imageFootprintA (18), areaOfInterestA (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR708. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR708] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr708-analysis-extent.parquet` (GeoParquet), `emsr708-analysis-extent.pmtiles` (tiles, layer `emsr708-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (18), `areaOfInterestA` (8) |
| `product_type` | `DEL` (26) |
| `obj_type` | `Image Footprint` (16), `<null>` (8), `Not Analysed - No data` (2) |
| `or_src_name` | `<null>` (8), `Sentinel-1` (5), `Sentinel-2` (4), `ESRI World Imagery` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR708 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR708_AOI01_DEL_MONIT01_v3.zip`: AOI 01, Delineation, monitoring 1, version 3
- `EMSR708_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR708_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR708_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3
- `EMSR708_AOI02_DEL_MONIT01_v3.zip`: AOI 02, Delineation, monitoring 1, version 3
- `EMSR708_AOI03_DEL_MONIT01_v3.zip`: AOI 03, Delineation, monitoring 1, version 3
- `EMSR708_AOI03_DEL_MONIT02_v3.zip`: AOI 03, Delineation, monitoring 2, version 3
- `EMSR708_AOI03_DEL_PRODUCT_v3.zip`: AOI 03, Delineation, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr708/emsr708-analysis-extent/collection.json).
