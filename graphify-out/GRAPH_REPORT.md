# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 259 files · ~30,470 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2635 nodes · 5248 edges · 204 communities (100 shown, 104 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 719 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f152dcfe`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/_request.py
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
- DeliveriesScreen
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/backend/features/auth/route.py
- app-ci.yml
- HTTPResponse
- typing
- dataclasses
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- cpf_validation/presentation/controller.py
- clear-cache
- AppEnvironment
- OrdersRepository
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- OrderMapper
- bump
- testing/__init__.py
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
- MemoryKeyring
- shared/mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- user_data
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- ProductsScreen
- maria_cacau/features/home/sub_features/summary/domain/models.py
- CacheStorage
- AppCoordinator
- bump
- list/schema.json
- AppCoordinator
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
- ProductsSummaryModel
- KeychainStorage
- ErrorModel
- dataclasses
- _SheetsViewModel
- policies
- design_system/components/chart/chart_widget.py
- .call
- _security.py
- pull_request_template.md
- conversion/route.py
- design_system/components/buttons/states.py
- DSDateInput
- Maria Cacau — App
- deliveries/response/example.json
- Backend
- .get_by_date
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- format_int
- HomeFeaturesModel
- maria-cacau
- FileStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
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
- meta_conversion/data/repository.py
- ReportScreen

## God Nodes (most connected - your core abstractions)
1. `ProductsScreen` - 57 edges
2. `DeliveriesScreen` - 39 edges
3. `ErrorModel` - 30 edges
4. `SheetModel` - 29 edges
5. `_SheetsViewModel` - 28 edges
6. `DataSourceError` - 28 edges
7. `HTTPResponse` - 28 edges
8. `MetaConversionView` - 28 edges
9. `API` - 26 edges
10. `SummaryView` - 26 edges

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

## Communities (204 total, 104 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.19
Nodes (4): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 2 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.15
Nodes (4): AppEvent, _Observability, FeatureEvents, DeliverySignals

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/_request.py"
Cohesion: 0.25
Nodes (3): API, HTTPMethod, HTTPRequest

### Community 5 - "SheetsRepository"
Cohesion: 0.15
Nodes (8): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call(), entity(), HTTPResponse

### Community 6 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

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
Cohesion: 0.07
Nodes (19): format_brl(), MetaConversionRepository, ConversionNoticeModel, ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, NoticeLevel (+11 more)

### Community 13 - "Enum"
Cohesion: 0.27
Nodes (4): DSDialogIcon, DSDialogModel, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.14
Nodes (12): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error() (+4 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "test_report.py"
Cohesion: 0.19
Nodes (3): TestDeliveriesReport, TestProductsReport, SaveDialog

### Community 41 - "SummaryView"
Cohesion: 0.16
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "DeliveriesScreen"
Cohesion: 0.14
Nodes (7): DeliveriesId, _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.06
Nodes (25): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+17 more)

### Community 67 - "_make_day_group"
Cohesion: 0.24
Nodes (6): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 68 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel

### Community 69 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.10
Nodes (6): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "HTTPResponse"
Cohesion: 0.17
Nodes (7): Como funciona, BackendServer, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 72 - "typing"
Cohesion: 0.08
Nodes (11): _EventBus, AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error() (+3 more)

