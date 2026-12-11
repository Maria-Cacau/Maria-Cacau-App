# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 267 files · ~30,452 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2618 nodes · 5265 edges · 204 communities (83 shown, 121 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 550 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `21d1daf8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- from_response
- Enum
- SheetsRepository
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- DSSelectorBase
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- DSSidebar
- SheetCreateView
- DSTable
- AuthController
- DSChart
- SecurityStorage
- DeliveryController
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- API
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- CpfValidationController
- properties
- DataSourceError
- StorageHandler
- tokens/__init__.py
- deliveries/response/schema.json
- pre-merge.yml
- maria_cacau/backend/features/auth/route.py
- summary/service.py
- DSInputGroup
- _handler.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- DSSelectInput
- DSChart
- attributes
- HTTPRequest
- policies
- DSBlinkAnimation
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- maria_cacau/core/network/__init__.py
- _Band
- maria_cacau/backend/_server.py
- call
- DeliveryView
- DSContainer
- OrderMapper
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- connect
- code-standardize.yml
- SheetsController
- SummaryView
- strings.py
- maria_cacau/design_system/components/__init__.py
- payments/response/schema.json
- ErrorModel
- DSTableColumn
- BackendError
- DSInputBase
- DeliveryView
- DSTabs
- AppCoordinator
- DSStatusType
- DSButton
- sheets/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- unexpected_error
- SummaryView
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/presentation/controller.py
- SheetCreateView
- DSContainer
- unexpected_error
- DSSegmented
- StatusBarController
- ErrorModel
- maria_cacau/core/network/_config.py
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- NetworkError
- _Slot
- pull_request_template.md
- DSAreaInput
- CacheStorage
- DSDialog
- DSTextInput
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- StatusBarController
- wrapper
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- DSStatCard
- _SheetsViewModel
- SheetsViewModel
- .get_by_period
- MenuHandler
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- SummaryViewModel
- DSSelectorOption
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- maria_cacau/backend/features/sheet/route.py
- flask
- _NavItemButton
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- DSDateInput
- Backend
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- AuthRepository
- call
- v6/components/__init__.py
- ._compute_widths
- _TableView
- DSBadge
- .json
- _SheetsViewModel
- AuthUseCase
- DSInputMask
- DSTextView
- Maria Cacau — App
- _DateEdit
- ._refresh_content_widths
- deliveries/response/example.json
- _Palette
- payments/response/example.json
- ._build_view
- HomeFeaturesModel
- Delivery
- maria-cacau
- MainWindow
- maria_cacau/features/__init__.py
- dates.py
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
- DSTextInput
- typing

