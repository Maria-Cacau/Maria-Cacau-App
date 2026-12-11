# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 262 files · ~29,183 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2542 nodes · 5064 edges · 200 communities (85 shown, 115 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 534 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `051d73bb`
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
- DSSegmented
- SheetCreateView
- DSTable
- maria_cacau/features/auth/presentation/controller.py
- DSChart
- SecurityStorage
- DSDialog
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- API
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- CpfValidationViewModel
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
- DSSelectInput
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
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- connect
- code-standardize.yml
- SheetsController
- SummaryView
- maria_cacau/features/__init__.py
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
- DSStatCard
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- DSDateInput
- SummaryView
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- SheetCreateView
- Icon
- unexpected_error
- MenuHandler
- StatusBarController
- maria_cacau/backend/features/sheet/route.py
- CpfValidationController
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- NetworkError
- _Slot
- pull_request_template.md
- DSSelectorOption
- CacheStorage
- DSDialog
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- summary/service.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- utils/__init__.py
- .get_by_period
- DSDateInput
- GoogleSheetsDataSource
- DSButton
- maria_cacau/design_system/components/chart/chart_widget.py
- maria_cacau/core/observability.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- maria_cacau/features/cpf_validation/presentation/view.py
- _NavItemButton
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- ._setup_components
- Backend
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- AuthRepository
- call
- v6/components/__init__.py
- CpfValidationView
- _TableView
- DSBadge
- .json
- _SheetsViewModel
- AuthUseCase
- DSTextInput
- SummaryViewModel
- DSTextView
- Maria Cacau — App
- _DateEdit
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
- DSGroupBox
- deliveries/response/example.json
- _RowDelegate
- payments/response/example.json
- CPF Validation
- _header_font
- HomeFeaturesModel
- Delivery
- maria-cacau
- HTTPResponseError
- typing

## God Nodes (most connected - your core abstractions)
1. `DSSelectorBase` - 48 edges
2. `DSTable` - 34 edges
3. `DSInputStyle` - 29 edges
4. `DSSegmented` - 29 edges
5. `SheetModel` - 29 edges
6. `ErrorModel` - 27 edges
7. `DSInputBase` - 25 edges
8. `DataSourceError` - 24 edges
9. `OrderMapper` - 24 edges
10. `HTTPResponse` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `CpfValidationResult`  [INFERRED]
  maria_cacau/features/cpf_validation/README.md → maria_cacau/features/cpf_validation/domain/models.py
- `Responsabilidade das classes` --references--> `CpfValidationController`  [INFERRED]
  maria_cacau/features/cpf_validation/README.md → maria_cacau/features/cpf_validation/presentation/controller.py
