# Graph Report - Maria-Cacau-App  (2026-12-10)

## Corpus Check
- 244 files · ~25,119 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2322 nodes · 4498 edges · 183 communities (79 shown, 104 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 517 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0b80c8cd`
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
- Icon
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
- DataSourceError
- StorageHandler
- tokens/__init__.py
- deliveries/response/schema.json
- pre-merge.yml
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- ErrorModel
- DSButton
- _utils.py
- maria_cacau/features/sheets/data/repository.py
- maria_cacau/backend/data_source/_google_sheets.py
- DSButton
- AppCoordinator
- DSChart
- attributes
- HTTPRequest
- policies
- DSBlinkAnimation
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- HTTPResponseError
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
- DSDialog
- _TableModel
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py
- DeliveryView
- _SheetsGuard
- PaymentsRepository
- DSNotice
- DSStatCard
- maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py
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
- ErrorModel
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SheetsUseCase
- CacheStorage
- _Slot
- pull_request_template.md
- ._compute_widths
- flask
- DSDialog
- flask
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- maria_cacau/core/network/__init__.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- SheetsViewModel
- _TableView
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
- _line_height
- DSSectionHeader
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- AuthController
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- .get_by_date
- DeliveryView
- DeliveryViewModel
- _NavItemButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- DSTextView
- .get_by_period
- Summary
- CacheStorage
- _RowDelegate
- _SheetsViewModel
- DSBadge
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
7. `_NavItemButton` - 24 edges
8. `SheetsController` - 23 edges
9. `API` - 21 edges
10. `Icon` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `DeliveriesAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py
- `Responsabilidade das classes` --references--> `PaymentsPendentAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py
- `Responsabilidade das classes` --references--> `OrdersRepository`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/repository.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (183 total, 104 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.11
Nodes (15): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, DeliveriesSummary (+7 more)

### Community 3 - "Enum"
Cohesion: 0.20
Nodes (5): DSDialogIcon, DSDialogModel, DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.13
Nodes (4): clear_override(), configure(), override(), HTTPMethod

### Community 7 - "Icon"
Cohesion: 0.11
Nodes (7): DSEmptyState, _style_for(), _glyph(), IconLabel, Icon, IconSize, IconStyle

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.06
Nodes (17): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService (+9 more)

### Community 11 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 12 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 13 - "SheetCreateView"
Cohesion: 0.12
Nodes (3): DSDateInput, DSTextInput, SheetCreateView

### Community 15 - "table.py"
Cohesion: 0.36
Nodes (5): _band_style(), DSCellKind, DSTableCell, DSTableHeight, DSTableRow

### Community 18 - "DeliveryController"
Cohesion: 0.06
Nodes (15): HomeController, HomeFeaturesModel, HomeView, FeatureEvents, DeliveryModel, DeliveryViewData, DeliverySignals, DeliveryUseCase (+7 more)

### Community 27 - "API"
Cohesion: 0.12
Nodes (6): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (10): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary (+2 more)

### Community 35 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.10
Nodes (17): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, NetworkTimeoutError, NetworkUnavailableError (+9 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.13
Nodes (11): ColorTokens, _Palette, FontFamily, FontFamilyToken, load_fonts(), LayoutTokens, ShadowConfig, Shadows (+3 more)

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
Cohesion: 0.12
Nodes (8): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), AuthSignals

### Community 74 - "DSButton"
Cohesion: 0.13
Nodes (5): _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.11
Nodes (8): InvalidDateFormatError, _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges()

### Community 77 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.16
Nodes (3): UnexpectedSheetStructureError, handle_api(), _SheetsViewModel

### Community 78 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 79 - "AppCoordinator"
Cohesion: 0.10
Nodes (6): AppCoordinator, MenuHandler, MainWindow, AppEvent, _Observability, main()

### Community 80 - "DSChart"
Cohesion: 0.15
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPRequest"
Cohesion: 0.09
Nodes (15): Auth — `/auth`, Backend, Como funciona, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`, BackendServer (+7 more)

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "HTTPResponseError"
Cohesion: 0.11
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.22
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 93 - "call"
Cohesion: 0.15
Nodes (7): BackendServer, ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call(), entity(), HTTPResponse

### Community 94 - "OrderMapper"
Cohesion: 0.09
Nodes (7): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService, DateFormat, to_datetime(), normalize_decimal()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 96 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.12
Nodes (6): DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSLabel, DSTextView

### Community 97 - "AuthRepository"
Cohesion: 0.10
Nodes (4): SecurityStorage, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "DSSidebar"
Cohesion: 0.11
Nodes (4): DSSidebar, _make_divider(), DSNavGroup, DSNavItem

### Community 102 - "sheets/presentation/controller.py"
Cohesion: 0.13
Nodes (3): _EventBus, FeatureEvents, FeatureEvents

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "DSDialog"
Cohesion: 0.22
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 107 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 109 - "_SheetsGuard"
Cohesion: 0.17
Nodes (5): CredentialsFileNotFoundError, CredentialsFormatError, InvalidCredentialsError, InvalidDateRangeError, _SheetsGuard

### Community 110 - "PaymentsRepository"
Cohesion: 0.11
Nodes (8): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 111 - "DSNotice"
Cohesion: 0.06
Nodes (5): DSNotice, _rgba(), DSDot, DSStatusBar, DSStatusType

### Community 113 - "maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py"
Cohesion: 0.28
Nodes (6): ProductsSummary, ProductsViewData, SummaryUseCase, _products_lines(), SummaryViewModel, Responsabilidade das classes

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (3): DeliveryModel, AuthUseCase, DeliveryUseCase

### Community 117 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.12
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 119 - "DSContainer"
Cohesion: 0.16
Nodes (3): _css_color(), DSContainer, DSContainerStyle

### Community 120 - "unexpected_error"
Cohesion: 0.22
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 121 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "SummaryView"
Cohesion: 0.20
Nodes (8): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, DaySummary, OrderDetail, ProductCount, _to_sorted_counts()

### Community 123 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 126 - "SheetsUseCase"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "._compute_widths"
Cohesion: 0.20
Nodes (3): _Header, _header_font(), _header_height()

### Community 131 - "flask"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 133 - "flask"
Cohesion: 0.21
Nodes (3): connect(), disconnect(), AuthService

### Community 136 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.27
Nodes (3): clear_override(), configure(), override()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.13
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 142 - "_line_height"
Cohesion: 0.22
Nodes (4): _line_height(), _row_height(), _text_width(), _wrapped_height()

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 147 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 148 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 149 - "Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 150 - ".get_by_date"
Cohesion: 0.14
Nodes (4): get_deliveries(), to_response(), get_payments_pendent(), get_orders()

### Community 154 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 157 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 158 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 164 - "DSBadge"
Cohesion: 0.13
Nodes (6): _CapCenteredLabel, _DotWidget, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 754 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **104 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DataSourceProtocol` connect `DataSourceProtocol` to `.get_by_date`, `Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._