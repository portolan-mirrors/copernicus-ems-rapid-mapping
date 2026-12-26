# EMSR845 Flood in Mexico: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR845](https://mapping.emergency.copernicus.eu/activations/EMSR845/), Flood in Mexico (Flood, Mexico): 5,632 features from 4 product package(s), AOI 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa, 06 Alamo Tuxpan. Rows by `source_layer`: floodDepthA (3,694), observedEventA (1,068), modelledEventA (870). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR845. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR845] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr845-observed-event.parquet` (GeoParquet), `emsr845-observed-event.pmtiles` (tiles, layer `emsr845-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (3,694), `observedEventA` (1,068), `modelledEventA` (870) |
| `product_type` | `DEL` (5,079), `GRA` (553) |
| `event_type` | `<null>` (3,694), `5-Flood` (1,878), `6-Mass Movement` (60) |
| `obj_desc` | `Estimated Flood Depth` (3,694), `Riverine flood` (1,597), `Flash flood` (281), `Landslide` (60) |
| `notation` | `<null>` (3,694), `Flooded area` (1,721), `Flood trace` (157), `Not Applicable` (60) |
| `det_method` | `Modelling` (4,564), `Semi-automatic extraction` (654), `Photo-interpretation` (414) |
| `dmg_src_name` | `Not Applicable` (4,564), `Sentinel-1` (515), `Legion` (383), `GeoEye-1` (170) |
| `value` | `<null>` (1,938), `Below 0.50` (1,239), `Above 4.00` (1,068), `0.50 to 1.00` (536) |

## Provenance

From the EMS Rapid Mapping API record of EMSR845 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR845_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR845_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR845_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR845_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-observed-event/collection.json).
