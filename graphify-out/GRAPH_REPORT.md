# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 267 files · ~30,485 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2623 nodes · 5266 edges · 199 communities (87 shown, 112 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 549 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7737675c`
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
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSInputGroup
- DSButton
- _handler.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSDot
- DSSelectInput
- DSChart
- attributes
- maria_cacau/core/network/_observability.py
- policies
- DSBlinkAnimation
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- maria_cacau/core/network/__init__.py
- _Band
- maria_cacau/backend/_server.py
- DSSectionHeader
- DeliveryView
- DSContainer
- OrderMapper
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- connect
- code-standardize.yml
- SheetsController
- SummaryView
- maria_cacau/design_system/components/__init__.py
- payments/response/schema.json
- ErrorModel
- _TableModel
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
- maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- SheetCreateView
- DSContainer
- unexpected_error
- DSSegmented
- StatusBarController
- SummaryController
- HTTPResponseError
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
- maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- SecurityStorage
- SummaryView
- SheetsViewModel
- .get_by_period
- DSDateInput
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- SummaryViewModel
- SheetsMenuView
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- _NavItemButton
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- DSDateInput
- Backend
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- AuthRepository
- call
- v6/components/__init__.py
- ._refresh_content_widths
- _TableView
- DSBadge
- .json
- _SheetsViewModel
- AuthUseCase
- DSInputMask
- _Combo
- DSTextView
- Maria Cacau — App
- v6/components/inputs/__init__.py
- _AreaEdit
- Summary
- deliveries/response/example.json
- _Palette
- payments/response/example.json
- _header_font
- HomeFeaturesModel
- Delivery
- maria-cacau
- DSDialog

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

## Communities (199 total, 112 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.13
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, DeliveryCount (+4 more)

### Community 3 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.17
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
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 12 - "DSSidebar"
Cohesion: 0.06
Nodes (5): DSStatCard, DSLabel, DSSidebar, DSNavGroup, DSNavItem

### Community 15 - "AuthController"
Cohesion: 0.14
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 16 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "DeliveryController"
Cohesion: 0.12
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 27 - "API"
Cohesion: 0.14
Nodes (4): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.16
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "CpfValidationController"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.07
Nodes (23): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+15 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.13
Nodes (13): ColorTokens, FontFamily, FontFamilyToken, load_fonts(), IconSize, IconStyle, LayoutTokens, ShadowConfig (+5 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.09
Nodes (7): connect(), disconnect(), AuthService, check_connection(), remove_sheet(), select_sheet(), SheetService

### Community 74 - "DSButton"
Cohesion: 0.12
Nodes (5): _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_handler.py"
Cohesion: 0.08
Nodes (9): handle_api(), _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges() (+1 more)

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.24
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 77 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.12
Nodes (10): Como funciona, BackendServer, HTTPClientContract, LocalClient, clear_override(), configure(), override(), ErrorMessages (+2 more)

### Community 90 - "_Band"
Cohesion: 0.15
Nodes (3): _Band, _Header, _pad_left()

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 94 - "DSContainer"
Cohesion: 0.11
Nodes (5): DSEmptyState, _style_for(), _glyph(), IconLabel, Icon

### Community 95 - "OrderMapper"
Cohesion: 0.08
Nodes (17): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+9 more)

### Community 97 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.10
Nodes (6): DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSLabel, DSTextView

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.13
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInputBase"
Cohesion: 0.13
Nodes (3): DSInputBase, _DSInputFrame, DSInputStyle

### Community 109 - "DSTabs"
Cohesion: 0.20
Nodes (3): DSTabsStyle, DSTabs, DSSelectorOption

### Community 110 - "AppCoordinator"
Cohesion: 0.10
Nodes (6): AppCoordinator, MenuHandler, MainWindow, AppEvent, _Observability, main()

### Community 111 - "DSStatusType"
Cohesion: 0.10
Nodes (4): DSNotice, _rgba(), DSStatusBar, DSStatusType

### Community 112 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "unexpected_error"
Cohesion: 0.11
Nodes (5): _EventBus, unexpected_error(), AuthSignals, AuthUseCase, AuthViewModel

### Community 116 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.16
Nodes (9): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, DaySummary, OrderDetail, ProductCount (+1 more)

### Community 117 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 119 - "DSContainer"
Cohesion: 0.17
Nodes (3): _css_color(), DSContainer, DSContainerStyle

### Community 120 - "unexpected_error"
Cohesion: 0.20
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 122 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 123 - "SummaryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, SummarySignals, SummaryController

### Community 124 - "HTTPResponseError"
Cohesion: 0.12
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.07
Nodes (9): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService (+1 more)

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
Cohesion: 0.18
Nodes (3): _check_mode(), DSAreaInput, DSSizeMode

### Community 132 - "DSDialog"
Cohesion: 0.20
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 135 - "StatusBarController"
Cohesion: 0.10
Nodes (6): HomeController, HomeFeaturesModel, HomeView, StatusBarState, StatusBarController, StatusBarView

### Community 136 - "maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py"
Cohesion: 0.28
Nodes (6): ProductsSummary, ProductsViewData, SummaryUseCase, _products_lines(), SummaryViewModel, Responsabilidade das classes

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.12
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

### Community 154 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 158 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 159 - "AuthRepository"
Cohesion: 0.12
Nodes (5): AppSession, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 160 - "call"
Cohesion: 0.10
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call(), CacheStorage

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.29
Nodes (6): _band_style(), DSCellKind, DSTableCell, DSTableColumn, DSTableHeight, DSTableRow

### Community 164 - "DSBadge"
Cohesion: 0.18
Nodes (5): _CapCenteredLabel, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

### Community 165 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 168 - "DSInputMask"
Cohesion: 0.07
Nodes (10): DSMaskHandler, DSMaskable, ComposedSpec, CurrencySpec, DigitSpec, DSInputMask, _format_currency(), _format_pattern() (+2 more)

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 172 - "v6/components/inputs/__init__.py"
Cohesion: 0.16
Nodes (6): paint_chevron(), _calendar_qss(), _DateEdit, _make_divider(), qss_color(), with_alpha()

### Community 174 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 179 - "_header_font"
Cohesion: 0.14
Nodes (6): _header_font(), _header_height(), _line_height(), _row_height(), _RowDelegate, _wrapped_height()

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 199 - "DSDialog"
Cohesion: 0.20
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 817 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **112 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `SheetsRepository`, `.json`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `NetworkError`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSSelectorBase` connect `DSSelectorBase` to `v6/components/__init__.py`, `DSTabs`, `.paintEvent`, `.__init__`, `DSSegmented`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSSegmented` connect `DSSegmented` to `v6/components/__init__.py`, `DSSelectorBase`, `DSTabs`, `.__init__`, `QRectF`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._