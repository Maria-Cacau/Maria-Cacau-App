# Graph Report - Maria-Cacau-App  (2026-12-12)

## Corpus Check
- 251 files · ~25,751 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2426 nodes · 4616 edges · 193 communities (92 shown, 101 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 560 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eae9a106`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- StatusBarController
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- DSChart
- ConversionOrderModel
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- shared/mapper.py
- SummaryView
- conversion/service.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- _make_day_group
- dataclasses
- typing
- app-ci.yml
- maria_cacau/core/network/__init__.py
- maria_cacau/core/error/errors.py
- maria_cacau/backend/features/sheet/route.py
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- _utils.py
- clear-cache
- utils/__init__.py
- AppCoordinator
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/features/auth/data/repository.py
- bump
- meta_conversion/presentation/controller.py
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- StatusBarController
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SummaryViewModel
- pre-merge.yml
- validation.py
- AuthViewModel
- maria_cacau/backend/features/auth/route.py
- DSDialog
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- PaymentsRepository
- _usage.py
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- SheetsController
- payments/response/schema.json
- payload.py
- StorageIndex
- errors/_handler.py
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- bump
- list/schema.json
- unexpected_error
- SecurityStorage
- connect
- from_response
- unexpected_error
- DSButton
- pyqt6_qtwidgets
- code-standardize.yml
- design_system_legacy/components/__init__.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- design_system/components/chart/chart_widget.py
- .get_by_date
- to_datetime
- DeliveryView
- CacheStorage
- StorageHandler
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- storage/handler.py
- BackendError
- AuthUseCase
- SheetCreateView
- DeliveriesService
- maria_cacau/core/storage/__init__.py
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- KeychainStorage
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- DSTextView
- _SheetsViewModel
- policies
- summary/domain/use_case.py
- NetworkError
- MetaConversionView
- pull_request_template.md
- DSTextView
- DSDateInput
- design_system/components/buttons/states.py
- Maria Cacau — App
- deliveries/response/example.json
- .json
- .get_by_date
- AppCoordinator
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- maria_cacau/features/home/sub_features/summary/data/repository.py
- HomeFeaturesModel
- _events.py
- maria-cacau
- FileStorage
- dataclasses
- CacheStorage
- item/example.json
- address
- financial
- FeatureEvents
- customer
- delivery
- receiver
- customization
- item/schema.json
- list/example.json
- meta

## God Nodes (most connected - your core abstractions)
1. `ErrorModel` - 30 edges
2. `SheetModel` - 29 edges
3. `DataSourceError` - 28 edges
4. `HTTPResponse` - 28 edges
5. `_SheetsViewModel` - 27 edges
6. `API` - 26 edges
7. `MetaConversionView` - 25 edges
8. `SummaryView` - 23 edges
9. `SheetsController` - 23 edges
10. `unexpected_error()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorMapper`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/features/_shared/error_mapper.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (193 total, 101 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 2 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_orders()

### Community 3 - "AuthController"
Cohesion: 0.16
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 5 - "SheetsRepository"
Cohesion: 0.20
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.06
Nodes (8): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService, _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 11 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 12 - "ConversionOrderModel"
Cohesion: 0.16
Nodes (4): OrderMapper, MetaConversionRepository, ConversionOrderModel, ConversionState

### Community 13 - "Enum"
Cohesion: 0.27
Nodes (4): DSDialogIcon, DSDialogModel, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.24
Nodes (7): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "shared/mapper.py"
Cohesion: 0.06
Nodes (24): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, OrderMapper, Auth — `/auth` (+16 more)

### Community 41 - "SummaryView"
Cohesion: 0.18
Nodes (3): _current_week(), _make_groups_layout(), SummaryView

### Community 55 - "conversion/service.py"
Cohesion: 0.14
Nodes (6): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.06
Nodes (25): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+17 more)

### Community 66 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 67 - "_make_day_group"
Cohesion: 0.23
Nodes (6): _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_groups_page(), _make_order_group()

### Community 68 - "dataclasses"
Cohesion: 0.21
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (13): Como funciona, BackendServer, HTTPClientContract, LocalClient, clear_override(), configure(), override(), ErrorMessages (+5 more)

### Community 72 - "maria_cacau/core/error/errors.py"
Cohesion: 0.10
Nodes (9): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel, InvalidMetaCredentialsError (+1 more)

### Community 73 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.18
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.16
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "_utils.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 79 - "AppCoordinator"
Cohesion: 0.06
Nodes (8): MainWindow, StatusBarState, AppCoordinator, MenuHandler, MainWindow, main(), StatusBarController, StatusBarView

### Community 80 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.05
Nodes (25): format_brl(), DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+17 more)

### Community 81 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.16
Nodes (3): AppSession, AuthRepository, AppInitUseCase

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "meta_conversion/presentation/controller.py"
Cohesion: 0.14
Nodes (4): AppEvent, _Observability, FeatureEvents, MetaConversionSignals

### Community 84 - "call"
Cohesion: 0.11
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase, call()

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "StatusBarController"
Cohesion: 0.11
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+1 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "validation.py"
Cohesion: 0.16
Nodes (13): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+5 more)

### Community 95 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 97 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 98 - "PaymentsRepository"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 99 - "_usage.py"
Cohesion: 0.24
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.13
Nodes (5): save_text_file(), ReportControllerMixin, _ReportPopup, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (4): SheetColumnNotFoundError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.10
Nodes (7): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI, ConversionAPI, OrderAPI, RemoveSheetAPI

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "payload.py"
Cohesion: 0.22
Nodes (4): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal()

### Community 111 - "unexpected_error"
Cohesion: 0.18
Nodes (5): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 112 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 117 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.08
Nodes (18): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper (+10 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 121 - "pyqt6_qtwidgets"
Cohesion: 0.12
Nodes (3): _EventBus, AuthSignals, SheetsSignals

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "design_system_legacy/components/__init__.py"
Cohesion: 0.09
Nodes (7): DSButton, DSButtonState, DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSLabel

### Community 124 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 125 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 132 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 140 - "maria_cacau/core/storage/__init__.py"
Cohesion: 0.20
Nodes (3): StorageKey, resolve(), StorageLocation

### Community 141 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.11
Nodes (11): FeatureEvents, ProductsSummaryModel, SummarySignals, SummaryUseCase, SummaryController, SummaryViewModel, Arquitetura, Fluxo de erro (+3 more)

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "summary/domain/use_case.py"
Cohesion: 0.14
Nodes (7): format_int(), DayModel, ProductRowModel, SummaryStatsModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 148 - "NetworkError"
Cohesion: 0.14
Nodes (4): get_client(), HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.13
Nodes (3): FeatureEvents, AuthController, AuthView

### Community 161 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.19
Nodes (5): Services, OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel

### Community 182 - "dataclasses"
Cohesion: 0.14
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 197 - "customization"
Cohesion: 0.40
Nodes (5): customization, box_art, box_name, label_name, label_theme

### Community 198 - "item/schema.json"
Cohesion: 0.40
Nodes (4): description, $ref, $schema, title

### Community 199 - "list/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 201 - "meta"
Cohesion: 0.67
Nodes (3): meta, sent_at, status

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 840 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **101 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`, `from_response`, `.json`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `_SheetsViewModel` connect `_SheetsViewModel` to `maria_cacau/backend/data_source/errors/_errors.py`, `maria_cacau/backend/data_source/__init__.py`, `errors/_handler.py`, `GoogleSheetsDataSource`, `conversion/service.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._