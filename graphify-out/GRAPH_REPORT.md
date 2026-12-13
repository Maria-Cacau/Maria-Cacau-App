# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 242 files · ~25,403 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2401 nodes · 4472 edges · 201 communities (102 shown, 99 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 535 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8ef99a4c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- DeliveryViewModel
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- connect
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- StatusBarController
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- CpfValidationUseCase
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
- .send
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- _sheets.py
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- meta/repository.py
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- conftest.py
- clear-cache
- utils/__init__.py
- MainWindow
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- ProductsScreen
- bump
- HTTPRequest
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- DeliveryView
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- pre-merge.yml
- validation.py
- maria_cacau/features/auth/data/repository.py
- shared/mapper.py
- DSDialog
- _utils.py
- PaymentsRepository
- typing
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- to_response
- payments/response/schema.json
- meta_conversion/presentation/viewmodel.py
- SecurityStorage
- OrderMapper
- SheetModel
- maria_cacau/backend/features/auth/route.py
- bump
- list/schema.json
- StatusBarController
- products.py
- connect
- from_response
- unexpected_error
- maria_cacau/backend/data_source/__init__.py
- code-standardize.yml
- AppCoordinator
- CacheStorage
- maria_cacau/backend/features/sheet/route.py
- .get_by_period
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- AuthUseCase
- DeliveryView
- CacheStorage
- StorageHandler
- orders/service.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- BackendError
- .get_by_date
- API
- .initialize
- DSDateInput
- SummaryController
- KeychainStorage
- sheets/presentation/controller.py
- maria_cacau/backend/data_source/_google_sheets.py
- _SheetsViewModel
- policies
- maria_cacau/features/home/sub_features/summary/data/repository.py
- environment.py
- pull_request_template.md
- Backend
- MemoryKeyring
- Maria Cacau — App
- deliveries/response/example.json
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- normalize_date
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- SummaryUseCase
- HomeFeaturesModel
- Summary
- maria-cacau
- format_int
- to_datetime
- fake_meta_post
- FileStorage
- dataclasses
- item/example.json
- address
- financial
- meta_conversion/domain/events.py
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- customer
- delivery
- receiver
- customization
- item/schema.json
- list/example.json
- meta

## God Nodes (most connected - your core abstractions)
1. `SheetModel` - 29 edges
2. `_SheetsViewModel` - 28 edges
3. `DataSourceError` - 28 edges
4. `HTTPResponse` - 28 edges
5. `ErrorModel` - 26 edges
6. `API` - 26 edges
7. `SheetsController` - 25 edges
8. `SummaryView` - 24 edges
9. `unexpected_error()` - 22 edges
10. `SecurityStorage` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (201 total, 99 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "DeliveryViewModel"
Cohesion: 0.24
Nodes (3): DeliveryModel, DeliveryUseCase, DeliveryViewModel

### Community 3 - "connect"
Cohesion: 0.10
Nodes (4): AppCoordinator, AuthUseCase, AuthController, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (11): API, clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError, NetworkError (+3 more)

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.07
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "CpfValidationUseCase"
Cohesion: 0.13
Nodes (10): CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel, Arquitetura, CPF Validation, Fluxo principal (+2 more)

### Community 12 - "meta_conversion/data/repository.py"
Cohesion: 0.12
Nodes (6): http_error(), Services, OrderMapper, ConversionOrderModel, ConversionState, ErrorMapper

### Community 13 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 15 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.24
Nodes (7): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "orders/service.py"
Cohesion: 0.21
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, Order

### Community 41 - "SummaryView"
Cohesion: 0.22
Nodes (3): _current_week(), _make_groups_layout(), SummaryView

### Community 55 - ".send"
Cohesion: 0.15
Nodes (5): ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.08
Nodes (21): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+13 more)

### Community 67 - "_make_day_group"
Cohesion: 0.21
Nodes (6): _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_groups_page(), _make_order_group()

### Community 68 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.13
Nodes (13): format_brl(), DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), DeliveryUseCase, _table_row(), DeliveryViewModel (+5 more)

### Community 69 - "_sheets.py"
Cohesion: 0.14
Nodes (4): _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim()

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.12
Nodes (9): clear_override(), configure(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError (+1 more)

### Community 72 - "ErrorModel"
Cohesion: 0.10
Nodes (7): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel

### Community 73 - "meta/repository.py"
Cohesion: 0.20
Nodes (7): MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository, _post()

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.15
Nodes (8): PaymentCols, ProductCols, SheetCols, SheetTabs, _Item, _money(), _Order, _row()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "conftest.py"
Cohesion: 0.13
Nodes (5): find_main_window(), main_window(), dialog_guard(), guards(), network_guard()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "utils/__init__.py"
Cohesion: 0.11
Nodes (11): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+3 more)

