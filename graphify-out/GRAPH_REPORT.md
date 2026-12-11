# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 280 files · ~35,405 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .ttf 1, .icns 1)

## Summary
- 2898 nodes · 6000 edges · 207 communities (86 shown, 121 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 562 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b16c685e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- .log
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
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
- DSButton
- properties
- maria_cacau/backend/data_source/errors/_errors.py
- StorageHandler
- deliveries/response/schema.json
- pre-merge.yml
- DSInputBase
- _DSCheckboxItem
- _DSNavItemButton
- _SheetsViewModel
- empty_state.py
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
- SheetsRepository
- DSTextInput
- OrderMapper
- CpfValidationView
- code-standardize.yml
- SheetsController
- SummaryView
- DSButton
- maria_cacau/features/home/sub_features/delivery/domain/models.py
- payments/response/schema.json
- ErrorModel
- _DSTableModel
- BackendError
- StatusBarController
- DeliveryView
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- coordinator.py
- from_response
- DeliveryController
- _utils.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- maria_cacau/features/auth/presentation/viewmodel.py
- DSStatCard
- DSMaskHandler
- SheetCreateView
- DSDateInput
- SheetModel
- .get_pendent
- StatusBarController
- DSPalette
- NetworkError
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- DSBlinkAnimation
- _Slot
- pull_request_template.md
- DSAreaInput
- summary/service.py
- DSDialog
- maria_cacau/core/observability.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- DSNotice
- masks/types.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- tables/types.py
- DSLabel
- SheetCreateView
- v6/components/__init__.py
- unexpected_error
- .get_by_period
- .pre_login
- GoogleSheetsDataSource
- maria_cacau/features/__init__.py
- DSMaskable
- DSIcon
- SummaryViewModel
- DSDot
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- _DSInputFrame
- sheets/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- MenuHandler
- Backend
- maria_cacau/design_system/components/__init__.py
- maria_cacau/features/auth/data/repository.py
- _DSSearchDelegate
- v6/components/__init__.py
- _DSHeader
- DSPalette
- DSBadge
- DSScrollBar
- CacheStorage
- ._refresh_content_widths
- DSInputMask
- ._paint_initials
- .__init__
- Maria Cacau — App
- DSTableColumn
- _DSCombo
- MainWindow
- deliveries/response/example.json
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- payments/response/example.json
- maria_cacau/core/network/__init__.py
- maria_cacau/backend/features/sheet/route.py
- HomeFeaturesModel
- .get_by_date
- maria-cacau
- ._compute_widths
- _DSDateEdit
- CacheStorage
- Delivery
- DeliveryView
- DSInputValidator
- _DSAreaEdit
- _DSTableView

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 92 edges
2. `DSImage` - 59 edges
3. `DSSelectorBase` - 46 edges
4. `qss_color()` - 42 edges
5. `DSSelectInput` - 40 edges
6. `DSPaletteable` - 39 edges
7. `DSTable` - 36 edges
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
- `Responsabilidade das classes` --references--> `DeliveriesAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py
- `Responsabilidade das classes` --references--> `PaymentsPendentAPI`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/home/sub_features/delivery/data/apis.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (207 total, 121 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - ".log"
Cohesion: 0.13
Nodes (3): connect(), DeliveryController, SummaryController

### Community 2 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (5): DeliveriesSummary, DeliveryCount, DeliveryViewData, PendentOrder, view_title()

### Community 3 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 4 - "SheetsRepository"
Cohesion: 0.28
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 5 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (13): API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError (+5 more)

### Community 8 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 11 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.13
Nodes (6): CpfValidationResult, CpfValidationSignals, DeliverySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 12 - "tokens/__init__.py"
Cohesion: 0.07
Nodes (14): _text_color(), DSColorTokens, _DSPalette, with_alpha(), DSFontFamily, DSFontFamilyToken, load_fonts(), DSLayoutTokens (+6 more)

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.16
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 16 - "DSChart"
Cohesion: 0.18
Nodes (3): DSChartType, DSChart, _short_label()

### Community 27 - "API"
Cohesion: 0.13
Nodes (4): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 35 - "DSButton"
Cohesion: 0.05
Nodes (16): DSButton, DSButtonState, DSLoadingHandler, FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf() (+8 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.07
Nodes (24): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+16 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 76 - "empty_state.py"
Cohesion: 0.12
Nodes (4): DSContainerStyle, DSEmptyState, _style_for(), DSShadows

### Community 77 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "DSImage"
Cohesion: 0.05
Nodes (8): DSAvatar, DSAvatarProfile, DSImageAsset, _DSIconSpec, DSImage, _DSImageConfig, DSImageable, asset()

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "SummaryController"
Cohesion: 0.06
Nodes (23): Services, OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail (+15 more)

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 93 - "SheetsRepository"
Cohesion: 0.17
Nodes (5): AppSession, AppInitUseCase, SelectSheetAPI, _extract_sheet_id(), SheetsRepository

### Community 95 - "OrderMapper"
Cohesion: 0.19
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 97 - "CpfValidationView"
Cohesion: 0.14
Nodes (4): DSDateInput, DSTextInput, CpfValidationController, CpfValidationView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 101 - "DSButton"
Cohesion: 0.10
Nodes (6): _blank_icon(), DSButton, _with_trailing_space(), DSButtonState, DSButtonType, DSButtonWidth

### Community 102 - "maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.13
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 106 - "BackendError"
Cohesion: 0.23
Nodes (7): BackendServer, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "StatusBarController"
Cohesion: 0.10
Nodes (4): StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 108 - "DeliveryView"
Cohesion: 0.13
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 109 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.29
Nodes (3): get_deliveries(), to_response(), get_orders()

### Community 110 - "coordinator.py"
Cohesion: 0.22
Nodes (3): AppCoordinator, BackendServer, main()

### Community 111 - "from_response"
Cohesion: 0.12
Nodes (12): OrdersSummaryAPI, DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, SummaryRepository, DaySummary (+4 more)

### Community 112 - "DeliveryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 113 - "_utils.py"
Cohesion: 0.12
Nodes (7): _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges()

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.36
Nodes (5): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer

### Community 115 - "maria_cacau/features/auth/presentation/viewmodel.py"
Cohesion: 0.13
Nodes (3): AuthSignals, AuthUseCase, AuthViewModel

### Community 121 - ".get_pendent"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 122 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 124 - "NetworkError"
Cohesion: 0.14
Nodes (4): get_client(), HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.12
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, normalize_decimal()

### Community 126 - "SheetsUseCase"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "DSAreaInput"
Cohesion: 0.21
Nodes (3): _check_mode(), DSAreaInput, DSSizeMode

### Community 131 - "summary/service.py"
Cohesion: 0.11
Nodes (6): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService, DateFormat, to_datetime()

### Community 132 - "DSDialog"
Cohesion: 0.19
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "maria_cacau/core/observability.py"
Cohesion: 0.17
Nodes (4): NetworkEvent, track(), AppEvent, _Observability

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 136 - "masks/types.py"
Cohesion: 0.24
Nodes (5): DSComposedSpec, DSCurrencySpec, DSDigitSpec, _format_currency(), only_digits()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.13
Nodes (7): DeliveriesAPI, DisconnectAuthAPI, path(), PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI, OrdersRepository

### Community 138 - "tables/types.py"
Cohesion: 0.26
Nodes (7): _band_style(), _cell_text(), _check_mode(), DSCellKind, DSTableBadge, DSTableCell, DSTableRow

### Community 139 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSSectionHeader, DSLabel, DSLabelStyle

### Community 141 - "v6/components/__init__.py"
Cohesion: 0.10
Nodes (5): DSSidebar, _make_divider(), _style_divider(), DSNavGroup, DSNavItem

### Community 143 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 144 - ".pre_login"
Cohesion: 0.14
Nodes (4): ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 145 - "GoogleSheetsDataSource"
Cohesion: 0.14
Nodes (3): GoogleSheetsDataSource, fetch(), _SheetsViewModel

### Community 146 - "maria_cacau/features/__init__.py"
Cohesion: 0.33
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 148 - "DSIcon"
Cohesion: 0.11
Nodes (9): DSIconLabel, glyph(), icon_font(), paint_icon(), DSImageLabel, paint_drop_icon(), DSIcon, DSIconSize (+1 more)

### Community 149 - "SummaryViewModel"
Cohesion: 0.22
Nodes (4): ProductsViewData, SummarySignals, _products_lines(), SummaryViewModel

### Community 151 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.22
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 153 - "sheets/presentation/controller.py"
Cohesion: 0.25
Nodes (3): _EventBus, FeatureEvents, SheetsSignals

### Community 154 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesMapper, DeliveriesService

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.24
Nodes (3): DeliveryModel, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 158 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSLabel (+1 more)

### Community 159 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.11
Nodes (4): SecurityStorage, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError

### Community 162 - "_DSHeader"
Cohesion: 0.24
Nodes (5): _DSHeader, _header_font(), _header_height(), _line_height(), _wrapped_height()

### Community 163 - "DSPalette"
Cohesion: 0.13
Nodes (7): _calendar_qss(), _DSCompleter, _view_qss(), ds_scrollbar_style(), _orientation_style(), qss_color(), DSPalette

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 172 - "DSTableColumn"
Cohesion: 0.22
Nodes (3): _DSRowDelegate, _row_height(), DSTableColumn

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 178 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.11
Nodes (10): Como funciona, HTTPClientContract, LocalClient, clear_override(), configure(), override(), ErrorMessages, HTTPResponseError (+2 more)

### Community 179 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.10
Nodes (6): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService

### Community 202 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 902 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **121 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `_Slot`, `DSAreaInput`, `DSNotice`, `tables/types.py`, `DSLabel`, `tokens/__init__.py`, `DSSelectable`, `v6/components/__init__.py`, `DSTable`, `DSStatusType`, `_DSInputFrame`, `_DSSearchDelegate`, `v6/components/__init__.py`, `_DSHeader`, `.__init__`, `DSTableColumn`, `.__init__`, `DSInputBase`, `_DSCheckboxItem`, `_DSNavItemButton`, `empty_state.py`, `DSInputGroup`, `DSImage`, `DSTabs`, `DSSegmented`, `DSTextInput`, `DSButton`, `DSStatCard`, `DSDateInput`, `DSPalette`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSPalette`, `DSButton`, `DSNotice`, `_DSNavItemButton`, `tokens/__init__.py`, `empty_state.py`, `v6/components/__init__.py`, `maria_cacau/features/__init__.py`, `DSIcon`, `DSDateInput`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13438735177865613 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `SummaryView`, `DeliveryView`, `AuthController`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._