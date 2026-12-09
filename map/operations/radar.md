<!-- Generated file — do not edit; regenerated with the SDK. -->

# Radar — operations

Accessor: `client.radar` · Source: `alphaai/apis/radar.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.radar.get_radar_snapshot

- **Route**: `GET /api/signals/snapshot/`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_radar_snapshot(*, window: WindowGetRadarSnapshotOrStr | None = None, scope: ScopeGetRadarSnapshotOrStr | None = None, market: MarketGetRadarSnapshotOrStr | None = None, ticker: str | None = None, tickers: str | None = None, search: str | None = None, sort: Sort2GetRadarSnapshotOrStr | None = None, order: OrderGetRadarSnapshotOrStr | None = None, sentiment: Sentiment1GetRadarSnapshotOrStr | None = None, min_z: float | None = None, limit: int | None = 50, offset: int | None = 0, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `window` — query · `scope` — query · `market` — query · `ticker` — query · `tickers` — query · `search` — query · `sort` — query · `order` — query · `sentiment` — query · `min_z` — query · `limit` — query · `offset` — query · `cursor` — query
- **Returns (parsed)**: `SnapshotPreviewDto`
- **Returns (raw)**: `ApiResult[SnapshotPreviewDto, GetRadarSnapshotErrorBody]`
- **Error**: `GetRadarSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 409, 429, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `WindowGetRadarSnapshotOrStr` | `alphaai/models/enums/window_get_radar_snapshot.py` |
| `ScopeGetRadarSnapshotOrStr` | `alphaai/models/enums/scope_get_radar_snapshot.py` |
| `MarketGetRadarSnapshotOrStr` | `alphaai/models/enums/market_get_radar_snapshot.py` |
| `Sort2GetRadarSnapshotOrStr` | `alphaai/models/enums/sort2_get_radar_snapshot.py` |
| `OrderGetRadarSnapshotOrStr` | `alphaai/models/enums/order_get_radar_snapshot.py` |
| `Sentiment1GetRadarSnapshotOrStr` | `alphaai/models/enums/sentiment1_get_radar_snapshot.py` |
| `SnapshotPreviewDto` | `alphaai/models/snapshot_preview_dto.py` |
| `GetRadarSnapshotErrorBody` | `alphaai/errors/get_radar_snapshot_error.py` |

