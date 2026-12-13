# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 253 files · ~29,026 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2568 nodes · 5028 edges · 206 communities (102 shown, 104 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 673 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b30451c0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- StatusBarController
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- CpfValidationUseCase
- MetaConversionView
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- test_report.py
- SummaryView
- errors/_handler.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- maria_cacau/features/sheets/data/repository.py
- typing
- app-ci.yml
- HTTPRequest
- ErrorModel
- dataclasses
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
- clear-cache
- meta/repository.py
- OrdersRepository
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- SheetsViewModel
- bump
- maria_cacau/core/network/_observability.py
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- items.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- _sheets.py
- SummaryViewModel
- pre-merge.yml
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/features/auth/data/repository.py
- utils/__init__.py
- DSDialog
- _SheetsGuard
- shared/mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- ProductsScreen
- maria_cacau/features/home/sub_features/summary/data/repository.py
- SheetsController
- AppCoordinator
- bump
- list/schema.json
- StatusBarController
- NetworkError
- connect
- from_response
- unexpected_error
- storage/handler.py
- code-standardize.yml
- maria_cacau/core/network/__init__.py
- environment.py
- SecurityStorage
- Summary
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- .get_by_period
- DeliveryView
- CacheStorage
- StorageHandler
- orders/service.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- BackendError
- SheetModel
- meta/repository.py
- payload.py
- conftest.py
- SummaryController
- KeychainStorage
- meta_conversion/presentation/controller.py
- dataclasses
- _SheetsViewModel
- policies
- NetworkError
- _security.py
- pull_request_template.md
- SheetsMenuView
- sheets/presentation/controller.py
- DSDateInput
- Maria Cacau — App
- deliveries/response/example.json
- Backend
- .get_by_date
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- summary/domain/use_case.py
- HomeFeaturesModel
- .test_by_day_groups_products_by_delivery_date
- _events.py
- maria-cacau
- FileStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- item/example.json
- address
- financial
- products.py
- AuthUseCase
- customer
- delivery
- receiver
- DSTextView
- customization
- item/schema.json
- list/example.json
- to_datetime
- meta
- HTTPResponse
- .find

