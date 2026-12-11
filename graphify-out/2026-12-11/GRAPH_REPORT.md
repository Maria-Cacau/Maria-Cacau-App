# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 274 files · ~32,435 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2726 nodes · 5515 edges · 196 communities (86 shown, 110 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 554 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f93887a9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- Enum
- SheetsRepository
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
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
- DeliveryController
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- API
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- CpfValidationController
- properties
- DataSourceError
- StorageHandler
- v6/components/__init__.py
- deliveries/response/schema.json
- pre-merge.yml
- flask
- _DSCheckboxItem
- DSButton
- _handler.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSInputGroup
- DSSelectInput
- DSChart
- attributes
- DSCheckbox
- policies
- DSBlinkAnimation
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- GoogleSheetsDataSource
- DataSourceProtocol
- maria_cacau/core/network/__init__.py
- _DSBand
- maria_cacau/backend/_server.py
- DSSelectable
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
- _DSTableModel
- BackendError
- DSInputBase
- DeliveryView
- DSTabs
- AppCoordinator
- from_response
- DSButton
- DSTableColumn
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- utils/__init__.py
- maria_cacau/features/home/sub_features/summary/data/repository.py
- SummaryView
- SheetCreateView
- maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py
- SheetModel
- DSSegmented
- StatusBarController
- _DSInputFrame
- DSStatusType
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- NetworkError
- _Slot
- pull_request_template.md
- DSAreaInput
- DSDateInput
- DSDialog
- DSTextInput
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- StatusBarController
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- DSStatCard
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- maria_cacau/core/observability.py
- .get_by_period
- MenuHandler
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- tokens/__init__.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- CacheStorage
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- DSDateInput
- Backend
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- AuthRepository
- call
- DSLabel
- v6/components/__init__.py
- ._build_view
- DSBadge
- .json
- _SheetsViewModel
- AuthUseCase
- DSInputMask
- DSTextView
- Maria Cacau — App
- _DateEdit
- deliveries/response/example.json
- Summary
- payments/response/example.json
- Maria-Cacau-Contagem/maria_cacau/design_system/components/buttons/states.py
- HomeFeaturesModel
- Delivery
- maria-cacau
- maria_cacau/features/__init__.py

## God Nodes (most connected - your core abstractions)
1. `DSSelectorBase` - 48 edges
2. `DSSelectInput` - 40 edges
3. `DSTable` - 34 edges
4. `DSInputBase` - 30 edges
5. `DSInputStyle` - 29 edges
6. `DSSegmented` - 29 edges
7. `SheetModel` - 29 edges
8. `ErrorModel` - 27 edges
9. `DSInputGroup` - 25 edges
10. `DataSourceError` - 24 edges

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

## Communities (196 total, 110 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.13
Nodes (7): DaySummary, ProductCount, ProductsSummary, ProductsViewData, view_title(), _products_lines(), SummaryViewModel

### Community 4 - "SheetsRepository"
Cohesion: 0.20
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 5 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.25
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
Nodes (3): _DSNavItemButton, DSSidebar, DSNavItem

### Community 14 - "DSTable"
Cohesion: 0.15
Nodes (3): _cell_text(), _check_mode(), DSTable

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.08
Nodes (6): FeatureEvents, AuthSignals, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 27 - "API"
Cohesion: 0.11
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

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
Cohesion: 0.07
Nodes (22): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+14 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "flask"
Cohesion: 0.09
Nodes (7): connect(), disconnect(), AuthService, check_connection(), remove_sheet(), select_sheet(), SheetService

### Community 74 - "DSButton"
Cohesion: 0.12
Nodes (5): DSButton, _DSButtonPalette, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_handler.py"
Cohesion: 0.12
Nodes (7): _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges()

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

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

### Community 82 - "DSCheckbox"
Cohesion: 0.18
Nodes (3): DSCheckbox, DSCheckboxStyle, DSCheckboxOption

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.07
Nodes (17): Como funciona, BackendServer, HTTPClientContract, LocalClient, clear_override(), configure(), get_client(), override() (+9 more)

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 94 - "DSContainer"
Cohesion: 0.12
Nodes (6): DSEmptyState, _style_for(), DSIconLabel, _glyph(), DSIcon, DSIconSize

### Community 95 - "OrderMapper"
Cohesion: 0.06
Nodes (19): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+11 more)

