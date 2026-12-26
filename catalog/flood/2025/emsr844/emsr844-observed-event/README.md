# EMSR844 Flood in Viet Nam: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR844](https://mapping.emergency.copernicus.eu/activations/EMSR844/), Flood in Viet Nam (Flood, Viet Nam): 8,988 features from 3 product package(s), AOI 01 Quang Chau. Rows by `source_layer`: floodDepthA (6,797), modelledEventA (1,091), maximumFloodExtentA (590), and 1 more values (510 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR844. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR844] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr844-observed-event.parquet` (GeoParquet), `emsr844-observed-event.pmtiles` (tiles, layer `emsr844-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (6,797), `modelledEventA` (1,091), `maximumFloodExtentA` (590), `observedEventA` (510) |
| `product_type` | `DEL` (8,988) |
| `event_type` | `<null>` (6,797), `5-Flood` (2,191) |
| `obj_desc` | `Estimated Flood Depth` (6,797), `Riverine flood` (2,191) |
| `notation` | `<null>` (6,797), `Flooded area` (1,601), `Maximum flood extent` (590) |
| `det_method` | `Modelling` (8,478), `Semi-automatic extraction` (510) |
| `dmg_src_name` | `Not Applicable` (8,478), `COSMO-SkyMed` (251), `Sentinel-2` (146), `ICEYE` (113) |
| `value` | `2.00 to 4.00` (2,692), `<null>` (2,191), `1.00 to 2.00` (1,659), `Below 0.50` (1,357) |

## Provenance

From the EMS Rapid Mapping API record of EMSR844 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR844_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR844_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR844_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr844/emsr844-observed-event/collection.json).
