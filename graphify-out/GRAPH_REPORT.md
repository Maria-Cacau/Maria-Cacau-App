# Graph Report - Maria-Cacau-App  (2026-12-10)

## Corpus Check
- 238 files · ~24,503 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2274 nodes · 4408 edges · 188 communities (81 shown, 107 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 514 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d15f3666`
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
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- connect
- StatusBarController
- SheetCreateView
- DSTable
- table.py
- DSChart
- SecurityStorage
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- HTTPMethod
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- properties
- DataSourceError
- StorageHandler
- tokens/__init__.py
- deliveries/response/schema.json
- pre-merge.yml
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- ErrorModel
- DSButton
- _utils.py
- SheetModel
- maria_cacau/backend/data_source/__init__.py
- API
- AppCoordinator
- DSChart
- attributes
- HTTPRequest
- policies
- Backend
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- maria_cacau/core/network/__init__.py
- _Band
- maria_cacau/backend/_server.py
- DSLabel
- call
- OrderMapper
- OrderMapper
- maria_cacau/design_system/components/__init__.py
- AuthRepository
- code-standardize.yml
- SheetsController
- SummaryView
- DSSidebar
- sheets/presentation/controller.py
- payments/response/schema.json
- maria_cacau/features/__init__.py
- _TableModel
- SummaryController
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py
- DeliveryView
- _SheetsGuard
- PaymentsRepository
- DSNotice
- DSStatCard
- maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- SummaryView
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- SheetCreateView
- DSContainer
- unexpected_error
- StatusBarController
- SummaryView
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- BackendError
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SheetsUseCase
- CacheStorage
- _Slot
- pull_request_template.md
- .get_by_date
- flask
- DSDialog
- flask
- sidebar.py
- pyqt6_qtwidgets
- DSDateInput
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- DeliveryController
- _TableView
- AuthController
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py
- DSSectionHeader
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- maria_cacau/features/auth/presentation/viewmodel.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- to_response
- DeliveryView
- DeliveryViewModel
- _NavItemButton
- AuthUseCase
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- DSTextView
- Summary
- DeliveriesAPI
- CacheStorage
- _RowDelegate
- _SheetsViewModel
- DSBadge
- .json
- Delivery
- DeliveriesService
- Maria Cacau — App
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- deliveries/response/example.json
- payments/response/example.json
- HomeFeaturesModel
- maria-cacau

## God Nodes (most connected - your core abstractions)
1. `DSTable` - 34 edges
2. `SheetModel` - 29 edges
3. `ErrorModel` - 27 edges
4. `DataSourceError` - 24 edges
5. `OrderMapper` - 24 edges
6. `HTTPResponse` - 24 edges
7. `_NavItemButton` - 24 edges
8. `SheetsController` - 23 edges
9. `API` - 21 edges
10. `Icon` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Como funciona` --references--> `HTTPResponse`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_response.py
- `Responsabilidade das classes` --references--> `DeliveriesAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py
- `Responsabilidade das classes` --references--> `PaymentsPendentAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (188 total, 107 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.18
Nodes (7): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, http_error()

### Community 3 - "Enum"
Cohesion: 0.20
Nodes (5): DSDialogIcon, DSDialogModel, DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 5 - "AuthController"
Cohesion: 0.14
Nodes (4): connect(), AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.13
Nodes (4): clear_override(), configure(), override(), HTTPMethod

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 9 - "DataSourceProtocol"
Cohesion: 0.06
Nodes (8): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService, _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 12 - "StatusBarController"
Cohesion: 0.10
Nodes (4): StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 15 - "table.py"
Cohesion: 0.19
Nodes (11): _band_style(), _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height(), DSCellKind, DSTableCell (+3 more)

### Community 18 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.18
Nodes (9): Services, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.06
Nodes (15): AppEvent, _Observability, FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController (+7 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.15
Nodes (12): ApiQuotaExceededError, ApiUnexpectedResponseError, DataSourceError, NetworkTimeoutError, NetworkUnavailableError, PrewarmFailedError, SheetAccessDeniedError, SheetNotFoundError (+4 more)

### Community 68 - "StorageHandler"
Cohesion: 0.12
Nodes (3): StorageHandler, SecurityStorage, NoCachedCredentialsError

### Community 69 - "tokens/__init__.py"
Cohesion: 0.13
Nodes (12): ColorTokens, _Palette, FontFamily, FontFamilyToken, load_fonts(), IconStyle, LayoutTokens, ShadowConfig (+4 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 73 - "ErrorModel"
Cohesion: 0.10
Nodes (8): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel

### Community 74 - "DSButton"
Cohesion: 0.07
Nodes (8): DSButton, DSButtonState, DSLoadingHandler, _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.19
Nodes (5): date_range(), DateFormat, to_datetime(), to_dicts(), to_ranges()

### Community 76 - "SheetModel"
Cohesion: 0.15
Nodes (6): AppSession, AppInitUseCase, RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository

### Community 77 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.08
Nodes (9): UnexpectedSheetStructureError, handle_api(), _is_valid_date(), PaymentCols, ProductCols, SheetCols, SheetTabs, normalize_date() (+1 more)

### Community 78 - "API"
Cohesion: 0.36
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 79 - "AppCoordinator"
Cohesion: 0.10
Nodes (5): MainWindow, AppCoordinator, MenuHandler, MainWindow, main()

### Community 80 - "DSChart"
Cohesion: 0.15
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPRequest"
Cohesion: 0.13
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, configure(), NetworkEvent, track(), HTTPRequest

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 84 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (10): API, clear_override(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError (+2 more)

### Community 90 - "_Band"
Cohesion: 0.16
Nodes (3): _Band, _Header, _pad_left()

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 93 - "call"
Cohesion: 0.21
Nodes (3): ConnectAuthAPI, AuthRepository, AppInitUseCase

### Community 94 - "OrderMapper"
Cohesion: 0.09
Nodes (7): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService, DateFormat, to_datetime(), normalize_decimal()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 96 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.12
Nodes (7): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSLabel, DSTextView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 102 - "sheets/presentation/controller.py"
Cohesion: 0.25
Nodes (3): _EventBus, FeatureEvents, SheetsSignals

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "maria_cacau/features/__init__.py"
Cohesion: 0.18
Nodes (4): HomeController, HomeFeaturesModel, HomeView, asset()

### Community 106 - "SummaryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, SummarySignals, SummaryController

### Community 107 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 109 - "_SheetsGuard"
Cohesion: 0.12
Nodes (6): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetIdInvalidError, _SheetsGuard

### Community 110 - "PaymentsRepository"
Cohesion: 0.12
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 111 - "DSNotice"
Cohesion: 0.12
Nodes (3): DSNotice, _rgba(), DSStatusType

### Community 113 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.19
Nodes (5): CredentialsFileCorruptedError, CredentialsFormatError, DataSourceNotReadyError, InvalidCredentialsError, check_connection()

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.15
Nodes (5): DeliveriesSummary, DeliveryCount, DeliveryModel, PendentOrder, DeliveryUseCase

### Community 119 - "DSContainer"
Cohesion: 0.09
Nodes (6): _css_color(), DSContainer, DSContainerStyle, DSEmptyState, _style_for(), IconSize

### Community 120 - "unexpected_error"
Cohesion: 0.17
Nodes (3): SheetModel, SheetsUseCase, SheetsViewModel

### Community 121 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "SummaryView"
Cohesion: 0.13
Nodes (14): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, DaySummary, OrderDetail, ProductCount, ProductsSummary (+6 more)

### Community 123 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 124 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 125 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 131 - "flask"
Cohesion: 0.24
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 133 - "flask"
Cohesion: 0.18
Nodes (3): connect(), disconnect(), AuthService

### Community 134 - "sidebar.py"
Cohesion: 0.31
Nodes (3): _make_divider(), DSNavGroup, with_alpha()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.17
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 140 - "AuthController"
Cohesion: 0.13
Nodes (4): FeatureEvents, AuthSignals, AuthController, AuthView

### Community 142 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py"
Cohesion: 0.32
Nodes (3): CpfValidationSignals, DeliverySignals, SummarySignals

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 148 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 149 - "Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 150 - "to_response"
Cohesion: 0.20
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_orders()

### Community 153 - "_NavItemButton"
Cohesion: 0.09
Nodes (4): _glyph(), IconLabel, _NavItemButton, Icon

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.20
Nodes (7): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, _products_lines(), SummaryViewModel

### Community 158 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 164 - "DSBadge"
Cohesion: 0.13
Nodes (6): _CapCenteredLabel, _DotWidget, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

### Community 166 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 167 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 735 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **107 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `SheetsRepository` to `CacheStorage`, `.json`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `API`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`, `call`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSSidebar` connect `DSSidebar` to `sidebar.py`, `table.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `AuthController` be split into smaller, more focused modules?**
  _Cohesion score 0.1437908496732026 - nodes in this community are weakly interconnected._