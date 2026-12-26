# EMSR706 Flood in northern France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR706](https://mapping.emergency.copernicus.eu/activations/EMSR706/), Flood in northern France (Flood, France): 152 features from 16 product package(s), AOI 01 Calais, 02 Desvres, 03 Lumbres, 04 Nordausques, 05 Wormhout, 07 Montreuil-sur-Mer. Rows by `source_layer`: imageFootprintA (136), areaOfInterestA (16). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR706. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR706] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr706-analysis-extent.parquet` (GeoParquet), `emsr706-analysis-extent.pmtiles` (tiles, layer `emsr706-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (136), `areaOfInterestA` (16) |
| `product_type` | `DEL` (149), `FEP` (3) |
| `obj_type` | `Not Analysed` (96), `Image Footprint` (36), `<null>` (16), `Not Analysed - No data` (4) |
| `or_src_name` | `SPOT-6-7` (97), `Sentinel-2` (20), `<null>` (16), `COSMO-SkyMed` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR706 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR706_AOI01_DEL_PRODUCT_v4.zip`: AOI 01, Delineation, first product, version 4
- `EMSR706_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR706_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR706_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR706_AOI03_DEL_MONIT01_v3.zip`: AOI 03, Delineation, monitoring 1, version 3
- `EMSR706_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR706_AOI04_DEL_MONIT01_v2.zip`: AOI 04, Delineation, monitoring 1, version 2
- `EMSR706_AOI04_DEL_MONIT02_v2.zip`: AOI 04, Delineation, monitoring 2, version 2
- `EMSR706_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR706_AOI05_DEL_MONIT01_v2.zip`: AOI 05, Delineation, monitoring 1, version 2
- `EMSR706_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR706_AOI07_DEL_MONIT01_v2.zip`: AOI 07, Delineation, monitoring 1, version 2
- `EMSR706_AOI07_DEL_MONIT02_v2.zip`: AOI 07, Delineation, monitoring 2, version 2
- `EMSR706_AOI07_DEL_MONIT03_v2.zip`: AOI 07, Delineation, monitoring 3, version 2
- `EMSR706_AOI07_DEL_MONIT04_v2.zip`: AOI 07, Delineation, monitoring 4, version 2
- `EMSR706_AOI07_DEL_PRODUCT_v2.zip`: AOI 07, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr706/emsr706-analysis-extent/collection.json).
