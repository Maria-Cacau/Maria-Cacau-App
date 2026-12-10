# Graph Report - Maria-Cacau-App  (2026-12-10)

## Corpus Check
- 258 files · ~28,282 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2489 nodes · 4924 edges · 185 communities (83 shown, 102 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 530 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5cadcf08`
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
- StatusBarController
- SheetCreateView
- DSTable
- maria_cacau/features/auth/presentation/controller.py
- DSChart
- SecurityStorage
- maria_cacau/design_system/components/alerts/dialog.py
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
- maria_cacau/backend/features/auth/route.py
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
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- DSSelectorOption
- code-standardize.yml
- SheetsController
- SummaryView
- DSSidebar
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
- DeliveryViewModel
- maria_cacau/features/home/sub_features/summary/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- SheetCreateView
- Icon
- unexpected_error
- MenuHandler
- StatusBarController
- maria_cacau/backend/features/sheet/route.py
- CacheStorage
- maria_cacau/backend/data_source/__init__.py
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
- flask
- _SheetsGuard
- maria_cacau/core/observability.py
- ._apply_row_heights
- .get_by_period
- maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- .initialize
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- Summary
- _NavItemButton
- .get_by_date
- AuthUseCase
- Backend
- AuthRepository
- .pre_login
- v6/components/__init__.py
- _SheetsViewModel
- _TableView
- DSBadge
- Maria Cacau — App
- _Palette
- deliveries/response/example.json
- _RowDelegate
- payments/response/example.json
- HomeFeaturesModel
- maria-cacau
- HTTPResponse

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
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Como funciona` --references--> `LocalClient`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_client.py
- `Como funciona` --references--> `HTTPRequest`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_request.py
- `Como funciona` --references--> `HTTPResponse`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/core/network/_response.py

## Import Cycles
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`

## Communities (185 total, 102 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "from_response"
Cohesion: 0.14
Nodes (10): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DeliveriesSummary, DeliveryCount (+2 more)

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
Cohesion: 0.06
Nodes (11): API, clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError, NetworkError (+3 more)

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

### Community 12 - "StatusBarController"
Cohesion: 0.08
Nodes (5): MainWindow, StatusBarState, DSLabel, StatusBarController, StatusBarView

### Community 13 - "SheetCreateView"
Cohesion: 0.09
Nodes (5): connect(), DSTextInput, CpfValidationController, CpfValidationView, SheetCreateView

### Community 15 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.08
Nodes (6): FeatureEvents, AuthSignals, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 16 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 18 - "maria_cacau/design_system/components/alerts/dialog.py"
Cohesion: 0.25
Nodes (3): DSDialogIcon, DSDialogModel, asset()

### Community 27 - "API"
Cohesion: 0.14
Nodes (3): HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI

### Community 28 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.05
Nodes (22): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, PaymentsMapper, OrdersRepository, FeatureEvents (+14 more)

### Community 35 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 44 - "properties"
Cohesion: 0.06
Nodes (34): $ref, $ref, $ref, $ref, $ref, type, items, minItems (+26 more)

### Community 58 - "DataSourceError"
Cohesion: 0.12
Nodes (15): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, InvalidCredentialsError, NetworkTimeoutError, NetworkUnavailableError (+7 more)

### Community 69 - "tokens/__init__.py"
Cohesion: 0.14
Nodes (11): ColorTokens, FontFamily, FontFamilyToken, load_fonts(), IconStyle, LayoutTokens, ShadowConfig, Shadows (+3 more)

### Community 70 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 71 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 72 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.14
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 73 - "maria_cacau/core/error/__init__.py"
Cohesion: 0.20
Nodes (6): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok(), unexpected_error()

### Community 74 - "DSButton"
Cohesion: 0.09
Nodes (6): DSLoadingHandler, _ButtonPalette, DSButton, DSButtonState, DSButtonType, DSButtonWidth

### Community 75 - "_utils.py"
Cohesion: 0.13
Nodes (7): handle_api(), _is_valid_date(), date_range(), DateFormat, normalize_date(), to_datetime(), to_dicts()

### Community 76 - "maria_cacau/features/__init__.py"
Cohesion: 0.28
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 77 - "_SheetsViewModel"
Cohesion: 0.19
Nodes (3): UnexpectedSheetStructureError, to_ranges(), _SheetsViewModel

### Community 78 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 80 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 81 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 82 - "HTTPResponse"
Cohesion: 0.33
Nodes (3): HTTPClientContract, LocalClient, HTTPRequest

### Community 83 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 86 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 89 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.13
Nodes (6): clear_override(), override(), ErrorMessages, HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 91 - "maria_cacau/backend/_server.py"
Cohesion: 0.29
Nodes (6): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 92 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSSectionHeader, DSLabel, LabelStyle

### Community 94 - "DSContainer"
Cohesion: 0.16
Nodes (4): _css_color(), DSContainer, DSContainerStyle, _style_for()

### Community 95 - "OrderMapper"
Cohesion: 0.23
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Order (+3 more)

### Community 98 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 100 - "SummaryView"
Cohesion: 0.13
Nodes (3): DSComboBox, SummaryView, DSTextView

### Community 101 - "DSSidebar"
Cohesion: 0.12
Nodes (4): DSSidebar, _make_divider(), DSNavGroup, DSNavItem

### Community 102 - "maria_cacau/design_system/components/__init__.py"
Cohesion: 0.08
Nodes (9): DSDialog, DSButton, DSButtonState, DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSLabel (+1 more)

### Community 103 - "payments/response/schema.json"
Cohesion: 0.15
Nodes (12): $ref, items, type, properties, orders, total, required, $schema (+4 more)

### Community 106 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 107 - "DSInputBase"
Cohesion: 0.06
Nodes (12): DSInputBase, _DSInputFrame, _calendar_qss(), _DateEdit, DSDateInput, _to_qdate(), DSInputStyle, DSTextInput (+4 more)

### Community 108 - "DeliveryView"
Cohesion: 0.16
Nodes (3): DSGroupBox, DSDateInput, DeliveryView

### Community 111 - "DSStatusType"
Cohesion: 0.06
Nodes (5): DSNotice, _rgba(), DSDot, DSStatusBar, DSStatusType

### Community 114 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 116 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.17
Nodes (8): OrdersSummaryAPI, ErrorMapper, OrdersSummaryMapper, SummaryRepository, DaySummary, OrderDetail, ProductCount, _to_sorted_counts()

### Community 117 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.08
Nodes (11): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, CpfValidationSignals, DeliverySignals, SummarySignals (+3 more)

### Community 119 - "Icon"
Cohesion: 0.11
Nodes (5): DSEmptyState, _glyph(), IconLabel, Icon, IconSize

### Community 120 - "unexpected_error"
Cohesion: 0.17
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 122 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 123 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 125 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.14
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 126 - "SheetsUseCase"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 129 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 130 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.31
Nodes (6): ProductsSummary, ProductsViewData, SummaryUseCase, _products_lines(), SummaryViewModel, Responsabilidade das classes

### Community 132 - "DSDialog"
Cohesion: 0.20
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 133 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 135 - "pyqt6_qtwidgets"
Cohesion: 0.10
Nodes (5): _EventBus, DeliverySignals, SummarySignals, FeatureEvents, SheetsSignals

### Community 136 - "summary/service.py"
Cohesion: 0.09
Nodes (7): OrdersSummaryRepository, get_orders(), OrdersMapper, OrdersService, DateFormat, to_datetime(), normalize_decimal()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.13
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 140 - "_SheetsGuard"
Cohesion: 0.12
Nodes (6): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetIdInvalidError, _SheetsGuard

### Community 142 - "._apply_row_heights"
Cohesion: 0.16
Nodes (5): _Header, _header_font(), _header_height(), _text_width(), _wrapped_height()

### Community 143 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 150 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 151 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 154 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 155 - "AuthUseCase"
Cohesion: 0.12
Nodes (3): DeliveryModel, AuthUseCase, DeliveryUseCase

### Community 157 - "Backend"
Cohesion: 0.15
Nodes (9): Auth — `/auth`, Backend, Como funciona, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`, BackendServer (+1 more)

### Community 159 - "AuthRepository"
Cohesion: 0.13
Nodes (5): AppSession, ConnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 160 - ".pre_login"
Cohesion: 0.15
Nodes (7): BackendServer, ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call(), entity(), HTTPResponse

### Community 161 - "v6/components/__init__.py"
Cohesion: 0.41
Nodes (5): _band_style(), DSCellKind, DSTableCell, DSTableHeight, DSTableRow

### Community 164 - "DSBadge"
Cohesion: 0.18
Nodes (5): _CapCenteredLabel, DSBadge, _rgba(), DSBadgeStyle, DSBadgeSize

### Community 171 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 175 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 176 - "_RowDelegate"
Cohesion: 0.19
Nodes (4): _line_height(), _row_height(), _RowDelegate, DSTableColumn

### Community 177 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 199 - "HTTPResponse"
Cohesion: 0.20
Nodes (4): API, get_client(), HTTPResponseError, HTTPResponse

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 790 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **102 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `.pre_login` to `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DSTable` (e.g. with `DSCellKind` and `DSTableColumn`) actually correct?**
  _`DSTable` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSSelectorBase` connect `DSSelectorBase` to `v6/components/__init__.py`, `DSSelectorOption`, `.keyPressEvent`, `DSTabs`, `DSSegmented`, `._index_at`, `.paintEvent`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `HTTPResponseError` connect `Maria-Cacau-Contagem/maria_cacau/core/network/api.py` to `.pre_login`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._