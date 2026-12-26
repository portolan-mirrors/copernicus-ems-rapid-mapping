# EMSR871 Flood in Abruzzo, Molise and Basilicata regions, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR871](https://mapping.emergency.copernicus.eu/activations/EMSR871/), Flood in Abruzzo, Molise and Basilicata regions, Italy (Flood, Italy; event 2026-03-31, activated 2026-04-01): 2,796 features from 11 product package(s), AOI 01 Romualdi, 02 Montero di Bisaccia, 03 San Paolo di Civitate, 04 Pisticci. Rows by `notation`: null on 1,188; Flooded area (1,281), Maximum flood extent (225), Flood trace (102). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR871. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR871] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr871-observed-event.parquet` (GeoParquet), `emsr871-observed-event.pmtiles` (tiles, layer `emsr871-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,188), `observedEventA` (1,015), `modelledEventA` (368), `maximumFloodExtentA` (225) |
| `product_type` | `DEL` (2,360), `GRA` (402), `FEP` (34) |
| `event_type` | `5-Flood` (1,608), `<null>` (1,188) |
| `obj_desc` | `Riverine flood` (1,608), `Estimated Flood Depth` (1,188) |
| `notation` | `Flooded area` (1,281), `<null>` (1,188), `Maximum flood extent` (225), `Flood trace` (102) |
| `det_method` | `Modelling` (1,781), `Semi-automatic extraction` (901), `Photo-interpretation` (114) |
| `dmg_src_name` | `Not Applicable` (1,781), `Sentinel-1` (365), `Legion` (299), `TerraSAR-X` (248) |
| `value` | `<null>` (1,608), `Below 0.50` (805), `0.50 to 1.00` (277), `1.00 to 2.00` (90) |

## Provenance

From the EMS Rapid Mapping API record of EMSR871 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-observed-event/collection.json).
