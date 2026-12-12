# Graph Report - Maria-Cacau-App  (2026-12-12)

## Corpus Check
- 222 files · ~23,242 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2271 nodes · 4199 edges · 202 communities (95 shown, 107 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 511 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `76f61688`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- StatusBarController
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _utils.py
- meta_conversion/data/repository.py
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- orders/service.py
- SummaryView
- conversion/service.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- _SheetsGuard
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- maria_cacau/backend/features/sheet/route.py
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- clear-cache
- utils/__init__.py
- AppCoordinator
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SheetsRepository
- bump
- HTTPRequest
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
- maria_cacau/features/auth/data/repository.py
- shared/mapper.py
- DSDialog
- DeliveryViewModel
- PaymentsRepository
- unexpected_error
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- to_response
- payments/response/schema.json
- payload.py
- StorageIndex
- OrderMapper
- SheetsController
- meta/repository.py
- bump
- list/schema.json
- StatusBarController
- NetworkError
- connect
- from_response
- unexpected_error
- storage/handler.py
- maria_cacau/features/home/sub_features/summary/presentation/view.py
- code-standardize.yml
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- CacheStorage
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- DeliveryView
- CacheStorage
- StorageHandler
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- SheetsMenuView
- BackendError
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- API
- unexpected_error
- maria_cacau/core/storage/__init__.py
- SummaryController
- KeychainStorage
- typing
- .initialize
- _SheetsViewModel
- policies
- format_int
- AuthUseCase
- pull_request_template.md
- Backend
- SheetModel
- design_system/components/chart/chart_widget.py
- Maria Cacau — App
- deliveries/response/example.json
- Delivery
- .get_by_date
- .get_by_period
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- maria_cacau/features/home/sub_features/summary/data/repository.py
- HomeFeaturesModel
- DSTextView
- design_system/components/buttons/states.py
- maria-cacau
- DSComboBox
- DSLabel
- FileStorage
- dataclasses
- _events.py
- maria_cacau/features/home/sub_features/summary/domain/events.py
- item/example.json
- address
- financial
- meta_conversion/domain/events.py
- sheets/presentation/controller.py
- .json
- customer
- delivery
- receiver
- customization
- item/schema.json
- list/example.json
- meta

## God Nodes (most connected - your core abstractions)
1. `SheetModel` - 29 edges
2. `DataSourceError` - 28 edges
3. `HTTPResponse` - 28 edges
4. `_SheetsViewModel` - 27 edges
5. `ErrorModel` - 26 edges
6. `API` - 26 edges
7. `SheetsController` - 25 edges
8. `SummaryView` - 23 edges
9. `unexpected_error()` - 22 edges
10. `DataSourceError` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py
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

## Communities (202 total, 107 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.16
Nodes (3): CpfValidationSignals, DeliverySignals, SummarySignals

### Community 2 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.13
Nodes (4): FeatureEvents, DeliverySummaryModel, DeliveryController, DeliveryView

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (4): connect(), AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.14
Nodes (3): clear_override(), configure(), override()

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 11 - "_utils.py"
Cohesion: 0.19
Nodes (5): date_range(), DateFormat, normalize_header(), to_datetime(), to_ranges()

### Community 12 - "meta_conversion/data/repository.py"
Cohesion: 0.11
Nodes (7): Services, OrderMapper, MetaConversionRepository, ConversionOrderModel, ConversionState, MetaConversionUseCase, MetaConversionViewModel

### Community 13 - "Enum"
Cohesion: 0.27
Nodes (4): DSDialogIcon, DSDialogModel, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.18
Nodes (9): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), log_usage() (+1 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "orders/service.py"
Cohesion: 0.16
Nodes (7): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, Order

### Community 41 - "SummaryView"
Cohesion: 0.18
Nodes (5): ProductsSummaryModel, _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "conversion/service.py"
Cohesion: 0.15
Nodes (5): ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+11 more)

### Community 67 - "_make_day_group"
Cohesion: 0.24
Nodes (6): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 68 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.16
Nodes (8): format_brl(), DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), DeliveryUseCase, _table_row(), DeliveryViewModel

