# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 260 files · ~28,685 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2514 nodes · 4981 edges · 201 communities (85 shown, 116 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 532 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cd879f05`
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
- StatusBarView
- SheetCreateView
- DSTable
- AuthViewModel
- DSChart
- SecurityStorage
- maria_cacau/design_system/components/alerts/dialog.py
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- API
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- properties
- DataSourceError
- StorageHandler
- tokens/__init__.py
- deliveries/response/schema.json
- pre-merge.yml
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSAreaInput
- DSButton
- _utils.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- _SheetsViewModel
- maria_cacau/backend/features/auth/route.py
- DSNotice
- DSChart
- attributes
- HTTPResponse
- policies
- DSBlinkAnimation
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- maria_cacau/core/network/__init__.py
- _Band
- maria_cacau/backend/_server.py
- DSLabel
- DeliveryController
- DSContainer
- OrderMapper
- connect
- code-standardize.yml
- SheetsController
- SummaryView
- DSSidebar
- maria_cacau/features/home/sub_features/summary/presentation/view.py
- payments/response/schema.json
- ErrorModel
- _TableModel
- BackendError
- DSInputBase
- DeliveryView
- DSTabs
- AppCoordinator
- DSStatusType
- DSStatCard
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- maria_cacau/design_system/components/__init__.py
- SummaryView
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/presentation/controller.py
- SheetCreateView
- Icon
- unexpected_error
- DeliveryView
- StatusBarController
- maria_cacau/backend/features/sheet/route.py
- CacheStorage
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- NetworkError
- _Slot
- pull_request_template.md
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- CacheStorage
- DSDialog
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- pyqt6_qtwidgets
- summary/service.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- _SheetsGuard
- utils/__init__.py
- ._apply_row_heights
- .get_by_period
- maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- DSButton
- maria_cacau/design_system/components/chart/chart_widget.py
- .initialize
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSLoadingHandler
- StatusBarController
- _NavItemButton
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- DSComboBox
- Backend
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- AuthRepository
- .pre_login
- v6/components/__init__.py
- NetworkError
- _TableView
- DSBadge
- API
- .get_by_date
- DSSectionHeader
- DSInputValidator
- SummaryViewModel
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- Maria Cacau — App
- _DateEdit
- _Palette
- sheets/presentation/controller.py
- deliveries/response/example.json
- _RowDelegate
- payments/response/example.json
- DeliveriesService
- _Header
- HomeFeaturesModel
- Delivery
- maria-cacau
- DSGroupBox
- HTTPResponse
- maria_cacau/features/home/sub_features/delivery/domain/signals.py

