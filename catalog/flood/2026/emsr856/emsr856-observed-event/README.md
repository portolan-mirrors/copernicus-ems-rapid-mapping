# EMSR856 Flood in  Albania and Montenegro: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR856](https://mapping.emergency.copernicus.eu/activations/EMSR856/), Flood in  Albania and Montenegro (Flood, Albania, Montenegro; event 2026-01-06, activated 2026-01-09): 26,484 features from 19 product package(s), AOI 01 Velipoje, 02 Spiten, 03 Balldren, 04 Fusje-Mamurrass, 05 Durres, 06 Bishan, 07 Skadar Lake, 08 Seman River, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North, 13 Golubovci. Rows by `notation`: null on 11,360; Flooded area (12,057), Maximum flood extent (2,313), Flood trace (754). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR856. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR856] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr856-observed-event.parquet` (GeoParquet), `emsr856-observed-event.pmtiles` (tiles, layer `emsr856-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (11,360), `observedEventA` (8,279), `modelledEventA` (4,532), `maximumFloodExtentA` (2,313) |
| `product_type` | `DEL` (20,758), `GRA` (5,726) |
| `event_type` | `5-Flood` (15,124), `<null>` (11,360) |
| `obj_desc` | `Riverine flood` (14,855), `Estimated Flood Depth` (11,360), `Flash flood` (269) |
| `notation` | `Flooded area` (12,057), `<null>` (11,360), `Maximum flood extent` (2,313), `Flood trace` (754) |
| `det_method` | `Modelling` (18,205), `Semi-automatic extraction` (8,024), `Photo-interpretation` (255) |
| `dmg_src_name` | `Not Applicable` (18,205), `WorldView-2` (3,986), `Sentinel-1` (1,670), `Pleiades-1A-1B` (1,550) |
| `value` | `<null>` (15,124), `Below 0.50` (5,699), `0.50 to 1.00` (2,216), `1.00 to 2.00` (1,991) |

## Provenance

From the EMS Rapid Mapping API record of EMSR856 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-observed-event/collection.json).
