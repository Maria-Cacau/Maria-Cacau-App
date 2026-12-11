# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 276 files · ~34,041 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .ttf 1, .icns 1)

## Summary
- 2824 nodes · 5837 edges · 198 communities (90 shown, 108 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 558 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6e5a0ff3`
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
- pyqt6_qtwidgets
- deliveries/response/schema.json
- pre-merge.yml
- DeliveryController
- _DSCheckboxItem
- _DSNavItemButton
- _handler.py
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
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
- maria_cacau/features/home/sub_features/summary/data/repository.py
- _DSBand
- maria_cacau/backend/_server.py
- DSSegmented
- DeliveryView
- DSIcon
- OrderMapper
- connect
- code-standardize.yml
- SheetsController
- SummaryView
- DSButton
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
- DSLoadingHandler
- DSTableColumn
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
- NetworkError
- maria_cacau/backend/data_source/__init__.py
- SheetsUseCase
- DSInputBase
- _Slot
- pull_request_template.md
- DSAreaInput
- summary/service.py
- DSDialog
- maria_cacau/core/observability.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- _SheetsViewModel
- SummaryController
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- tables/types.py
- DSLabel
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/backend/features/auth/route.py
- .get_by_period
- CacheStorage
- GoogleSheetsDataSource
- DSDateInput
- DSSectionHeader
- tokens/__init__.py
- SummaryViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- sheets/presentation/controller.py
- maria_cacau/features/auth/presentation/viewmodel.py
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- _DSInputFrame
- Backend
- _DSDateEdit
- maria_cacau/features/auth/data/repository.py
- call
- v6/components/__init__.py
- table.py
- _DSTableView
- DSBadge
- ._refresh_content_widths
- AppInitUseCase
- maria_cacau/features/home/sub_features/summary/domain/signals.py
- DSInputMask
- DSDialog
- ErrorMessages
- Maria Cacau — App
- deliveries/response/example.json
- Summary
- payments/response/example.json
- maria_cacau/core/network/__init__.py
- maria_cacau/backend/features/sheet/route.py
- HomeFeaturesModel
- Delivery
- maria-cacau
- CacheStorage
- _DSAreaEdit

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 84 edges
2. `DSImage` - 51 edges
3. `DSSelectorBase` - 46 edges
4. `qss_color()` - 43 edges
5. `DSSelectInput` - 40 edges
6. `DSTable` - 36 edges
7. `DSPaletteable` - 35 edges
8. `DSBadge` - 30 edges
9. `DSInputBase` - 29 edges
10. `SheetModel` - 29 edges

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

## Communities (198 total, 108 thin omitted)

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
Cohesion: 0.11
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 12 - "sidebar.py"
Cohesion: 0.11
Nodes (5): DSSidebar, _make_divider(), _style_divider(), DSNavGroup, DSNavItem

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.15
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 16 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "DSStatusType"
Cohesion: 0.09
Nodes (3): DSNotice, DSStatusBar, DSStatusType

### Community 27 - "API"
Cohesion: 0.16
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (10): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary (+2 more)

### Community 35 - "CpfValidationController"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.08
Nodes (21): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, InvalidCredentialsError (+13 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "DeliveryController"
Cohesion: 0.13
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 74 - "_DSNavItemButton"
Cohesion: 0.08
Nodes (3): _DSNavItemButton, with_alpha(), _token()

### Community 75 - "_handler.py"
Cohesion: 0.11
Nodes (8): InvalidDateRangeError, _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts(), to_ranges()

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

### Community 82 - "DSImage"
Cohesion: 0.06
Nodes (8): DSImageAsset, _DSIconSpec, DSImage, _DSImageConfig, DSImageLabel, DSImageable, DSIconSize, asset()

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.23
Nodes (5): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, OrderDetail

### Community 90 - "_DSBand"
Cohesion: 0.21
Nodes (3): _band_style(), _pad_left(), _text_color()

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 94 - "DSIcon"
Cohesion: 0.15
Nodes (6): DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 97 - "connect"
Cohesion: 0.15
Nodes (4): connect(), DSTextInput, CpfValidationController, CpfValidationView

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 100 - "SummaryView"
Cohesion: 0.15
Nodes (3): DSComboBox, DSGroupBox, SummaryView

### Community 101 - "DSButton"
Cohesion: 0.11
Nodes (5): DSButton, _with_trailing_space(), DSButtonState, DSButtonType, DSButtonWidth

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.10
Nodes (6): DSButton, DSButtonState, DSComboBox, DSGroupBox, DSLabel, DSTextView

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 104 - "ErrorModel"
Cohesion: 0.15
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 106 - "BackendError"
Cohesion: 0.22
Nodes (7): BackendServer, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 108 - "DeliveryView"
Cohesion: 0.15
Nodes (3): DSDateInput, DeliveryView, DSTextView

### Community 111 - "from_response"
Cohesion: 0.17
Nodes (10): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, OrderDetail, ProductCount (+2 more)

### Community 113 - "DSTableColumn"
Cohesion: 0.15
Nodes (3): _DSBand, _DSRowDelegate, DSTableColumn

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 115 - "utils/__init__.py"
Cohesion: 0.27
Nodes (3): DateFormat, to_datetime(), normalize_decimal()

### Community 119 - "maria_cacau/features/home/sub_features/summary/presentation/viewmodel.py"
Cohesion: 0.21
Nodes (9): DaySummary, ProductCount, ProductsSummary, ProductsViewData, SummaryUseCase, _to_sorted_counts(), _products_lines(), SummaryViewModel (+1 more)

### Community 120 - "SheetModel"
Cohesion: 0.18
Nodes (3): _extract_sheet_id(), SheetModel, SheetsUseCase

### Community 122 - "StatusBarController"
Cohesion: 0.08
Nodes (8): MenuHandler, MainWindow, HomeController, HomeFeaturesModel, HomeView, StatusBarState, StatusBarController, StatusBarView

### Community 123 - "DSPalette"
Cohesion: 0.14
Nodes (6): _calendar_qss(), _DSCompleter, DSPaletteable, DSOption, qss_color(), DSPalette

### Community 124 - "NetworkError"
Cohesion: 0.14
Nodes (4): get_client(), HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.11
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsRepository, PaymentsService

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
Cohesion: 0.13
Nodes (4): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService

### Community 132 - "DSDialog"
Cohesion: 0.20
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "maria_cacau/core/observability.py"
Cohesion: 0.17
Nodes (4): NetworkEvent, track(), AppEvent, _Observability

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.16
Nodes (4): OrdersSummaryAPI, path(), SummaryRepository, NoCachedCredentialsError

### Community 138 - "tables/types.py"
Cohesion: 0.26
Nodes (5): _cell_text(), DSCellKind, DSTableBadge, DSTableCell, DSTableRow

### Community 141 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.25
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 142 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 143 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 148 - "tokens/__init__.py"
Cohesion: 0.11
Nodes (13): DSColorTokens, _DSPalette, DSFontFamily, DSFontFamilyToken, load_fonts(), DSIconStyle, DSLayoutTokens, DSPaletteRole (+5 more)

### Community 149 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.14
Nodes (4): get_deliveries(), to_response(), get_payments_pendent(), get_orders()

### Community 151 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 152 - "sheets/presentation/controller.py"
Cohesion: 0.18
Nodes (5): _EventBus, AppSession, SheetsRepository, FeatureEvents, SheetsSignals

### Community 153 - "maria_cacau/features/auth/presentation/viewmodel.py"
Cohesion: 0.13
Nodes (4): AuthRepository, AuthSignals, AuthUseCase, AuthViewModel

### Community 154 - ".get_by_date"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService, ErrorModel

### Community 155 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 157 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 159 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.11
Nodes (3): SecurityStorage, ConnectAuthAPI, NoCachedCredentialsError

### Community 160 - "call"
Cohesion: 0.14
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call()

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.09
Nodes (4): DSContainer, DSContainerStyle, DSEmptyState, _style_for()

### Community 162 - "table.py"
Cohesion: 0.24
Nodes (8): _check_mode(), _DSHeader, _header_font(), _header_height(), _line_height(), _row_height(), _text_width(), _wrapped_height()

### Community 164 - "DSBadge"
Cohesion: 0.05
Nodes (5): DSBadge, _DSCapCenteredLabel, DSBadgeSize, DSDot, DSBlinkAnimation

### Community 168 - "DSInputMask"
Cohesion: 0.05
Nodes (12): DSTextInput, DSInputType, DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask (+4 more)

### Community 169 - "DSDialog"
Cohesion: 0.22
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
Cohesion: 0.12
Nodes (10): Como funciona, BackendServer, HTTPClientContract, LocalClient, clear_override(), configure(), override(), HTTPResponseError (+2 more)

### Community 179 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.13
Nodes (5): DataSourceNotReadyError, check_connection(), remove_sheet(), select_sheet(), SheetService

### Community 181 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 867 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **108 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `BackendError`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `DSImage` (e.g. with `DSButton` and `DSEmptyState`) actually correct?**
  _`DSImage` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSPalette` connect `DSPalette` to `_Slot`, `DSAreaInput`, `tables/types.py`, `DSLabel`, `sidebar.py`, `DSTable`, `DSStatusType`, `DSSectionHeader`, `DSDateInput`, `tokens/__init__.py`, `_DSInputFrame`, `v6/components/__init__.py`, `table.py`, `DSBadge`, `DSInputMask`, `_DSCheckboxItem`, `_DSNavItemButton`, `DSInputGroup`, `DSSelectInput`, `DSImage`, `_DSBand`, `DSSegmented`, `DSIcon`, `DSButton`, `DSTableColumn`, `DSStatCard`, `DSInputBase`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `v6/components/__init__.py`, `DSButton`, `pyqt6_qtwidgets`, `_DSNavItemButton`, `sidebar.py`, `maria_cacau/core/network/__init__.py`, `DSStatusType`, `DSDateInput`, `DSPalette`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._