### Community 73 - "dataclasses"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.12
Nodes (8): PaymentCols, ProductCols, SheetCols, SheetTabs, _Item, _money(), _Order, _row()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 80 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.07
Nodes (17): CarrierRowModel, DeliveryModel, DeliveryStatsModel, DeliverySummaryModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase (+9 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "testing/__init__.py"
Cohesion: 0.24
Nodes (3): fake_meta_post(), _FakeResponse, seed_storage()

### Community 84 - "call"
Cohesion: 0.12
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 88 - "items.py"
Cohesion: 0.10
Nodes (10): SidebarId, HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController (+2 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 90 - "_sheets.py"
Cohesion: 0.11
Nodes (6): fail_next_read(), raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim()

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.10
Nodes (10): _is_valid_date(), _create_client(), track_api_usage(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime() (+2 more)

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.13
Nodes (5): ConnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 95 - "utils/__init__.py"
Cohesion: 0.14
Nodes (7): _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_decimal(), normalize_phone(), strip_accents()

### Community 98 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.08
Nodes (7): save_text_file(), FeatureEvents, SummarySignals, SummaryController, ReportControllerMixin, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (6): OrderNotFoundError, SheetColumnNotFoundError, handle_api(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.11
Nodes (6): API, HTTPMethod, DisconnectAuthAPI, ConversionAPI, OrderAPI, RemoveSheetAPI

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.20
Nodes (4): ConversionEvent, SheetStatus, ConversionRepository, ConversionService

### Community 109 - "ProductsScreen"
Cohesion: 0.10
Nodes (10): ProductsId, ProductsTab, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts (+2 more)

### Community 110 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.20
Nodes (8): OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts(), Responsabilidade das classes

### Community 112 - "AppCoordinator"
Cohesion: 0.06
Nodes (8): MainWindow, StatusBarState, AppCoordinator, MenuHandler, MainWindow, main(), StatusBarController, StatusBarView

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 116 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 117 - "connect"
Cohesion: 0.20
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.13
Nodes (14): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, DeliveriesSummary, DeliveryCount (+6 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.11
Nodes (8): HTTPClientContract, clear_override(), configure(), override(), ErrorMessages, HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 124 - "environment.py"
Cohesion: 0.21
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

### Community 125 - "SecurityStorage"
Cohesion: 0.18
Nodes (4): StorageIndex, resolve(), StorageLocation, SecurityStorage

### Community 126 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.13
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 132 - "orders/service.py"
Cohesion: 0.21
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, Order

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.11
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 135 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "SheetModel"
Cohesion: 0.06
Nodes (9): AppSession, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsController, SheetsMenuView (+1 more)

### Community 138 - "meta/repository.py"
Cohesion: 0.18
Nodes (13): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+5 more)

### Community 139 - "payload.py"
Cohesion: 0.29
Nodes (4): build_user_data(), build_event(), event_id_from_order_number(), event_time_from_payment_date()

### Community 140 - "conftest.py"
Cohesion: 0.07
Nodes (13): reset_faults(), pytest_collection_modifyitems(), find_main_window(), main_window(), sheet_fault(), dialog_guard(), expected_dialog(), declare() (+5 more)

### Community 141 - "ProductsSummaryModel"
Cohesion: 0.24
Nodes (3): ProductsSummaryModel, SummaryUseCase, SummaryViewModel

### Community 143 - "ErrorModel"
Cohesion: 0.11
Nodes (4): ErrorModel, FeatureEvents, MetaConversionSignals, MetaConversionController

### Community 144 - "dataclasses"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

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
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 157 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.09
Nodes (5): FeatureEvents, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 182 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.17
Nodes (3): clear_override(), configure(), override()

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
Cohesion: 0.10
Nodes (5): deliveries(), DayGroup, OrderGroup, products(), _quantity()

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

### Community 203 - "meta_conversion/data/repository.py"
Cohesion: 0.13
Nodes (5): HTTPResponseError, Services, OrderMapper, OrdersSummaryAPI, ErrorMapper

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 904 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **104 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `SheetsRepository` to `NetworkError`, `call`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ProductsScreen` (e.g. with `TestDeliveriesQuery` and `TestProductsQuery`) actually correct?**
  _`ProductsScreen` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `_SheetsViewModel` connect `_SheetsViewModel` to `maria_cacau/backend/data_source/errors/_errors.py`, `maria_cacau/features/home/sub_features/delivery/presentation/controller.py`, `maria_cacau/backend/data_source/_viewmodel.py`, `GoogleSheetsDataSource`, `maria_cacau/backend/data_source/_google_sheets.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `DeliveriesScreen` (e.g. with `TestDeliveriesQuery` and `pendent_day()`) actually correct?**
  _`DeliveriesScreen` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `maria_cacau/features/home/sub_features/delivery/presentation/controller.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._