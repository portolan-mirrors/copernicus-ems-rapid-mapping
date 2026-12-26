# EMSR742 Storm in Latvia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `maximumFloodExtentA`, `floodDepthA`) of the Copernicus EMS Rapid Mapping activation [EMSR742](https://mapping.emergency.copernicus.eu/activations/EMSR742/), Storm in Latvia (Storm, Latvia): 1,893 features from 4 product package(s), AOI 01 Jelgava, 03 Bauska. Rows by `notation`: null on 503; Maximum flood extent (595), Flooded area (524), Flood trace (271). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR742. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR742] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr742-observed-event.parquet` (GeoParquet), `emsr742-observed-event.pmtiles` (tiles, layer `emsr742-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (795), `maximumFloodExtentA` (595), `floodDepthA` (503) |
| `product_type` | `DEL` (1,470), `GRA` (423) |
| `event_type` | `5-Flood` (1,390), `<null>` (503) |
| `obj_desc` | `Riverine flood` (1,390), `Estimated Flood Depth` (503) |
| `notation` | `Maximum flood extent` (595), `Flooded area` (524), `<null>` (503), `Flood trace` (271) |
| `det_method` | `Semi-automatic extraction` (1,470), `Photo-interpretation` (423) |
| `dmg_src_name` | `Not Applicable` (1,098), `GeoEye-1` (423), `COSMO-SkyMed` (353), `ICEYE` (19) |
| `value` | `<null>` (1,390), `Below 0.50` (332), `0.50 - 1.00` (62), `1.00 - 2.00` (42) |

## Provenance

From the EMS Rapid Mapping API record of EMSR742 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR742_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR742_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR742_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR742_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr742/emsr742-observed-event/collection.json).
