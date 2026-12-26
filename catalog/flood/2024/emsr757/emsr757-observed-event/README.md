# EMSR757 Flood in March, Morava Basins, Slovakia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR757](https://mapping.emergency.copernicus.eu/activations/EMSR757/), Flood in March, Morava Basins, Slovakia (Flood, Slovakia): 30,085 features from 5 product package(s), AOI 01 Morava, 02 Myjava. Rows by `source_layer`: floodDepthA (21,360), maximumFloodExtentA (4,644), observedEventA (4,081). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR757. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR757] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr757-observed-event.parquet` (GeoParquet), `emsr757-observed-event.pmtiles` (tiles, layer `emsr757-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (21,360), `maximumFloodExtentA` (4,644), `observedEventA` (4,081) |
| `product_type` | `DEL` (30,085) |
| `event_type` | `<null>` (21,360), `5-Flood` (8,725) |
| `obj_desc` | `Estimated Flood Depth` (21,360), `Riverine flood` (8,725) |
| `notation` | `<null>` (21,360), `Maximum flood extent` (4,644), `Flooded area` (4,036), `Flood trace` (45) |
| `det_method` | `Semi-automatic extraction` (30,040), `Photo-interpretation` (45) |
| `dmg_src_name` | `Not Applicable` (18,559), `COSMO-SkyMed Second Generation` (9,980), `RADARSAT-2` (1,386), `Sentinel-1` (115) |
| `value` | `<null>` (8,725), `Below 0.50` (7,562), `0.50 - 1.00` (4,449), `2.00 - 4.00` (3,436) |

## Provenance

From the EMS Rapid Mapping API record of EMSR757 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR757_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR757_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR757_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR757_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR757_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr757/emsr757-observed-event/collection.json).
