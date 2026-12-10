# Graph Report - Maria-Cacau-App  (2026-12-10)

## Corpus Check
- 227 files · ~22,359 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2139 nodes · 4095 edges · 173 communities (81 shown, 92 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 500 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `86b50300`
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
- DeliveryController
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- API
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- properties
- maria_cacau/backend/data_source/errors/_errors.py
- StorageHandler
- tokens/__init__.py
- deliveries/response/schema.json
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- ErrorModel
- DSButton
- _utils.py
- SheetModel
- maria_cacau/backend/data_source/__init__.py
- maria_cacau/core/observability.py
- summary/service.py
- DSChart
- attributes
- maria_cacau/core/network/__init__.py
- SummaryView
- call
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- ErrorModel
- _Band
- maria_cacau/backend/_server.py
- DSLabel
- .pre_login
- OrderMapper
- evidence-check.yml
- maria_cacau/design_system/components/__init__.py
- AuthRepository
- code-standardize.yml
- SheetsController
- SummaryView
- HTTPResponseError
- maria_cacau/features/sheets/data/repository.py
- payments/response/schema.json
- maria_cacau/design_system/components/__init__.py
- _TableModel
- AppCoordinator
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py
- DeliveryView
- DSBadge
- PaymentsRepository
- _handler.py
- DSStatCard
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- _SheetsGuard
- DSButton
- SheetCreateView
- DeliveryView
- HTTPResponse
- StatusBarController
- maria_cacau/core/network/_config.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- BackendError
- SecurityStorage
- SheetsUseCase
- CacheStorage
- _Slot
- pull_request_template.md
- maria_cacau/features/auth/presentation/viewmodel.py
- _TableView
- DSDialog
- maria_cacau/backend/features/auth/route.py
- maria_cacau/backend/features/sheet/route.py
- pyqt6_qtwidgets
- Maria-Cacau-Contagem/maria_cacau/design_system/components/buttons/states.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- .get_by_date
- Backend
- SummaryViewModel
- CacheStorage
- .json
- _SheetsViewModel
- Delivery
- DSTextView
- Maria Cacau — App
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
7. `SheetsController` - 23 edges
8. `API` - 21 edges
9. `DSChart` - 20 edges
10. `DataSourceError` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Como funciona` --references--> `LocalClient`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_client.py
- `Como funciona` --references--> `HTTPRequest`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_request.py
- `Como funciona` --references--> `HTTPResponse`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_response.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (173 total, 92 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.13
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, OrderDetail (+4 more)

### Community 3 - "Enum"
Cohesion: 0.27
Nodes (4): DSDialogIcon, DSDialogModel, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 7 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService, ErrorModel

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 9 - "DataSourceProtocol"
Cohesion: 0.06
Nodes (8): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService, _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 12 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 13 - "SheetCreateView"
Cohesion: 0.12
Nodes (3): DSDateInput, DSTextInput, SheetCreateView

### Community 14 - "DSTable"
Cohesion: 0.12
Nodes (3): _cell_text(), DSTable, _row_height()

### Community 15 - "table.py"
Cohesion: 0.15
Nodes (12): _band_style(), _header_font(), _header_height(), _line_height(), _RowDelegate, _text_width(), _wrapped_height(), DSCellKind (+4 more)

### Community 16 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "DeliveryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 27 - "API"
Cohesion: 0.12
Nodes (4): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (10): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary (+2 more)

### Community 35 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.12
Nodes (16): ApiQuotaExceededError, ApiUnexpectedResponseError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError, NetworkUnavailableError, PrewarmFailedError (+8 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.10
Nodes (15): ColorTokens, _Palette, with_alpha(), FontFamily, FontFamilyToken, load_fonts(), Icon, IconSize (+7 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.23
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 72 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 73 - "ErrorModel"
Cohesion: 0.20
Nodes (6): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok(), unexpected_error()

### Community 74 - "DSButton"
Cohesion: 0.09
Nodes (6): DSLoadingHandler, _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.19
Nodes (5): date_range(), DateFormat, to_datetime(), to_dicts(), to_ranges()

### Community 76 - "SheetModel"
Cohesion: 0.13
Nodes (6): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsViewModel

### Community 77 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.13
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 79 - "summary/service.py"
Cohesion: 0.09
Nodes (7): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService, DateFormat, to_datetime(), normalize_decimal()

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.23
Nodes (3): NetworkEvent, track(), HTTPRequest

### Community 83 - "SummaryView"
Cohesion: 0.06
Nodes (22): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail, ProductCount (+14 more)

### Community 84 - "call"
Cohesion: 0.21
Nodes (4): DeliveriesAPI, DisconnectAuthAPI, PaymentsPendentAPI, OrdersRepository

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "_Band"
Cohesion: 0.15
Nodes (3): _Band, _Header, _pad_left()

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 92 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSSectionHeader, DSLabel, LabelStyle

### Community 93 - ".pre_login"
Cohesion: 0.18
Nodes (4): ConnectAuthAPI, AuthRepository, AppInitUseCase, call()

### Community 94 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 95 - "evidence-check.yml"
Cohesion: 0.13
Nodes (14): secrets, uses, jobs, evidence, name, on, pull_request, workflow_dispatch (+6 more)

### Community 96 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.10
Nodes (6): DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSLabel, DSTextView

### Community 97 - "AuthRepository"
Cohesion: 0.18
Nodes (4): ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "HTTPResponseError"
Cohesion: 0.19
Nodes (4): ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.22
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 106 - "AppCoordinator"
Cohesion: 0.09
Nodes (7): AppCoordinator, MenuHandler, MainWindow, HomeController, HomeFeaturesModel, HomeView, main()

### Community 107 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py"
Cohesion: 0.14
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 109 - "DSBadge"
Cohesion: 0.30
Nodes (3): _cap_height_shift(), DSBadge, DSBadgeStyle

### Community 110 - "PaymentsRepository"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 111 - "_handler.py"
Cohesion: 0.20
Nodes (3): InvalidDateRangeError, _is_valid_date(), normalize_date()

### Community 112 - "DSStatCard"
Cohesion: 0.12
Nodes (3): DSStatCard, DSContainer, DSContainerStyle

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.14
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 116 - "_SheetsGuard"
Cohesion: 0.11
Nodes (7): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, InvalidDateFormatError, SheetIdInvalidError, _SheetsGuard

### Community 120 - "HTTPResponse"
Cohesion: 0.25
Nodes (3): HTTPClientContract, LocalClient, HTTPResponse

### Community 121 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), get_client(), override(), NetworkNotConfiguredError

### Community 123 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 124 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Card, Como testar, Evidências, Notas para o review, Overview

### Community 133 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.18
Nodes (3): connect(), disconnect(), AuthService

### Community 134 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.24
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 135 - "pyqt6_qtwidgets"
Cohesion: 0.12
Nodes (4): _EventBus, AuthSignals, FeatureEvents, SheetsSignals

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.17
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 140 - "AuthController"
Cohesion: 0.15
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 142 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 148 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 150 - ".get_by_date"
Cohesion: 0.14
Nodes (4): get_deliveries(), to_response(), get_payments_pendent(), get_orders()

### Community 154 - "Backend"
Cohesion: 0.15
Nodes (9): Auth — `/auth`, Backend, Como funciona, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`, BackendServer (+1 more)

### Community 155 - "SummaryViewModel"
Cohesion: 0.18
Nodes (5): CpfValidationSignals, DeliverySignals, SummarySignals, _products_lines(), SummaryViewModel

### Community 161 - ".json"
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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 689 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `.pre_login` to `.json`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `call`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `connect()` connect `connect` to `.log`, `SummaryView`, `AuthController`, `DataSourceProtocol`, `DeliveryView`, `SheetCreateView`, `DSButton`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._