# EMSR758 Flood in Galati and Vaslui counties, Romania: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR758](https://mapping.emergency.copernicus.eu/activations/EMSR758/), Flood in Galati and Vaslui counties, Romania (Flood, Romania): 8 features from 3 product package(s), AOI 03 Pechea. Rows by `source_layer`: imageFootprintA (5), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR758. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR758] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr758-analysis-extent.parquet` (GeoParquet), `emsr758-analysis-extent.pmtiles` (tiles, layer `emsr758-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (5), `areaOfInterestA` (3) |
| `product_type` | `DEL` (6), `FEP` (2) |
| `obj_type` | `Image Footprint` (5), `<null>` (3) |
| `or_src_name` | `<null>` (3), `Sentinel-2` (2), `Sentinel-1` (1), `COSMO-SkyMed Second Generation` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR758 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR758_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR758_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR758_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr758/emsr758-analysis-extent/collection.json).