## God Nodes (most connected - your core abstractions)
1. `DSSelectorBase` - 48 edges
2. `DSTable` - 34 edges
3. `DSInputBase` - 30 edges
4. `DSInputStyle` - 29 edges
5. `DSSegmented` - 29 edges
6. `SheetModel` - 29 edges
7. `ErrorModel` - 27 edges
8. `DSInputGroup` - 25 edges
9. `DataSourceError` - 24 edges
10. `OrderMapper` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Como funciona` --references--> `HTTPRequest`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_request.py
- `Responsabilidade das classes` --references--> `DeliveriesAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (204 total, 121 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - ".log"
Cohesion: 0.13
Nodes (3): connect(), DeliveryController, SummaryController

### Community 2 - "from_response"
Cohesion: 0.15
Nodes (11): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, OrderDetail, PendentOrder (+3 more)

### Community 3 - "Enum"
Cohesion: 0.20
Nodes (5): DSDialogIcon, DSDialogModel, DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.19
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 9 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.11
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 15 - "AuthController"
Cohesion: 0.15
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 18 - "DeliveryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 27 - "API"
Cohesion: 0.14
Nodes (4): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "CpfValidationController"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.10
Nodes (13): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, InvalidCredentialsError (+5 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.11
Nodes (14): paint_chevron(), _calendar_qss(), _make_divider(), ColorTokens, qss_color(), with_alpha(), FontFamily, FontFamilyToken (+6 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 73 - "summary/service.py"
Cohesion: 0.13
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 74 - "DSInputGroup"
Cohesion: 0.06
Nodes (7): DSLoadingHandler, _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth, DSInputGroup

### Community 75 - "_handler.py"
Cohesion: 0.12
Nodes (7): _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges()

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 77 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 78 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 79 - "DSSelectInput"
Cohesion: 0.20
Nodes (3): _Combo, DSSelectInput, DSSelectOption

### Community 80 - "DSChart"
Cohesion: 0.14
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPRequest"
Cohesion: 0.21
Nodes (4): HTTPClientContract, NetworkEvent, track(), HTTPRequest

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.15
Nodes (7): Como funciona, LocalClient, ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, HTTPResponse

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 92 - "call"
Cohesion: 0.16
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, NoCachedCredentialsError, call()

### Community 94 - "DSContainer"
Cohesion: 0.11
Nodes (7): DSEmptyState, _style_for(), _glyph(), IconLabel, Icon, IconSize, IconStyle

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 100 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.10
Nodes (8): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSDateInput, DSLabel, DSTextView

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.20
Nodes (6): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok(), unexpected_error()

### Community 105 - "DSTableColumn"
Cohesion: 0.17
Nodes (3): _RowDelegate, _TableModel, DSTableColumn

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInputBase"
Cohesion: 0.11
Nodes (5): DSInputBase, _DSInputFrame, DSDateInput, _to_qdate(), DSInputStyle

### Community 110 - "AppCoordinator"
Cohesion: 0.12
Nodes (6): AppCoordinator, BackendServer, configure(), AppEvent, _Observability, main()

### Community 111 - "DSStatusType"
Cohesion: 0.07
Nodes (4): DSNotice, DSDot, DSStatusBar, DSStatusType

### Community 113 - "sheets/presentation/controller.py"
Cohesion: 0.24
Nodes (3): _EventBus, FeatureEvents, SheetsSignals

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 116 - "SummaryView"
Cohesion: 0.05
Nodes (23): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail (+15 more)

### Community 120 - "unexpected_error"
Cohesion: 0.17
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 122 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 124 - "maria_cacau/core/network/_config.py"
Cohesion: 0.14
Nodes (4): clear_override(), get_client(), override(), NetworkNotConfiguredError

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.13
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, normalize_decimal()

### Community 126 - "SheetsUseCase"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 127 - "NetworkError"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "DSAreaInput"
Cohesion: 0.14
Nodes (4): _AreaEdit, _check_mode(), DSAreaInput, DSSizeMode

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "wrapper"
Cohesion: 0.16
Nodes (9): NetworkTimeoutError, NetworkUnavailableError, SheetAccessDeniedError, SheetNotFoundError, TokenExpiredError, handle_api(), wrapper(), handle_sheet_setup() (+1 more)

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.14
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 143 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 147 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 148 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 151 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 154 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 158 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 159 - "AuthRepository"
Cohesion: 0.12
Nodes (5): AppSession, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.08
Nodes (9): DSSectionHeader, DSLabel, DSNavGroup, DSNavItem, _check_mode(), DSCellKind, DSTableCell, DSTableRow (+1 more)

### Community 162 - "._compute_widths"
Cohesion: 0.19
Nodes (4): _header_font(), _pad_left(), _text_width(), _wrapped_height()

### Community 164 - "DSBadge"
Cohesion: 0.17
Nodes (5): _CapCenteredLabel, DSBadge, DSBadgeStyle, DSBadgeSize, TypographyToken

### Community 165 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 168 - "DSInputMask"
Cohesion: 0.07
Nodes (10): DSMaskHandler, DSMaskable, ComposedSpec, CurrencySpec, DigitSpec, DSInputMask, _format_currency(), _format_pattern() (+2 more)

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 179 - "._build_view"
Cohesion: 0.17
Nodes (4): _Header, _header_height(), _line_height(), _row_height()

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 199 - "maria_cacau/features/__init__.py"
Cohesion: 0.17
Nodes (4): HomeController, HomeFeaturesModel, HomeView, asset()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 815 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **121 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSSelectorBase` connect `DSSelectorBase` to `v6/components/__init__.py`, `.keyPressEvent`, `.paintEvent`, `._index_at`, `DSTabs`, `DSSelectorOption`, `DSSegmented`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `call` to `SheetsRepository`, `.json`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `NetworkError`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13438735177865613 - nodes in this community are weakly interconnected._
- **Why does `HTTPResponseError` connect `NetworkError` to `call`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._