## God Nodes (most connected - your core abstractions)
1. `DSSelectorBase` - 48 edges
2. `DSTable` - 34 edges
3. `DSSegmented` - 29 edges
4. `SheetModel` - 29 edges
5. `ErrorModel` - 27 edges
6. `DataSourceError` - 24 edges
7. `OrderMapper` - 24 edges
8. `HTTPResponse` - 24 edges
9. `DSInputStyle` - 24 edges
10. `_NavItemButton` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Como funciona` --references--> `HTTPResponse`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_response.py
- `Responsabilidade das classes` --references--> `DeliveriesAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (201 total, 116 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 2 - "from_response"
Cohesion: 0.13
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, OrderDetail (+4 more)

### Community 3 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.10
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.14
Nodes (3): clear_override(), configure(), override()

### Community 7 - "DSSelectorBase"
Cohesion: 0.05
Nodes (3): DSSelectorBase, DSSegmented, DSSegmentedStyle

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.12
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 13 - "SheetCreateView"
Cohesion: 0.13
Nodes (3): DSDateInput, DSTextInput, SheetCreateView

### Community 16 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 27 - "API"
Cohesion: 0.10
Nodes (5): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.06
Nodes (15): AppEvent, _Observability, FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController (+7 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.12
Nodes (15): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, InvalidCredentialsError, NetworkTimeoutError, NetworkUnavailableError (+7 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.13
Nodes (11): DSSelectorOption, ColorTokens, FontFamily, FontFamilyToken, load_fonts(), LayoutTokens, ShadowConfig, Shadows (+3 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 73 - "DSAreaInput"
Cohesion: 0.14
Nodes (3): _AreaEdit, DSAreaInput, DSHeightMode

### Community 74 - "DSButton"
Cohesion: 0.13
Nodes (5): _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.19
Nodes (5): date_range(), DateFormat, to_datetime(), to_dicts(), to_ranges()

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.23
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 78 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.13
Nodes (5): DataSourceNotReadyError, connect(), disconnect(), AuthService, check_connection()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPResponse"
Cohesion: 0.31
Nodes (4): Como funciona, HTTPClientContract, LocalClient, HTTPRequest

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.24
Nodes (3): clear_override(), configure(), override()

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 92 - "DSLabel"
Cohesion: 0.13
Nodes (4): DSLabel, _make_divider(), with_alpha(), LabelStyle

### Community 94 - "DSContainer"
Cohesion: 0.15
Nodes (4): _css_color(), DSContainer, DSContainerStyle, _style_for()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (10): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, PaymentItem (+2 more)

### Community 97 - "connect"
Cohesion: 0.20
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "DSSidebar"
Cohesion: 0.11
Nodes (3): DSSidebar, DSNavGroup, DSNavItem

### Community 102 - "maria_cacau/features/home/sub_features/summary/presentation/view.py"
Cohesion: 0.16
Nodes (3): DSDialog, DSDateInput, DSTextView

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.11
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 106 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInputBase"
Cohesion: 0.08
Nodes (9): DSInputBase, _DSInputFrame, _calendar_qss(), DSDateInput, _to_qdate(), DSInputStyle, DSTextInput, DSInputType (+1 more)

### Community 110 - "AppCoordinator"
Cohesion: 0.20
Nodes (3): AppCoordinator, BackendServer, main()

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.36
Nodes (5): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer

### Community 115 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.23
Nodes (4): DSDialogIcon, DSDialogModel, DSTextInput, DSLabel

### Community 116 - "SummaryView"
Cohesion: 0.06
Nodes (23): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail (+15 more)

### Community 119 - "Icon"
Cohesion: 0.11
Nodes (6): DSEmptyState, _glyph(), IconLabel, Icon, IconSize, IconStyle

### Community 120 - "unexpected_error"
Cohesion: 0.17
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 122 - "StatusBarController"
Cohesion: 0.05
Nodes (11): MainWindow, MenuHandler, MainWindow, AuthController, AuthView, HomeController, HomeFeaturesModel, HomeView (+3 more)

### Community 123 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.24
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.13
Nodes (5): handle_api(), PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 126 - "SheetsUseCase"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 127 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 132 - "DSDialog"
Cohesion: 0.19
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.11
Nodes (5): Order, PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 135 - "pyqt6_qtwidgets"
Cohesion: 0.11
Nodes (3): _EventBus, FeatureEvents, AuthSignals

### Community 136 - "summary/service.py"
Cohesion: 0.12
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.17
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 138 - "Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 139 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.22
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 140 - "_SheetsGuard"
Cohesion: 0.11
Nodes (8): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard, normalize_date()

### Community 141 - "utils/__init__.py"
Cohesion: 0.27
Nodes (3): DateFormat, to_datetime(), normalize_decimal()

### Community 142 - "._apply_row_heights"
Cohesion: 0.17
Nodes (4): _header_font(), _pad_left(), _text_width(), _wrapped_height()

### Community 143 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 145 - "GoogleSheetsDataSource"
Cohesion: 0.14
Nodes (3): GoogleSheetsDataSource, fetch(), _SheetsViewModel

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_orders()

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.12
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 158 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 159 - "AuthRepository"
Cohesion: 0.13
Nodes (4): AppSession, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 160 - ".pre_login"
Cohesion: 0.15
Nodes (7): BackendServer, ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call(), entity(), HTTPResponse

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.36
Nodes (5): _band_style(), DSCellKind, DSTableCell, DSTableHeight, DSTableRow

### Community 162 - "NetworkError"
Cohesion: 0.25
Nodes (3): HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 164 - "DSBadge"
Cohesion: 0.10
Nodes (6): _CapCenteredLabel, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize, DSDot

### Community 165 - "API"
Cohesion: 0.36
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "_RowDelegate"
Cohesion: 0.20
Nodes (4): _line_height(), _row_height(), _RowDelegate, DSTableColumn

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 199 - "HTTPResponse"
Cohesion: 0.19
Nodes (4): get_client(), ErrorMessages, HTTPResponseError, HTTPResponse

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 798 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **116 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `.pre_login` to `SheetsRepository`, `API`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `NetworkError`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `SummaryView`, `DeliveryView`, `AuthController`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSSegmented` connect `DSSelectorBase` to `v6/components/__init__.py`, `tokens/__init__.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._