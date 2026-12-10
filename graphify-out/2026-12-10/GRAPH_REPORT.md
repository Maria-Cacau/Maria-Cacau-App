# Graph Report - Maria-Cacau-App  (2026-12-10)

## Corpus Check
- 256 files · ~27,729 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2462 nodes · 4849 edges · 201 communities (86 shown, 115 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 528 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `89b4aaa5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- from_response
- Enum
- SheetsRepository
- AuthView
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- DSSelectorBase
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- connect
- StatusBarController
- SheetCreateView
- DSTable
- maria_cacau/features/auth/presentation/controller.py
- DSChart
- SecurityStorage
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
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
- maria_cacau/core/error/__init__.py
- DSButton
- _utils.py
- maria_cacau/features/__init__.py
- _SheetsViewModel
- DeliveryController
- DSSegmented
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
- SummaryView
- DSContainer
- OrderMapper
- DSButton
- sheets/presentation/controller.py
- code-standardize.yml
- SheetsController
- SummaryView
- DSSidebar
- maria_cacau/design_system/components/__init__.py
- payments/response/schema.json
- ErrorModel
- _TableModel
- BackendError
- DSInput
- DeliveryView
- DSTabs
- coordinator.py
- DSStatusType
- DSStatCard
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- SheetCreateView
- Icon
- unexpected_error
- MenuHandler
- StatusBarController
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- CacheStorage
- utils/__init__.py
- SheetsUseCase
- SummaryController
- _Slot
- pull_request_template.md
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- CacheStorage
- DSDialog
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- pyqt6_qtwidgets
- summary/service.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- OrdersSummaryRepository
- maria_cacau/backend/data_source/__init__.py
- _SheetsGuard
- ._apply_row_heights
- DSDateInput
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DeliveryView
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- _NavItemButton
- .get_by_date
- SummaryViewModel
- DSTextView
- Backend
- .json
- .pre_login
- .pre_login
- v6/components/__init__.py
- _SheetsViewModel
- _TableView
- DSBadge
- Delivery
- _handler.py
- DSTextView
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- PaymentsRepository
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- Maria Cacau — App
- DeliveriesAPI
- _Palette
- deliveries/response/example.json
- _RowDelegate
- payments/response/example.json
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- HomeFeaturesModel
- DeliveriesService
- maria-cacau
- DSComboBox
- FeatureEvents

## God Nodes (most connected - your core abstractions)
1. `DSSelectorBase` - 48 edges
2. `DSTable` - 34 edges
3. `DSSegmented` - 29 edges
4. `SheetModel` - 29 edges
5. `ErrorModel` - 27 edges
6. `DataSourceError` - 24 edges
7. `OrderMapper` - 24 edges
8. `HTTPResponse` - 24 edges
9. `_NavItemButton` - 24 edges
10. `DSStatusType` - 24 edges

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

## Communities (201 total, 115 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - ".log"
Cohesion: 0.13
Nodes (3): connect(), DeliveryController, SummaryController

### Community 2 - "from_response"
Cohesion: 0.12
Nodes (13): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, DeliveryCount (+5 more)

### Community 3 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.28
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.14
Nodes (3): clear_override(), configure(), override()

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 9 - "DataSourceProtocol"
Cohesion: 0.06
Nodes (8): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService, _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 13 - "SheetCreateView"
Cohesion: 0.12
Nodes (3): DSDateInput, DSTextInput, SheetCreateView

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.12
Nodes (4): FeatureEvents, AuthController, AuthView, AuthViewModel

### Community 16 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.33
Nodes (4): DeliveryModel, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 27 - "API"
Cohesion: 0.11
Nodes (5): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (8): PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentOrder

### Community 35 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.10
Nodes (18): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+10 more)

### Community 68 - "StorageHandler"
Cohesion: 0.12
Nodes (3): StorageHandler, SecurityStorage, NoCachedCredentialsError

### Community 69 - "tokens/__init__.py"
Cohesion: 0.13
Nodes (14): ColorTokens, qss_color(), with_alpha(), FontFamily, FontFamilyToken, load_fonts(), IconSize, IconStyle (+6 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.06
Nodes (12): connect(), disconnect(), AuthService, DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper (+4 more)

### Community 73 - "maria_cacau/core/error/__init__.py"
Cohesion: 0.22
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 74 - "DSButton"
Cohesion: 0.13
Nodes (5): _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.23
Nodes (4): date_range(), DateFormat, to_datetime(), to_dicts()

### Community 76 - "maria_cacau/features/__init__.py"
Cohesion: 0.28
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 80 - "DSChart"
Cohesion: 0.15
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPResponse"
Cohesion: 0.18
Nodes (6): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.11
Nodes (9): clear_override(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+1 more)

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 92 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSSectionHeader, DSLabel, LabelStyle

### Community 94 - "DSContainer"
Cohesion: 0.10
Nodes (5): _css_color(), DSContainer, DSContainerStyle, DSEmptyState, _style_for()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (10): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, PaymentItem (+2 more)

### Community 96 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 97 - "sheets/presentation/controller.py"
Cohesion: 0.21
Nodes (3): AppSession, AuthRepository, AuthUseCase

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "DSSidebar"
Cohesion: 0.12
Nodes (4): DSSidebar, _make_divider(), DSNavGroup, DSNavItem

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.11
Nodes (7): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSLabel, asset()

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 106 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInput"
Cohesion: 0.08
Nodes (5): DSInput, _DSInputFrame, DSInputStyle, DSInputType, DSInputValidator

### Community 109 - "DSTabs"
Cohesion: 0.20
Nodes (3): DSTabsStyle, DSTabs, DSSelectorOption

### Community 110 - "coordinator.py"
Cohesion: 0.12
Nodes (6): AppCoordinator, BackendServer, configure(), AppEvent, _Observability, main()

### Community 111 - "DSStatusType"
Cohesion: 0.08
Nodes (3): DSDot, DSStatusBar, DSStatusType

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.15
Nodes (5): DeliveriesSummary, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 116 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.17
Nodes (8): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, OrderDetail, ProductCount, _to_sorted_counts()

### Community 117 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.09
Nodes (8): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), view_title(), CpfValidationViewModel

### Community 119 - "Icon"
Cohesion: 0.10
Nodes (5): DSNotice, _rgba(), _glyph(), IconLabel, Icon

### Community 120 - "unexpected_error"
Cohesion: 0.20
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 121 - "MenuHandler"
Cohesion: 0.18
Nodes (3): MainWindow, MenuHandler, MainWindow

### Community 122 - "StatusBarController"
Cohesion: 0.15
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 123 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 125 - "utils/__init__.py"
Cohesion: 0.15
Nodes (4): PaymentCols, ProductCols, SheetCols, normalize_decimal()

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 127 - "SummaryController"
Cohesion: 0.16
Nodes (7): ProductsViewData, SummaryController, Arquitetura, Fluxo de erro, Fluxo principal, Responsabilidade das classes, Summary

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.31
Nodes (5): DaySummary, ProductsSummary, SummaryUseCase, _products_lines(), SummaryViewModel

### Community 132 - "DSDialog"
Cohesion: 0.13
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, AuthController

### Community 133 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.17
Nodes (4): Order, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 135 - "pyqt6_qtwidgets"
Cohesion: 0.13
Nodes (3): _EventBus, AuthSignals, SheetsSignals

### Community 136 - "summary/service.py"
Cohesion: 0.19
Nodes (4): get_orders(), OrdersMapper, DateFormat, to_datetime()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.11
Nodes (8): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI, OrdersRepository, SummaryRepository

### Community 140 - "_SheetsGuard"
Cohesion: 0.15
Nodes (5): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateRangeError, SheetIdInvalidError, _SheetsGuard

### Community 142 - "._apply_row_heights"
Cohesion: 0.16
Nodes (5): _Header, _header_font(), _header_height(), _text_width(), _wrapped_height()

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 149 - "Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_orders()

### Community 152 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 155 - "SummaryViewModel"
Cohesion: 0.11
Nodes (5): ProductsViewData, AuthUseCase, AuthViewModel, _products_lines(), SummaryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 158 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 160 - ".pre_login"
Cohesion: 0.15
Nodes (4): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.32
Nodes (6): _band_style(), DSCellKind, DSTableCell, DSTableColumn, DSTableHeight, DSTableRow

### Community 164 - "DSBadge"
Cohesion: 0.18
Nodes (5): _CapCenteredLabel, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

### Community 165 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 166 - "_handler.py"
Cohesion: 0.20
Nodes (3): InvalidDateFormatError, _is_valid_date(), normalize_date()

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "_RowDelegate"
Cohesion: 0.22
Nodes (3): _line_height(), _row_height(), _RowDelegate

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 783 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **115 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `SheetsRepository` to `.pre_login`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`, `.json`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSSelectorBase` connect `DSSelectorBase` to `v6/components/__init__.py`, `DSTabs`, `DSSegmented`, `.__init__`, `.paintEvent`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13438735177865613 - nodes in this community are weakly interconnected._
- **Why does `with_alpha()` connect `tokens/__init__.py` to `DSBadge`, `DSSidebar`, `DSInput`, `DSStatusType`, `Icon`, `_NavItemButton`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._