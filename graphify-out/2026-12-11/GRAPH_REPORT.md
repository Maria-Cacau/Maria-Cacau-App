# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 277 files · ~34,629 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .ttf 1, .icns 1)

## Summary
- 2860 nodes · 5907 edges · 212 communities (90 shown, 122 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 557 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b39f0779`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- Enum
- SheetsRepository
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- DSSelectorBase
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- tokens/__init__.py
- DSSelectable
- DSTable
- maria_cacau/features/auth/presentation/controller.py
- DSChart
- SecurityStorage
- DSStatusType
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- API
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- CpfValidationController
- properties
- maria_cacau/backend/data_source/errors/_errors.py
- StorageHandler
- deliveries/response/schema.json
- pre-merge.yml
- DSInputBase
- _DSCheckboxItem
- _DSNavItemButton
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSInputGroup
- DSSelectInput
- DSChart
- attributes
- DSImage
- policies
- DSTabs
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- SummaryController
- _DSBand
- maria_cacau/backend/_server.py
- DSSegmented
- _handler.py
- DSTextInput
- OrderMapper
- CpfValidationView
- code-standardize.yml
- SheetsController
- SummaryView
- DSButton
- DSButton
- payments/response/schema.json
- ErrorModel
- _DSTableModel
- BackendError
- StatusBarController
- DeliveryView
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- coordinator.py
- from_response
- DSLoadingHandler
- _utils.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- utils/__init__.py
- DSStatCard
- SummaryView
- SheetCreateView
- DSDateInput
- SheetModel
- .get_pendent
- StatusBarController
- DSPalette
- HTTPResponse
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- DSBlinkAnimation
- _Slot
- pull_request_template.md
- DSAreaInput
- summary/service.py
- DSDialog
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- DSNotice
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- tables/types.py
- DSLabel
- SheetCreateView
- sidebar.py
- maria_cacau/backend/features/auth/route.py
- .get_by_period
- CacheStorage
- GoogleSheetsDataSource
- maria_cacau/features/__init__.py
- _SheetsGuard
- pyqt6_qtwidgets
- SummaryViewModel
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- _DSInputFrame
- sheets/presentation/controller.py
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- MenuHandler
- Backend
- maria_cacau/features/home/sub_features/summary/presentation/view.py
- maria_cacau/features/auth/data/repository.py
- .json
- v6/components/__init__.py
- DSDateInput
- DSPalette
- DSBadge
- DSScrollBar
- CpfValidationView
- ._refresh_content_widths
- DSInputMask
- DSDialog
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- Maria Cacau — App
- DSTableColumn
- DSDateInput
- maria_cacau/features/home/sub_features/delivery/presentation/view.py
- deliveries/response/example.json
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- payments/response/example.json
- HTTPRequest
- maria_cacau/backend/features/sheet/route.py
- HomeFeaturesModel
- .get_by_date
- maria-cacau
- CPF Validation
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- _DSDateEdit
- CacheStorage
- DeliveriesService
- AuthUseCase
- NetworkError
- DSTextView
- DSInputValidator
- DSTextView
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
- _DSAreaEdit
- _DSTableView
- _DSPalette

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 88 edges
2. `DSImage` - 53 edges
3. `DSSelectorBase` - 46 edges
4. `qss_color()` - 42 edges
5. `DSSelectInput` - 40 edges
6. `DSTable` - 36 edges
7. `DSPaletteable` - 35 edges
8. `DSBadge` - 30 edges
9. `DSInputBase` - 29 edges
10. `SheetModel` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Como funciona` --references--> `LocalClient`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_client.py
- `Como funciona` --references--> `HTTPRequest`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_request.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (212 total, 122 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - ".log"
Cohesion: 0.13
Nodes (3): connect(), DeliveryController, SummaryController

### Community 2 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 3 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.19
Nodes (3): API, HTTPMethod, HTTPRequest

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 12 - "tokens/__init__.py"
Cohesion: 0.12
Nodes (12): DSColorTokens, DSFontFamily, DSFontFamilyToken, load_fonts(), DSIconStyle, DSLayoutTokens, DSPaletteRole, DSShadowConfig (+4 more)

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.08
Nodes (6): unexpected_error(), FeatureEvents, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 18 - "DSStatusType"
Cohesion: 0.09
Nodes (3): DSDot, DSStatusBar, DSStatusType

### Community 27 - "API"
Cohesion: 0.12
Nodes (3): API, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.05
Nodes (22): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, FeatureEvents, DeliveriesSummary (+14 more)

### Community 35 - "CpfValidationController"
Cohesion: 0.14
Nodes (7): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel, Responsabilidade das classes

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (17): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, InvalidCredentialsError, NetworkTimeoutError, NetworkUnavailableError (+9 more)

### Community 68 - "StorageHandler"
Cohesion: 0.10
Nodes (3): StorageHandler, SecurityStorage, AuthSignals

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 74 - "_DSNavItemButton"
Cohesion: 0.06
Nodes (3): _DSNavItemButton, DSSidebar, DSNavItem

### Community 76 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 77 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 79 - "DSSelectInput"
Cohesion: 0.06
Nodes (3): _DSSearchDelegate, _DSCombo, DSSelectInput

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "DSImage"
Cohesion: 0.05
Nodes (8): DSEmptyState, _style_for(), DSImageAsset, _DSIconSpec, DSImage, _DSImageConfig, DSImageLabel, DSImageable

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "SummaryController"
Cohesion: 0.08
Nodes (20): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, DaySummary, OrderDetail, ProductCount (+12 more)

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 93 - "_handler.py"
Cohesion: 0.18
Nodes (3): InvalidDateFormatError, _is_valid_date(), normalize_date()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "DSButton"
Cohesion: 0.10
Nodes (6): _blank_icon(), DSButton, _with_trailing_space(), DSButtonState, DSButtonType, DSButtonWidth

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.11
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 106 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "StatusBarController"
Cohesion: 0.13
Nodes (3): DSLabel, StatusBarController, StatusBarView

### Community 109 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_orders()

### Community 110 - "coordinator.py"
Cohesion: 0.17
Nodes (5): AppCoordinator, BackendServer, configure(), AppEvent, main()

### Community 111 - "from_response"
Cohesion: 0.13
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, DeliveryCount (+4 more)

### Community 113 - "_utils.py"
Cohesion: 0.23
Nodes (4): date_range(), DateFormat, to_datetime(), to_dicts()

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.25
Nodes (6): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch()

### Community 115 - "utils/__init__.py"
Cohesion: 0.27
Nodes (3): DateFormat, to_datetime(), normalize_decimal()

### Community 120 - "SheetModel"
Cohesion: 0.12
Nodes (6): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsViewModel

### Community 121 - ".get_pendent"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 122 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 124 - "HTTPResponse"
Cohesion: 0.15
Nodes (5): get_client(), ErrorMessages, HTTPResponseError, NetworkNotConfiguredError, HTTPResponse

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.12
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 126 - "SheetsUseCase"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "DSAreaInput"
Cohesion: 0.21
Nodes (3): _check_mode(), DSAreaInput, DSSizeMode

### Community 131 - "summary/service.py"
Cohesion: 0.13
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 132 - "DSDialog"
Cohesion: 0.19
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.12
Nodes (3): _Observability, FeatureEvents, SummarySignals

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 136 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.12
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 138 - "tables/types.py"
Cohesion: 0.27
Nodes (4): DSCellKind, DSTableBadge, DSTableCell, DSTableRow

### Community 139 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSSectionHeader, DSLabel, DSLabelStyle

### Community 141 - "sidebar.py"
Cohesion: 0.16
Nodes (5): _make_divider(), _style_divider(), DSNavGroup, with_alpha(), _token()

### Community 142 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 143 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 144 - "CacheStorage"
Cohesion: 0.10
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call(), CacheStorage

### Community 146 - "maria_cacau/features/__init__.py"
Cohesion: 0.26
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 147 - "_SheetsGuard"
Cohesion: 0.15
Nodes (5): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateRangeError, SheetIdInvalidError, _SheetsGuard

### Community 148 - "pyqt6_qtwidgets"
Cohesion: 0.13
Nodes (7): glyph(), icon_font(), paint_icon(), paint_drop_icon(), _DSCompleter, DSIcon, DSIconSize

### Community 149 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 151 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 153 - "sheets/presentation/controller.py"
Cohesion: 0.24
Nodes (3): _EventBus, FeatureEvents, SheetsSignals

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 156 - "MenuHandler"
Cohesion: 0.18
Nodes (3): MainWindow, MenuHandler, MainWindow

### Community 157 - "Backend"
Cohesion: 0.25
Nodes (7): Auth — `/auth`, Backend, Como funciona, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 159 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.13
Nodes (5): AppSession, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 160 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.13
Nodes (3): DSContainer, DSContainerStyle, DSIconLabel

### Community 163 - "DSPalette"
Cohesion: 0.11
Nodes (15): _calendar_qss(), _DSHeader, _header_font(), _header_height(), _line_height(), _row_height(), _text_color(), _text_width() (+7 more)

### Community 164 - "DSBadge"
Cohesion: 0.12
Nodes (3): DSBadge, _DSCapCenteredLabel, DSBadgeSize

### Community 168 - "DSInputMask"
Cohesion: 0.08
Nodes (9): DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask, _format_currency(), _format_pattern() (+1 more)

### Community 169 - "DSDialog"
Cohesion: 0.23
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 178 - "HTTPRequest"
Cohesion: 0.12
Nodes (8): HTTPClientContract, LocalClient, clear_override(), override(), HTTPMethod, NetworkEvent, track(), HTTPRequest

### Community 179 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.13
Nodes (5): DataSourceNotReadyError, check_connection(), remove_sheet(), select_sheet(), SheetService

### Community 198 - "CPF Validation"
Cohesion: 0.40
Nodes (4): Arquitetura, CPF Validation, Fluxo principal, Observabilidade

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 885 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **122 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSAreaInput`, `DSNotice`, `tables/types.py`, `DSLabel`, `tokens/__init__.py`, `sidebar.py`, `DSTable`, `DSStatusType`, `pyqt6_qtwidgets`, `_DSInputFrame`, `v6/components/__init__.py`, `DSBadge`, `DSTableColumn`, `DSInputBase`, `_DSCheckboxItem`, `_DSNavItemButton`, `DSInputGroup`, `DSSelectInput`, `DSImage`, `DSSegmented`, `DSTextInput`, `DSButton`, `DSStatCard`, `DSDateInput`, `DSPalette`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `DSImage` (e.g. with `DSButton` and `DSEmptyState`) actually correct?**
  _`DSImage` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `v6/components/__init__.py`, `DSButton`, `DSNotice`, `_DSNavItemButton`, `sidebar.py`, `coordinator.py`, `maria_cacau/features/__init__.py`, `pyqt6_qtwidgets`, `DSDateInput`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13438735177865613 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `SummaryView`, `DeliveryView`, `AuthController`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._