### Community 80 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel

### Community 81 - "ProductsScreen"
Cohesion: 0.21
Nodes (4): ProductsId, TestAppStarts, ProductsScreen, Screen

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "HTTPRequest"
Cohesion: 0.13
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 84 - "call"
Cohesion: 0.14
Nodes (7): BackendServer, ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call(), entity(), HTTPResponse

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 88 - "DeliveryView"
Cohesion: 0.07
Nodes (12): HomeController, HomeFeaturesModel, HomeView, DeliverySummaryModel, DeliveryController, DeliveryView, SidebarItem, SidebarItemModel (+4 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.07
Nodes (11): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, CpfValidationSignals, DeliverySignals, SummarySignals (+3 more)

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "validation.py"
Cohesion: 0.32
Nodes (7): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate()

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.11
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 95 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 96 - "DSDialog"
Cohesion: 0.18
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "_utils.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 98 - "PaymentsRepository"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 99 - "typing"
Cohesion: 0.11
Nodes (4): AuthSignals, SummarySignals, MetaConversionSignals, SheetsSignals

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.15
Nodes (4): save_text_file(), ReportControllerMixin, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (7): OrderNotFoundError, SheetColumnNotFoundError, SheetWriteError, UnexpectedSheetStructureError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.09
Nodes (7): API, HTTPMethod, ConversionAPI, OrderAPI, MetaConversionRepository, RemoveSheetAPI, SelectSheetAPI

### Community 106 - "to_response"
Cohesion: 0.29
Nodes (3): get_deliveries(), to_response(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 109 - "SecurityStorage"
Cohesion: 0.15
Nodes (4): StorageIndex, resolve(), StorageLocation, SecurityStorage

### Community 111 - "SheetModel"
Cohesion: 0.06
Nodes (8): AppSession, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsController, SheetsMenuView, SheetsViewModel

### Community 112 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.18
Nodes (3): connect(), disconnect(), AuthService

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "StatusBarController"
Cohesion: 0.09
Nodes (4): MainWindow, StatusBarState, StatusBarController, StatusBarView

### Community 117 - "connect"
Cohesion: 0.12
Nodes (5): connect(), DSButton, CpfValidationController, AuthView, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.17
Nodes (10): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, DeliveryViewData (+2 more)

### Community 119 - "unexpected_error"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.27
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 125 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.24
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 126 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (4): OrdersSummaryAPI, path(), SummaryRepository, NoCachedCredentialsError

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 130 - "CacheStorage"
Cohesion: 0.17
Nodes (3): CacheStorage, StorageKey, seed_storage()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 135 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 138 - "API"
Cohesion: 0.32
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 144 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.23
Nodes (4): _create_client(), track_api_usage(), AppEnvironment, create_sheets_client()

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.23
Nodes (7): OrdersSummaryMapper, DayModel, OrderModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 148 - "environment.py"
Cohesion: 0.23
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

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

### Community 157 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesMapper, DeliveriesService

### Community 158 - "normalize_date"
Cohesion: 0.17
Nodes (4): InvalidDateFormatError, InvalidDateRangeError, _is_valid_date(), normalize_date()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.13
Nodes (4): FeatureEvents, AuthController, AuthView, AuthViewModel

### Community 161 - "SummaryUseCase"
Cohesion: 0.24
Nodes (5): OrdersSummaryAPI, SummaryRepository, SummaryUseCase, SummaryViewModel, Responsabilidade das classes

### Community 166 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 182 - "dataclasses"
Cohesion: 0.12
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

### Community 189 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.19
Nodes (3): AppEvent, _Observability, FeatureEvents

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 856 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **99 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `API`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `HTTPResponse` connect `HTTPRequest` to `maria_cacau/core/network/__init__.py`, `API`, `meta_conversion/data/repository.py`, `maria_cacau/backend/_server.py`, `maria_cacau/features/home/sub_features/delivery/data/repository.py`, `maria_cacau/features/home/sub_features/summary/data/repository.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `_SheetsViewModel` (e.g. with `OrderNotFoundError` and `SheetColumnNotFoundError`) actually correct?**
  _`_SheetsViewModel` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `connect` be split into smaller, more focused modules?**
  _Cohesion score 0.10276679841897234 - nodes in this community are weakly interconnected._