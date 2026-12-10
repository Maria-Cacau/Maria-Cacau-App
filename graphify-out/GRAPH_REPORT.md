# Graph Report - Maria-Cacau-App  (2026-12-10)

## Corpus Check
- 250 files · ~26,928 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2419 nodes · 4750 edges · 194 communities (77 shown, 117 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 524 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bb534612`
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
- AppCoordinator
- _handler.py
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
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py
- DeliveryView
- DSTabs
- maria_cacau/features/auth/data/repository.py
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
- maria_cacau/features/home/sub_features/delivery/presentation/view.py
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
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- pyqt6_qtwidgets
- DSSelectorOption
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- DSDateInput
- v6/components/__init__.py
- SecurityStorage
- ._apply_row_heights
- DSDateInput
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- .get_by_period
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DeliveryView
- AuthUseCase
- _NavItemButton
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- DSTextView
- Backend
- .json
- AppInitUseCase
- .pre_login
- v6/components/__init__.py
- _SheetsViewModel
- ._build_view
- DSBadge
- Delivery
- Summary
- DSTextView
- Maria-Cacau-Contagem/maria_cacau/design_system/components/buttons/states.py
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- Maria Cacau — App
- DeliveriesAPI
- _Palette
- deliveries/response/example.json
- payments/response/example.json
- HomeFeaturesModel
- maria-cacau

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
10. `SheetsController` - 23 edges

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

## Communities (194 total, 117 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.14
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, OrderDetail, PendentOrder (+4 more)

### Community 3 - "Enum"
Cohesion: 0.27
Nodes (4): DSDialogIcon, DSDialogModel, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 5 - "AuthController"
Cohesion: 0.19
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.19
Nodes (3): API, HTTPMethod, HTTPRequest

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 9 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 12 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.07
Nodes (6): FeatureEvents, AuthSignals, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 16 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 27 - "API"
Cohesion: 0.11
Nodes (4): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI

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
Cohesion: 0.07
Nodes (23): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+15 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.15
Nodes (12): ColorTokens, FontFamily, FontFamilyToken, load_fonts(), IconStyle, LayoutTokens, ShadowConfig, Shadows (+4 more)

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
Cohesion: 0.27
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 74 - "DSButton"
Cohesion: 0.13
Nodes (5): _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.19
Nodes (5): date_range(), DateFormat, to_datetime(), to_dicts(), to_ranges()

### Community 76 - "AppCoordinator"
Cohesion: 0.09
Nodes (7): AppCoordinator, MenuHandler, MainWindow, HomeController, HomeFeaturesModel, HomeView, main()

### Community 77 - "_handler.py"
Cohesion: 0.11
Nodes (6): UnexpectedSheetStructureError, handle_api(), _is_valid_date(), SheetTabs, normalize_date(), _SheetsViewModel

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPResponse"
Cohesion: 0.14
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.12
Nodes (9): clear_override(), configure(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError (+1 more)

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.22
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 94 - "DSContainer"
Cohesion: 0.16
Nodes (4): _css_color(), DSContainer, DSContainerStyle, _style_for()

### Community 95 - "OrderMapper"
Cohesion: 0.06
Nodes (19): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+11 more)

### Community 96 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 97 - "sheets/presentation/controller.py"
Cohesion: 0.15
Nodes (5): _EventBus, AppSession, AuthRepository, FeatureEvents, SheetsSignals

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "DSSidebar"
Cohesion: 0.12
Nodes (4): DSSidebar, _make_divider(), DSNavGroup, DSNavItem

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.13
Nodes (7): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSLabel, asset()

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 105 - "_TableModel"
Cohesion: 0.15
Nodes (3): _RowDelegate, _TableModel, DSTableColumn

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/use_case.py"
Cohesion: 0.14
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 111 - "DSStatusType"
Cohesion: 0.08
Nodes (4): DSNotice, _rgba(), DSStatusBar, DSStatusType

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.16
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 116 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.17
Nodes (7): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, OrderDetail, ProductCount, _to_sorted_counts()

### Community 117 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 119 - "Icon"
Cohesion: 0.10
Nodes (6): DSEmptyState, _glyph(), IconLabel, with_alpha(), Icon, IconSize

### Community 120 - "unexpected_error"
Cohesion: 0.20
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 123 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 125 - "utils/__init__.py"
Cohesion: 0.11
Nodes (6): PaymentCols, ProductCols, SheetCols, DateFormat, to_datetime(), normalize_decimal()

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.19
Nodes (8): DaySummary, ProductsSummary, ProductsViewData, SummarySignals, SummaryUseCase, _products_lines(), SummaryViewModel, Responsabilidade das classes

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.10
Nodes (8): DeliveriesAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository, NoCachedCredentialsError

### Community 138 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 142 - "._apply_row_heights"
Cohesion: 0.21
Nodes (5): _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height()

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 148 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 154 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 158 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 160 - ".pre_login"
Cohesion: 0.21
Nodes (3): ConnectAuthAPI, AuthRepository, AppInitUseCase

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.35
Nodes (5): _band_style(), DSCellKind, DSTableCell, DSTableHeight, DSTableRow

### Community 163 - "._build_view"
Cohesion: 0.17
Nodes (3): _Header, _row_height(), _TableView

### Community 164 - "DSBadge"
Cohesion: 0.17
Nodes (5): _CapCenteredLabel, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

### Community 165 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 166 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 772 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **117 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSSelectorBase` connect `DSSelectorBase` to `DSSelectorOption`, `.sizeHint`, `v6/components/__init__.py`, `DSTabs`, `DSSegmented`, `.__init__`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `SheetsRepository` to `.pre_login`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`, `CacheStorage`, `.json`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `SheetsController` connect `SheetsController` to `sheets/presentation/controller.py`, `pyqt6_qtwidgets`, `ErrorModel`, `maria_cacau/features/auth/presentation/controller.py`, `unexpected_error`, `SheetCreateView`, `unexpected_error`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._