# EMSR866 Flood in New Aquitaine, France: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR866](https://mapping.emergency.copernicus.eu/activations/EMSR866/), Flood in New Aquitaine, France (Flood, France): 219,993 features from 13 product package(s), AOI 01 Cognac, 02 Libourne, 03 Bergerac, 04 Perigueux, 05 Angouleme, 06 Bordeaux, 07 Fumel. Rows by `source_layer`: floodDepthA (132,506), modelledEventA (44,598), maximumFloodExtentA (24,899), and 1 more values (17,990 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR866. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR866] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr866-observed-event.parquet` (GeoParquet), `emsr866-observed-event.pmtiles` (tiles, layer `emsr866-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (132,506), `modelledEventA` (44,598), `maximumFloodExtentA` (24,899), `observedEventA` (17,990) |
| `product_type` | `DEL` (219,993) |
| `event_type` | `<null>` (132,506), `5-Flood` (87,487) |
| `obj_desc` | `Estimated Flood Depth` (132,506), `Riverine flood` (87,487) |
| `notation` | `<null>` (132,506), `Flooded area` (62,790), `Maximum flood extent` (24,697) |
| `det_method` | `Modelling` (202,003), `Semi-automatic extraction` (17,990) |
| `dmg_src_name` | `Not Applicable` (202,003), `Sentinel-1` (10,384), `TerraSAR-X` (5,413), `RADARSAT-2` (1,374) |
| `value` | `<null>` (87,487), `Below 0.50` (57,310), `0.50 to 1.00` (21,501), `2.00 to 4.00` (21,356) |

## Provenance

From the EMS Rapid Mapping API record of EMSR866 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR866_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR866_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR866_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR866_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR866_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR866_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR866_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR866_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR866_AOI05_DEL_MONIT01_v2.zip`: AOI 05, Delineation, monitoring 1, version 2
- `EMSR866_AOI05_DEL_PRODUCT_v3.zip`: AOI 05, Delineation, first product, version 3
- `EMSR866_AOI06_DEL_MONIT01_v3.zip`: AOI 06, Delineation, monitoring 1, version 3
- `EMSR866_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR866_AOI07_DEL_MONIT01_v2.zip`: AOI 07, Delineation, monitoring 1, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr866/emsr866-observed-event/collection.json).