### Community 97 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 99 - "SheetsController"
Cohesion: 0.11
Nodes (3): FeatureEvents, SheetsController, SheetsMenuView

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.11
Nodes (7): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSLabel, DSTextView

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.12
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInputBase"
Cohesion: 0.10
Nodes (8): DSInputBase, paint_chevron(), _calendar_qss(), DSDateInput, _to_qdate(), _DSCompleter, DSInputStyle, qss_color()

### Community 109 - "DSTabs"
Cohesion: 0.20
Nodes (3): DSTabsStyle, DSTabs, DSSelectorOption

### Community 111 - "from_response"
Cohesion: 0.15
Nodes (9): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, OrderDetail, PendentOrder (+1 more)

### Community 112 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 113 - "DSTableColumn"
Cohesion: 0.19
Nodes (4): _DSRowDelegate, _line_height(), _row_height(), DSTableColumn

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "utils/__init__.py"
Cohesion: 0.27
Nodes (3): DateFormat, to_datetime(), normalize_decimal()

### Community 116 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.21
Nodes (6): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, OrderDetail

### Community 117 - "SummaryView"
Cohesion: 0.15
Nodes (3): ProductsViewData, SummaryController, SummaryView

### Community 119 - "maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py"
Cohesion: 0.20
Nodes (8): DaySummary, ProductCount, ProductsSummary, SummaryUseCase, _to_sorted_counts(), _products_lines(), SummaryViewModel, Responsabilidade das classes

### Community 120 - "SheetModel"
Cohesion: 0.09
Nodes (9): _EventBus, unexpected_error(), AppSession, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsSignals, SheetsUseCase (+1 more)

### Community 122 - "StatusBarController"
Cohesion: 0.10
Nodes (4): StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 124 - "DSStatusType"
Cohesion: 0.08
Nodes (3): DSNotice, DSStatusBar, DSStatusType

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.10
Nodes (7): UnexpectedSheetStructureError, handle_api(), PaymentCols, ProductCols, SheetCols, SheetTabs, _SheetsViewModel

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 127 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "DSAreaInput"
Cohesion: 0.14
Nodes (4): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode

### Community 132 - "DSDialog"
Cohesion: 0.20
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "DSTextInput"
Cohesion: 0.10
Nodes (4): DSTextInput, DSInputType, DSSelectOption, DSInputValidator

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 135 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.12
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 140 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 143 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 144 - "MenuHandler"
Cohesion: 0.18
Nodes (3): MainWindow, MenuHandler, MainWindow

### Community 147 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.17
Nodes (3): clear_override(), configure(), override()

### Community 148 - "tokens/__init__.py"
Cohesion: 0.09
Nodes (16): _make_divider(), DSNavGroup, DSColorTokens, _DSPalette, with_alpha(), DSFontFamily, DSFontFamilyToken, load_fonts() (+8 more)

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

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
Cohesion: 0.10
Nodes (5): SecurityStorage, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 160 - "call"
Cohesion: 0.15
Nodes (4): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase

### Community 162 - "v6/components/__init__.py"
Cohesion: 0.24
Nodes (6): _band_style(), _text_width(), _wrapped_height(), DSCellKind, DSTableCell, DSTableRow

### Community 163 - "._build_view"
Cohesion: 0.17
Nodes (4): _DSHeader, _DSTableView, _header_font(), _header_height()

### Community 164 - "DSBadge"
Cohesion: 0.09
Nodes (5): DSBadge, _DSCapCenteredLabel, DSBadgeStyle, DSBadgeSize, DSDot

### Community 165 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 168 - "DSInputMask"
Cohesion: 0.08
Nodes (9): DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask, _format_currency(), _format_pattern() (+1 more)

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

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 199 - "maria_cacau/features/__init__.py"
Cohesion: 0.18
Nodes (4): HomeController, HomeFeaturesModel, HomeView, asset()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 843 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **110 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `SheetsRepository` to `call`, `.json`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `NetworkError`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `DSSelectInput` (e.g. with `DSInputStyle` and `DSSelectOption`) actually correct?**
  _`DSSelectInput` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `_DSCheckboxItem` connect `_DSCheckboxItem` to `DSCheckbox`, `tokens/__init__.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `SummaryView`, `DeliveryView`, `AuthController`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._