## God Nodes (most connected - your core abstractions)
1. `ProductsScreen` - 64 edges
2. `ErrorModel` - 30 edges
3. `SheetModel` - 29 edges
4. `_SheetsViewModel` - 28 edges
5. `DataSourceError` - 28 edges
6. `HTTPResponse` - 28 edges
7. `MetaConversionView` - 28 edges
8. `API` - 26 edges
9. `SummaryView` - 26 edges
10. `SheetsController` - 25 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `TestProductsQuery` --uses--> `ProductsId`  [INFERRED]
  tests/automation/products/test_query.py → maria_cacau/core/ids.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (206 total, 104 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.12
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 2 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.15
Nodes (4): AppEvent, _Observability, FeatureEvents, DeliverySignals

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.15
Nodes (4): API, entity(), HTTPRequest, HTTPResponse

### Community 5 - "SheetsRepository"
Cohesion: 0.20
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 7 - ".log"
Cohesion: 0.13
Nodes (3): connect(), DeliveryController, SummaryController

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "CpfValidationUseCase"
Cohesion: 0.13
Nodes (10): CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel, Arquitetura, CPF Validation, Fluxo principal (+2 more)

### Community 12 - "MetaConversionView"
Cohesion: 0.05
Nodes (23): format_brl(), ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, ConversionNoticeModel, ConversionOrderModel, ConversionRowModel (+15 more)

### Community 13 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 15 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.06
Nodes (18): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), connect(), disconnect() (+10 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "test_report.py"
Cohesion: 0.13
Nodes (4): TestProductsReport, clipboard(), save_dialog(), SaveDialog

### Community 41 - "SummaryView"
Cohesion: 0.19
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "errors/_handler.py"
Cohesion: 0.21
Nodes (5): DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (17): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, InvalidCredentialsError, NetworkTimeoutError, NetworkUnavailableError (+9 more)

### Community 67 - "_make_day_group"
Cohesion: 0.22
Nodes (5): _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "HTTPRequest"
Cohesion: 0.18
Nodes (7): Backend, Como funciona, Erros, BackendServer, HTTPClientContract, LocalClient, HTTPRequest

### Community 72 - "ErrorModel"
Cohesion: 0.10
Nodes (8): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel

### Community 73 - "dataclasses"
Cohesion: 0.14
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.11
Nodes (9): SheetNormalizer, PaymentCols, ProductCols, SheetCols, SheetTabs, _Item, _money(), _Order (+1 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "meta/repository.py"
Cohesion: 0.21
Nodes (3): _Credentials, MetaRepository, _post()

### Community 80 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.05
Nodes (27): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, CarrierRowModel, DeliveriesSummary (+19 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 84 - "call"
Cohesion: 0.10
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call(), CacheStorage

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 88 - "items.py"
Cohesion: 0.11
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+1 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "_sheets.py"
Cohesion: 0.06
Nodes (11): fail_next_read(), raise_pending(), reset_faults(), MemoryKeyring, fake_meta_post(), _FakeResponse, _FakeClient, _FakeSpreadsheet (+3 more)

### Community 91 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.16
Nodes (6): UnexpectedSheetStructureError, handle_api(), _create_client(), track_api_usage(), AppEnvironment, create_sheets_client()

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.14
Nodes (5): ConnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 95 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 96 - "DSDialog"
Cohesion: 0.18
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "_SheetsGuard"
Cohesion: 0.10
Nodes (9): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetFieldNotWritableError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard (+1 more)

### Community 98 - "shared/mapper.py"
Cohesion: 0.16
Nodes (12): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+4 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.15
Nodes (4): save_text_file(), ReportControllerMixin, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (3): SheetColumnNotFoundError, normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.14
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.15
Nodes (5): ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 109 - "ProductsScreen"
Cohesion: 0.22
Nodes (4): TestProductsQuery, week_result(), TestProductsSum, ProductsScreen

### Community 110 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.23
Nodes (4): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel

### Community 112 - "AppCoordinator"
Cohesion: 0.07
Nodes (7): AppCoordinator, MainWindow, BackendServer, AppCoordinator, MenuHandler, MainWindow, main()

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 116 - "NetworkError"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 118 - "from_response"
Cohesion: 0.17
Nodes (10): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, OrderDetail, ProductCount (+2 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.27
Nodes (3): clear_override(), configure(), override()

### Community 124 - "environment.py"
Cohesion: 0.21
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

### Community 126 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.11
Nodes (7): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository, NoCachedCredentialsError

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 132 - "orders/service.py"
Cohesion: 0.15
Nodes (6): DataSourceNotReadyError, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (8): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), view_title(), CpfValidationViewModel

### Community 135 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "SheetModel"
Cohesion: 0.20
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 138 - "meta/repository.py"
Cohesion: 0.23
Nodes (11): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+3 more)

### Community 139 - "payload.py"
Cohesion: 0.22
Nodes (4): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal()

### Community 140 - "conftest.py"
Cohesion: 0.09
Nodes (10): pytest_collection_modifyitems(), find_main_window(), main_window(), dialog_guard(), expected_dialog(), declare(), guards(), network_guard() (+2 more)

### Community 141 - "SummaryController"
Cohesion: 0.18
Nodes (5): ProductsSummaryModel, SummaryUseCase, SummaryController, SummaryViewModel, Responsabilidade das classes

### Community 144 - "dataclasses"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "NetworkError"
Cohesion: 0.25
Nodes (3): HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 149 - "_security.py"
Cohesion: 0.20
Nodes (3): StorageKey, resolve(), StorageLocation

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "Backend"
Cohesion: 0.50
Nodes (4): Auth — `/auth`, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 157 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.09
Nodes (5): FeatureEvents, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 161 - "summary/domain/use_case.py"
Cohesion: 0.14
Nodes (7): format_int(), DayModel, ProductRowModel, SummaryStatsModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 182 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 184 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 189 - "products.py"
Cohesion: 0.11
Nodes (7): ProductsId, ProductsTab, TestAppStarts, DayGroup, _group_quantities(), OrderGroup, _quantity()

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

### Community 203 - "HTTPResponse"
Cohesion: 0.19
Nodes (4): get_client(), ErrorMessages, HTTPResponseError, HTTPResponse

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 887 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **104 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DataSourceProtocol` connect `DataSourceProtocol` to `Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py`, `Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `ProductsScreen` (e.g. with `TestProductsQuery` and `TestProductsReport`) actually correct?**
  _`ProductsScreen` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `SheetsRepository`, `AppCoordinator`, `NetworkError`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._