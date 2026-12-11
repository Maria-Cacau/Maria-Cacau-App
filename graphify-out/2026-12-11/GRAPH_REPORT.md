# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 278 files · ~33,257 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .ttf 1, .icns 1)

## Summary
- 2775 nodes · 5667 edges · 199 communities (89 shown, 110 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 563 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b271bf02`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- Enum
- SheetsRepository
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/_request.py
- DSSelectorBase
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- _DSNavItemButton
- SheetCreateView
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
- DataSourceError
- StorageHandler
- maria_cacau/features/home/sub_features/delivery/presentation/view.py
- deliveries/response/schema.json
- pre-merge.yml
- DeliveryController
- _DSCheckboxItem
- DSButton
- _handler.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSInputGroup
- DSSelectInput
- DSChart
- attributes
- DSImage
- policies
- DSBlinkAnimation
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- HTTPRequest
- _DSBand
- maria_cacau/backend/_server.py
- DSSegmented
- DeliveryView
- DSIcon
- OrderMapper
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- connect
- code-standardize.yml
- SheetsController
- SummaryView
- DSButtonWidth
- maria_cacau/design_system/components/__init__.py
- payments/response/schema.json
- ErrorModel
- _DSTableModel
- BackendError
- StatusBarController
- DeliveryView
- unexpected_error
- coordinator.py
- from_response
- DSButton
- DSTableColumn
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- utils/__init__.py
- MenuHandler
- SummaryView
- SheetCreateView
- maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py
- SheetModel
- typing
- StatusBarController
- pyqt6_qtwidgets
- maria_cacau/core/network/_config.py
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- NetworkError
- _Slot
- pull_request_template.md
- DSAreaInput
- summary/service.py
- DSDialog
- maria_cacau/core/observability.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- MainWindow
- SummaryController
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- DSLabel
- _SheetsViewModel
- maria_cacau/__init__.py
- DSLabel
- .get_by_period
- CacheStorage
- GoogleSheetsDataSource
- v6/components/buttons/__init__.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- tokens/__init__.py
- CPF Validation
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- sheets/presentation/controller.py
- maria_cacau/features/auth/presentation/viewmodel.py
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- DSDateInput
- Backend
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- AuthRepository
- call
- v6/components/__init__.py
- v6/components/__init__.py
- _DSTableView
- DSBadge
- .json
- DeliveriesAPI
- AuthUseCase
- DSInputMask
- DSDialog
- DSTextView
- Maria Cacau — App
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- deliveries/response/example.json
- Summary
- payments/response/example.json
- maria_cacau/core/network/__init__.py
- maria_cacau/backend/features/sheet/route.py
- HomeFeaturesModel
- Delivery
- maria-cacau
- maria_cacau/features/__init__.py
- CacheStorage
- _DSAreaEdit

## God Nodes (most connected - your core abstractions)
1. `DSImage` - 51 edges
2. `DSSelectorBase` - 46 edges
3. `DSSelectInput` - 40 edges
4. `DSTable` - 34 edges
5. `DSInputBase` - 30 edges
6. `DSInputStyle` - 29 edges
7. `DSSegmented` - 29 edges
8. `SheetModel` - 29 edges
9. `ErrorModel` - 27 edges
10. `DSOption` - 26 edges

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

## Communities (199 total, 110 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.13
Nodes (7): DaySummary, ProductCount, ProductsSummary, ProductsViewData, view_title(), _products_lines(), SummaryViewModel

### Community 3 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 5 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/_request.py"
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

### Community 11 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.12
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 12 - "_DSNavItemButton"
Cohesion: 0.06
Nodes (4): _DSNavItemButton, DSSidebar, DSNavGroup, DSNavItem

### Community 14 - "DSTable"
Cohesion: 0.12
Nodes (3): _cell_text(), _check_mode(), DSTable

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.14
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 16 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "DSStatusType"
Cohesion: 0.10
Nodes (3): DSNotice, DSStatusBar, DSStatusType

### Community 27 - "API"
Cohesion: 0.11
Nodes (3): API, HTTPMethod, DisconnectAuthAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.18
Nodes (9): Services, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "CpfValidationController"
Cohesion: 0.09
Nodes (9): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+1 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.07
Nodes (23): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+15 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 73 - "_DSCheckboxItem"
Cohesion: 0.08
Nodes (3): DSCheckbox, _DSCheckboxItem, DSCheckboxStyle

### Community 74 - "DSButton"
Cohesion: 0.16
Nodes (3): DSButton, _DSButtonPalette, _with_trailing_space()

### Community 75 - "_handler.py"
Cohesion: 0.07
Nodes (10): UnexpectedSheetStructureError, handle_api(), _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts() (+2 more)

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 77 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.14
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 79 - "DSSelectInput"
Cohesion: 0.06
Nodes (3): _DSSearchDelegate, _DSCombo, DSSelectInput

### Community 80 - "DSChart"
Cohesion: 0.15
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "DSImage"
Cohesion: 0.06
Nodes (9): DSEmptyState, _style_for(), DSImageAsset, _DSIconSpec, DSImage, _DSImageConfig, DSImageLabel, DSImageable (+1 more)

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "HTTPRequest"
Cohesion: 0.31
Nodes (4): Como funciona, HTTPClientContract, LocalClient, HTTPRequest

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 94 - "DSIcon"
Cohesion: 0.10
Nodes (6): glyph(), icon_font(), paint_icon(), _DSDateEdit, paint_drop_icon(), DSIcon

### Community 95 - "OrderMapper"
Cohesion: 0.21
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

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
Cohesion: 0.11
Nodes (8): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel, NoCachedCredentialsError

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 110 - "coordinator.py"
Cohesion: 0.18
Nodes (4): AppCoordinator, BackendServer, configure(), main()

### Community 111 - "from_response"
Cohesion: 0.15
Nodes (9): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, OrderDetail, PendentOrder (+1 more)

### Community 112 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 113 - "DSTableColumn"
Cohesion: 0.19
Nodes (4): _DSHeader, _DSRowDelegate, _row_height(), DSTableColumn

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 119 - "maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py"
Cohesion: 0.14
Nodes (14): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, DaySummary, OrderDetail, ProductCount, ProductsSummary (+6 more)

### Community 120 - "SheetModel"
Cohesion: 0.17
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 121 - "typing"
Cohesion: 0.20
Nodes (3): NetworkEvent, track(), AuthSignals

### Community 123 - "pyqt6_qtwidgets"
Cohesion: 0.08
Nodes (10): DSInputBase, _DSInputFrame, _calendar_qss(), DSDateInput, _to_qdate(), _DSCompleter, DSInputStyle, _make_divider() (+2 more)

### Community 124 - "maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), get_client(), override(), NetworkNotConfiguredError

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.07
Nodes (9): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService (+1 more)

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 127 - "NetworkError"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "DSAreaInput"
Cohesion: 0.21
Nodes (3): _check_mode(), DSAreaInput, DSSizeMode

### Community 131 - "summary/service.py"
Cohesion: 0.14
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 132 - "DSDialog"
Cohesion: 0.20
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "SummaryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, SummarySignals, SummaryController

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.12
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 139 - "DSLabel"
Cohesion: 0.09
Nodes (3): DSStatCard, DSSectionHeader, DSLabel

### Community 143 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 147 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 148 - "tokens/__init__.py"
Cohesion: 0.10
Nodes (14): DSSegmentedStyle, DSTabsStyle, DSOption, DSColorTokens, _DSPalette, DSFontFamily, DSFontFamilyToken, load_fonts() (+6 more)

### Community 149 - "CPF Validation"
Cohesion: 0.40
Nodes (4): Arquitetura, CPF Validation, Fluxo principal, Observabilidade

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 152 - "sheets/presentation/controller.py"
Cohesion: 0.14
Nodes (4): _EventBus, AppSession, FeatureEvents, SheetsSignals

### Community 154 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 159 - "AuthRepository"
Cohesion: 0.23
Nodes (3): ConnectAuthAPI, AuthRepository, AppInitUseCase

### Community 160 - "call"
Cohesion: 0.15
Nodes (4): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.10
Nodes (5): DSContainer, DSContainerStyle, DSIconLabel, DSShadows, DSLabelStyle

### Community 162 - "v6/components/__init__.py"
Cohesion: 0.18
Nodes (9): _band_style(), _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height(), DSCellKind, DSTableCell (+1 more)

### Community 164 - "DSBadge"
Cohesion: 0.10
Nodes (5): DSBadge, _DSCapCenteredLabel, DSBadgeStyle, DSBadgeSize, DSDot

### Community 165 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 168 - "DSInputMask"
Cohesion: 0.05
Nodes (12): DSTextInput, DSInputType, DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask (+4 more)

### Community 169 - "DSDialog"
Cohesion: 0.36
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 178 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.15
Nodes (5): ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, HTTPResponse

### Community 179 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.10
Nodes (6): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 199 - "maria_cacau/features/__init__.py"
Cohesion: 0.31
Nodes (3): HomeController, HomeFeaturesModel, HomeView

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 851 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **110 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `SheetsRepository` to `call`, `.json`, `Maria-Cacau-Contagem/maria_cacau/core/network/_request.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `NetworkError`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `DSImage` (e.g. with `DSButton` and `DSEmptyState`) actually correct?**
  _`DSImage` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `v6/components/__init__.py`, `DSBadge`, `DSButtonWidth`, `maria_cacau/features/__init__.py`, `DSButton`, `_DSNavItemButton`, `coordinator.py`, `DSStatusType`, `tokens/__init__.py`, `pyqt6_qtwidgets`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `SummaryView`, `DeliveryView`, `AuthController`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._