- `Responsabilidade das classes` --references--> `CpfValidationView`  [INFERRED]
  maria_cacau/features/cpf_validation/README.md → maria_cacau/features/cpf_validation/presentation/view.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (200 total, 115 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.12
Nodes (13): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, DeliveryCount (+5 more)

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
Cohesion: 0.13
Nodes (4): clear_override(), configure(), override(), HTTPMethod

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

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.09
Nodes (5): FeatureEvents, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 18 - "DSDialog"
Cohesion: 0.19
Nodes (3): DSDialog, DSDialogIcon, asset()

### Community 27 - "API"
Cohesion: 0.14
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "CpfValidationViewModel"
Cohesion: 0.16
Nodes (5): CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel, Responsabilidade das classes

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.09
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, InvalidCredentialsError (+11 more)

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
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 73 - "DSAreaInput"
Cohesion: 0.15
Nodes (3): _AreaEdit, DSAreaInput, DSHeightMode

### Community 74 - "DSButton"
Cohesion: 0.09
Nodes (6): DSLoadingHandler, _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.11
Nodes (9): InvalidDateFormatError, InvalidDateRangeError, _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts() (+1 more)

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.24
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 78 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 79 - "DSSelectInput"
Cohesion: 0.20
Nodes (3): _Combo, DSSelectInput, DSSelectOption

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPResponse"
Cohesion: 0.13
Nodes (10): Backend, Como funciona, Erros, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track() (+2 more)

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.12
Nodes (8): clear_override(), configure(), get_client(), override(), ErrorMessages, HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 90 - "_Band"
Cohesion: 0.16
Nodes (3): _Band, _Header, _pad_left()

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 92 - "DSLabel"
Cohesion: 0.10
Nodes (5): DSSectionHeader, DSLabel, DSNavGroup, DSNavItem, LabelStyle

### Community 93 - "DeliveryController"
Cohesion: 0.11
Nodes (3): FeatureEvents, DeliveryController, DeliveryView

### Community 94 - "DSContainer"
Cohesion: 0.10
Nodes (5): _css_color(), DSContainer, DSContainerStyle, DSEmptyState, _style_for()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (10): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, PaymentItem (+2 more)

### Community 97 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "maria_cacau/features/__init__.py"
Cohesion: 0.28
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.19
Nodes (3): DSGroupBox, DSLabel, DSTextView

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.13
Nodes (8): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel, DSDialogModel

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInputBase"
Cohesion: 0.12
Nodes (7): DSInputBase, _DSInputFrame, _calendar_qss(), DSDateInput, _to_qdate(), DSInputStyle, qss_color()

### Community 111 - "DSStatusType"
Cohesion: 0.09
Nodes (3): DSDot, DSStatusBar, DSStatusType

### Community 113 - "unexpected_error"
Cohesion: 0.14
Nodes (5): _EventBus, unexpected_error(), FeatureEvents, SheetsSignals, SheetsViewModel

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 116 - "SummaryView"
Cohesion: 0.05
Nodes (23): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail (+15 more)

### Community 117 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 119 - "Icon"
Cohesion: 0.08
Nodes (8): DSNotice, _rgba(), _glyph(), IconLabel, paint_chevron(), with_alpha(), Icon, IconSize

### Community 120 - "unexpected_error"
Cohesion: 0.18
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 122 - "StatusBarController"
Cohesion: 0.06
Nodes (8): MainWindow, StatusBarState, DSLabel, StatusBarState, StatusBarController, StatusBarView, StatusBarController, StatusBarView

### Community 123 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.13
Nodes (5): DataSourceNotReadyError, check_connection(), remove_sheet(), select_sheet(), SheetService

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

### Community 132 - "DSDialog"
Cohesion: 0.19
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.11
Nodes (5): Order, PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "summary/service.py"
Cohesion: 0.12
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.12
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 138 - "Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 141 - "utils/__init__.py"
Cohesion: 0.27
Nodes (3): DateFormat, to_datetime(), normalize_decimal()

### Community 143 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 153 - "_NavItemButton"
Cohesion: 0.06
Nodes (3): _NavItemButton, DSSidebar, _make_divider()

### Community 154 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.50
Nodes (4): Auth — `/auth`, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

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
Nodes (6): _band_style(), _text_width(), DSCellKind, DSTableCell, DSTableHeight, DSTableRow

### Community 164 - "DSBadge"
Cohesion: 0.18
Nodes (5): _CapCenteredLabel, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

### Community 165 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 168 - "DSTextInput"
Cohesion: 0.12
Nodes (3): DSTextInput, DSInputType, DSInputValidator

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 178 - "CPF Validation"
Cohesion: 0.40
Nodes (4): Arquitetura, CPF Validation, Fluxo principal, Observabilidade

### Community 179 - "_header_font"
Cohesion: 0.22
Nodes (5): _header_font(), _header_height(), _line_height(), _row_height(), _wrapped_height()

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 806 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **115 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `SheetsRepository`, `.json`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `NetworkError`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DataSourceProtocol` connect `DataSourceProtocol` to `Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py`, `Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSSelectorBase` connect `DSSelectorBase` to `DSSelectorOption`, `.paintEvent`, `.keyPressEvent`, `DSSegmented`, `DSTabs`, `._index_at`, `DSLabel`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._