# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 277 files · ~34,584 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .ttf 1, .icns 1)

## Summary
- 2856 nodes · 5907 edges · 202 communities (93 shown, 109 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 558 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c9930c57`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/presentation/controller.py
- Enum
- SheetsRepository
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- DSSelectorBase
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- sidebar.py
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
- DeliveryController
- _DSCheckboxItem
- _DSNavItemButton
- _handler.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- DSInputBase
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
- maria_cacau/features/home/sub_features/summary/data/repository.py
- _DSBand
- maria_cacau/backend/_server.py
- DSSegmented
- DeliveryView
- DSTextInput
- OrderMapper
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- connect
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
- unexpected_error
- coordinator.py
- from_response
- DSLoadingHandler
- DSEmptyState
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- utils/__init__.py
- DSStatCard
- SummaryView
- SheetCreateView
- maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py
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
- maria_cacau/core/observability.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- DSNotice
- SummaryController
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- table.py
- DSLabel
- _SheetsViewModel
- with_alpha
- maria_cacau/backend/features/auth/route.py
- .get_by_period
- CacheStorage
- GoogleSheetsDataSource
- maria_cacau/features/__init__.py
- _SheetsGuard
- tokens/__init__.py
- SummaryViewModel
- maria_cacau/core/network/__init__.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- ErrorModel
- maria_cacau/features/auth/presentation/viewmodel.py
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- MenuHandler
- Backend
- DSTextView
- maria_cacau/features/auth/data/repository.py
- call
- v6/components/__init__.py
- DSDateInput
- ds_scrollbar_setup
- DSBadge
- DSScrollBar
- CpfValidationView
- maria_cacau/features/home/sub_features/summary/domain/signals.py
- DSInputMask
- DSDialog
- Maria-Cacau-Contagem/maria_cacau/core/storage/handler.py
- Maria Cacau — App
- CredentialsFormatError
- DSDateInput
- maria_cacau/features/home/sub_features/delivery/presentation/view.py
- deliveries/response/example.json
- Summary
- payments/response/example.json
- HTTPRequest
- maria_cacau/backend/features/sheet/route.py
- HomeFeaturesModel
- Delivery
- maria-cacau
- CPF Validation
- DeliveriesAPI
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- CacheStorage

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 88 edges
2. `DSImage` - 52 edges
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
- `Como funciona` --references--> `HTTPResponse`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_response.py
- `Responsabilidade das classes` --references--> `CpfValidationView`  [INFERRED]
  maria_cacau/features/cpf_validation/README.md → maria_cacau/features/cpf_validation/presentation/view.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (202 total, 109 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 3 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 4 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 5 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.08
Nodes (11): API, clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError, NetworkError (+3 more)

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.12
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 12 - "sidebar.py"
Cohesion: 0.11
Nodes (5): DSSidebar, _make_divider(), _style_divider(), DSNavGroup, DSNavItem

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.14
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 16 - "DSChart"
Cohesion: 0.18
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "DSStatusType"
Cohesion: 0.08
Nodes (3): DSDot, DSStatusBar, DSStatusType

### Community 27 - "API"
Cohesion: 0.12
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.18
Nodes (9): Services, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "CpfValidationController"
Cohesion: 0.11
Nodes (8): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationViewModel, Responsabilidade das classes

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.13
Nodes (15): ApiQuotaExceededError, ApiUnexpectedResponseError, DataSourceError, DataSourceNotReadyError, NetworkTimeoutError, NetworkUnavailableError, PrewarmFailedError, SheetAccessDeniedError (+7 more)

### Community 68 - "StorageHandler"
Cohesion: 0.10
Nodes (3): StorageHandler, AuthSignals, SheetsSignals

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 75 - "_handler.py"
Cohesion: 0.08
Nodes (9): handle_api(), _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges() (+1 more)

### Community 76 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 77 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 78 - "DSInputBase"
Cohesion: 0.06
Nodes (6): DSInputBase, _DSInputFrame, _DSDateEdit, DSDateInput, _to_qdate(), DSInputGroup

### Community 79 - "DSSelectInput"
Cohesion: 0.06
Nodes (4): _DSCompleter, _DSSearchDelegate, _DSCombo, DSSelectInput

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "DSImage"
Cohesion: 0.10
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 89 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.21
Nodes (7): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, OrderDetail, ProductCount, _to_sorted_counts()

### Community 90 - "_DSBand"
Cohesion: 0.10
Nodes (6): _DSBand, _DSHeader, _pad_left(), _text_color(), DSPaletteRole, DSTextStyle

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 94 - "DSTextInput"
Cohesion: 0.11
Nodes (3): DSTextInput, DSInputType, DSInputValidator

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 97 - "connect"
Cohesion: 0.12
Nodes (4): connect(), CpfValidationController, CpfValidationView, SheetCreateView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 99 - "SheetsController"
Cohesion: 0.12
Nodes (3): FeatureEvents, SheetsController, SheetsMenuView

### Community 101 - "DSButton"
Cohesion: 0.10
Nodes (6): _blank_icon(), DSButton, _with_trailing_space(), DSButtonState, DSButtonType, DSButtonWidth

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.22
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 106 - "BackendError"
Cohesion: 0.23
Nodes (7): BackendServer, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 108 - "DeliveryView"
Cohesion: 0.13
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 110 - "coordinator.py"
Cohesion: 0.20
Nodes (3): AppCoordinator, BackendServer, main()

### Community 111 - "from_response"
Cohesion: 0.13
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, OrderDetail (+4 more)

### Community 113 - "DSEmptyState"
Cohesion: 0.12
Nodes (3): DSEmptyState, _style_for(), DSImageLabel

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 119 - "maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py"
Cohesion: 0.26
Nodes (7): DaySummary, ProductsSummary, ProductsViewData, SummaryUseCase, _products_lines(), SummaryViewModel, Responsabilidade das classes

### Community 120 - "SheetModel"
Cohesion: 0.19
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 121 - ".get_pendent"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 122 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 123 - "DSPalette"
Cohesion: 0.15
Nodes (3): DSPaletteable, DSOption, DSPalette

### Community 124 - "HTTPResponse"
Cohesion: 0.13
Nodes (5): ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, HTTPResponse

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.13
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, normalize_decimal()

### Community 126 - "SheetsUseCase"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "DSAreaInput"
Cohesion: 0.20
Nodes (4): _check_mode(), DSAreaInput, _check_mode(), DSSizeMode

### Community 131 - "summary/service.py"
Cohesion: 0.13
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 132 - "DSDialog"
Cohesion: 0.20
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.09
Nodes (8): get_deliveries(), to_response(), _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.12
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 138 - "table.py"
Cohesion: 0.11
Nodes (14): _as_badge(), _band_style(), _DSRowDelegate, _header_font(), _header_height(), _line_height(), _row_height(), _text_width() (+6 more)

### Community 139 - "DSLabel"
Cohesion: 0.10
Nodes (3): DSSectionHeader, DSLabel, DSLabelStyle

### Community 141 - "with_alpha"
Cohesion: 0.15
Nodes (4): DSColorTokens, _DSPalette, with_alpha(), _token()

### Community 142 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.21
Nodes (3): connect(), disconnect(), AuthService

### Community 143 - ".get_by_period"
Cohesion: 0.16
Nodes (4): _cast_numeric(), OrdersSummaryRepository, _to_dataframe(), get_orders()

### Community 146 - "maria_cacau/features/__init__.py"
Cohesion: 0.26
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 147 - "_SheetsGuard"
Cohesion: 0.12
Nodes (6): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetIdInvalidError, _SheetsGuard

### Community 148 - "tokens/__init__.py"
Cohesion: 0.08
Nodes (18): glyph(), icon_font(), paint_icon(), DSImageAsset, DSImageable, paint_drop_icon(), DSFontFamily, DSFontFamilyToken (+10 more)

### Community 149 - "SummaryViewModel"
Cohesion: 0.14
Nodes (3): AuthUseCase, _products_lines(), SummaryViewModel

### Community 150 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.18
Nodes (5): clear_override(), configure(), get_client(), override(), NetworkNotConfiguredError

### Community 151 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 153 - "maria_cacau/features/auth/presentation/viewmodel.py"
Cohesion: 0.15
Nodes (3): _EventBus, AuthUseCase, AuthViewModel

### Community 154 - ".get_by_date"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService, ErrorModel

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.14
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 159 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.09
Nodes (6): AppSession, SecurityStorage, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 160 - "call"
Cohesion: 0.15
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call(), entity(), HTTPResponse

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.10
Nodes (6): DSContainer, DSContainerStyle, DSIconLabel, _calendar_qss(), _orientation_style(), qss_color()

### Community 163 - "ds_scrollbar_setup"
Cohesion: 0.11
Nodes (5): _DSAreaEdit, _DSTableView, _view_qss(), ds_scrollbar_setup(), ds_scrollbar_style()

### Community 164 - "DSBadge"
Cohesion: 0.11
Nodes (3): DSBadge, _DSCapCenteredLabel, DSBadgeSize

### Community 168 - "DSInputMask"
Cohesion: 0.08
Nodes (9): DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask, _format_currency(), _format_pattern() (+1 more)

### Community 169 - "DSDialog"
Cohesion: 0.24
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, DSLabel

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 172 - "CredentialsFormatError"
Cohesion: 0.25
Nodes (3): CredentialsFileCorruptedError, CredentialsFormatError, InvalidCredentialsError

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 178 - "HTTPRequest"
Cohesion: 0.18
Nodes (6): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest

### Community 179 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.19
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 198 - "CPF Validation"
Cohesion: 0.40
Nodes (4): Arquitetura, CPF Validation, Fluxo principal, Observabilidade

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 878 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **109 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `_Slot`, `DSAreaInput`, `DSNotice`, `table.py`, `DSLabel`, `sidebar.py`, `with_alpha`, `DSTable`, `DSStatusType`, `tokens/__init__.py`, `v6/components/__init__.py`, `ds_scrollbar_setup`, `DSBadge`, `_DSCheckboxItem`, `_DSNavItemButton`, `DSInputBase`, `DSSelectInput`, `_DSBand`, `DSTextInput`, `DSButton`, `DSEmptyState`, `DSStatCard`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `DSImage` (e.g. with `DSButton` and `DSEmptyState`) actually correct?**
  _`DSImage` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `v6/components/__init__.py`, `DSButton`, `DSNotice`, `_DSNavItemButton`, `sidebar.py`, `DSInputBase`, `DSEmptyState`, `maria_cacau/features/__init__.py`, `tokens/__init__.py`, `maria_cacau/core/network/__init__.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._