### Community 69 - "_SheetsGuard"
Cohesion: 0.10
Nodes (9): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetFieldNotWritableError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard (+1 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (9): clear_override(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+1 more)

### Community 72 - "ErrorModel"
Cohesion: 0.06
Nodes (11): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel, AuthUseCase (+3 more)

### Community 73 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.10
Nodes (6): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.15
Nodes (7): PaymentCols, ProductCols, SheetCols, SheetTabs, ApiUsage, current_api_usage(), start_api_usage()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 79 - "AppCoordinator"
Cohesion: 0.07
Nodes (11): AppCoordinator, MainWindow, BackendServer, AppCoordinator, MenuHandler, MainWindow, BackendServer, configure() (+3 more)

### Community 80 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.12
Nodes (10): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel (+2 more)

### Community 81 - "SheetsRepository"
Cohesion: 0.16
Nodes (5): AppSession, RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "HTTPRequest"
Cohesion: 0.17
Nodes (7): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 84 - "call"
Cohesion: 0.23
Nodes (4): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call()

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.12
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "StatusBarController"
Cohesion: 0.12
Nodes (8): HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items(), SidebarView

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.11
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "SummaryViewModel"
Cohesion: 0.22
Nodes (6): DaySummary, OrderDetail, ProductsSummary, ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "validation.py"
Cohesion: 0.21
Nodes (9): ConversionError, MetaNotConfiguredError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate() (+1 more)

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.14
Nodes (4): ConnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError

### Community 95 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 97 - "DeliveryViewModel"
Cohesion: 0.19
Nodes (4): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 98 - "PaymentsRepository"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 99 - "unexpected_error"
Cohesion: 0.18
Nodes (3): unexpected_error(), SheetsUseCase, SheetsViewModel

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.15
Nodes (4): save_text_file(), ReportControllerMixin, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (5): SheetColumnNotFoundError, handle_api(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.09
Nodes (5): API, DisconnectAuthAPI, OrdersSummaryAPI, ConversionAPI, OrderAPI

### Community 106 - "to_response"
Cohesion: 0.22
Nodes (4): get_deliveries(), to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "payload.py"
Cohesion: 0.18
Nodes (5): build_event(), event_id_from_order_number(), event_time_from_payment_date(), DateFormat, to_datetime()

### Community 112 - "meta/repository.py"
Cohesion: 0.25
Nodes (5): MetaAuthError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "StatusBarController"
Cohesion: 0.14
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 116 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 117 - "connect"
Cohesion: 0.16
Nodes (3): DSTextInput, CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.15
Nodes (10): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentOrder (+2 more)

### Community 120 - "storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (4): OrdersSummaryAPI, path(), SummaryRepository, NoCachedCredentialsError

### Community 128 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.23
Nodes (7): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), ErrorModel, BackendError, generic_mapper(), translate()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 138 - "API"
Cohesion: 0.36
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 140 - "maria_cacau/core/storage/__init__.py"
Cohesion: 0.20
Nodes (3): StorageKey, resolve(), StorageLocation

### Community 141 - "SummaryController"
Cohesion: 0.14
Nodes (8): SummaryUseCase, SummaryController, SummaryViewModel, Arquitetura, Fluxo de erro, Fluxo principal, Responsabilidade das classes, Summary

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 157 - ".get_by_date"
Cohesion: 0.13
Nodes (5): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService

### Community 158 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.14
Nodes (3): _Observability, FeatureEvents, AuthSignals

### Community 161 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.21
Nodes (7): OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 182 - "dataclasses"
Cohesion: 0.06
Nodes (16): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, CpfValidationResult, CpfValidationSignals (+8 more)

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 189 - "sheets/presentation/controller.py"
Cohesion: 0.23
Nodes (3): _EventBus, FeatureEvents, SheetsSignals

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 806 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **107 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `SheetsRepository`, `API`, `AppCoordinator`, `NetworkError`, `.json`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `ErrorModel` connect `ErrorModel` to `maria_cacau/features/auth/presentation/controller.py`, `unexpected_error`, `maria_cacau/features/home/sub_features/delivery/domain/use_case.py`, `meta_conversion/data/repository.py`, `SummaryController`, `maria_cacau/features/home/sub_features/delivery/data/repository.py`, `maria_cacau/features/home/sub_features/summary/presentation/view.py`, `sheets/presentation/controller.py`, `maria_cacau/features/auth/data/repository.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `HTTPResponse` (e.g. with `Como funciona` and `API`) actually correct?**
  _`HTTPResponse` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `maria_cacau/features/home/sub_features/delivery/presentation/controller.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12873563218390804 - nodes in this community are weakly interconnected._