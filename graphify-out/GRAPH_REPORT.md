# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 244 files · ~26,896 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2461 nodes · 4678 edges · 210 communities (102 shown, 108 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 568 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3ab620ad`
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
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- SummaryView
- errors/_handler.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- meta_conversion/data/repository.py
- maria_cacau/features/auth/presentation/viewmodel.py
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- dataclasses
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/app/coordinator.py
- clear-cache
- meta/repository.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SheetModel
- bump
- maria_cacau/core/network/__init__.py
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
- maria_cacau/features/__init__.py
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- HTTPMethod
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- ProductsScreen
- SheetsController
- MainWindow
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
- DeliveryView
- environment.py
- SecurityStorage
- SummaryUseCase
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
- SheetsRepository
- OrderMapper
- payload.py
- conftest.py
- SummaryController
- KeychainStorage
- maria_cacau/features/home/sub_features/summary/domain/events.py
- dataclasses
- _SheetsViewModel
- policies
- format_int
- API
- _security.py
- pull_request_template.md
- error_mapper.py
- _storage.py
- DSDateInput
- Maria Cacau — App
- deliveries/response/example.json
- Backend
- .get_by_date
- design_system/components/chart/chart_widget.py
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- HomeFeaturesModel
- AppCoordinator
- Summary
- maria-cacau
- MemoryKeyring
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- FileStorage
- CacheStorage
- maria_cacau/core/network/__init__.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- item/example.json
- address
- financial
- ErrorModel
- products.py
- SheetsMenuView
- customer
- delivery
- receiver
- app.py
- customization
- item/schema.json
- list/example.json
- to_datetime
- meta
- maria_cacau/features/auth/data/repository.py
- .initialize
- Delivery
- Screen

## God Nodes (most connected - your core abstractions)
1. `ErrorModel` - 30 edges
2. `SheetModel` - 29 edges
3. `_SheetsViewModel` - 28 edges
4. `DataSourceError` - 28 edges
5. `HTTPResponse` - 28 edges
6. `MetaConversionView` - 28 edges
7. `API` - 26 edges
8. `SummaryView` - 26 edges
9. `SheetsController` - 25 edges
10. `unexpected_error()` - 22 edges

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

## Communities (210 total, 108 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.19
Nodes (4): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 3 - "AuthController"
Cohesion: 0.15
Nodes (3): AppCoordinator, AuthController, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.13
Nodes (4): clear_override(), configure(), override(), HTTPMethod

### Community 5 - "SheetsRepository"
Cohesion: 0.21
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
Cohesion: 0.06
Nodes (20): format_brl(), FeatureEvents, ConversionNoticeModel, ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, NoticeLevel (+12 more)

### Community 13 - "Enum"
Cohesion: 0.20
Nodes (5): DSDialogIcon, DSDialogModel, DSButtonState, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.06
Nodes (18): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), connect(), disconnect() (+10 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.16
Nodes (10): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row() (+2 more)

### Community 41 - "SummaryView"
Cohesion: 0.20
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "errors/_handler.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (18): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+10 more)

### Community 67 - "_make_day_group"
Cohesion: 0.24
Nodes (6): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 68 - "meta_conversion/data/repository.py"
Cohesion: 0.14
Nodes (4): ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.11
Nodes (6): get_client(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 72 - "ErrorModel"
Cohesion: 0.22
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 73 - "dataclasses"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.13
Nodes (8): PaymentCols, ProductCols, SheetCols, SheetTabs, _Item, _money(), _Order, _row()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/app/coordinator.py"
Cohesion: 0.13
Nodes (4): _EventBus, AppEvent, _Observability, FeatureEvents

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "meta/repository.py"
Cohesion: 0.16
Nodes (13): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+5 more)

### Community 79 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.11
Nodes (5): CpfValidationSignals, DeliverySignals, SummarySignals, AuthView, view_title()

### Community 80 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel

### Community 81 - "SheetModel"
Cohesion: 0.15
Nodes (4): unexpected_error(), SheetModel, SheetsUseCase, SheetsViewModel

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.16
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 84 - "call"
Cohesion: 0.15
Nodes (7): BackendServer, ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call(), entity(), HTTPResponse

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 88 - "items.py"
Cohesion: 0.20
Nodes (5): SidebarItem, SidebarItemModel, SidebarController, make_sidebar_items(), SidebarView

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 90 - "_sheets.py"
Cohesion: 0.14
Nodes (4): _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim()

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.16
Nodes (4): OrderNotFoundError, _create_client(), track_api_usage(), create_sheets_client()

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.14
Nodes (3): AppSession, AuthRepository, AppInitUseCase

### Community 95 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 97 - "_SheetsGuard"
Cohesion: 0.10
Nodes (9): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetFieldNotWritableError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard (+1 more)

### Community 98 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 99 - "maria_cacau/features/__init__.py"
Cohesion: 0.19
Nodes (4): HomeController, HomeFeaturesModel, HomeView, SidebarScreen

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.15
Nodes (4): save_text_file(), ReportControllerMixin, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (4): SheetColumnNotFoundError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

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
Cohesion: 0.19
Nodes (3): ProductsId, TestAppStarts, ProductsScreen

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "StatusBarController"
Cohesion: 0.09
Nodes (4): MainWindow, StatusBarState, StatusBarController, StatusBarView

### Community 116 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 118 - "from_response"
Cohesion: 0.10
Nodes (15): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, DeliveriesSummary (+7 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 121 - "maria_cacau/features/home/sub_features/summary/presentation/view.py"
Cohesion: 0.10
Nodes (4): DeliverySignals, MetaConversionSignals, SummarySignals, SheetsSignals

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "environment.py"
Cohesion: 0.16
Nodes (5): _post(), AppEnvironment, _discard(), _resolve_data_dir(), _resolve_environment()

### Community 126 - "SummaryUseCase"
Cohesion: 0.18
Nodes (6): Services, OrdersSummaryAPI, SummaryRepository, SummaryUseCase, SummaryViewModel, Responsabilidade das classes

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.13
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 132 - "orders/service.py"
Cohesion: 0.16
Nodes (7): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, Order

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.10
Nodes (5): CpfValidationResult, AuthUseCase, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 135 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "SheetsRepository"
Cohesion: 0.24
Nodes (4): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository

### Community 139 - "payload.py"
Cohesion: 0.22
Nodes (4): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal()

### Community 140 - "conftest.py"
Cohesion: 0.21
Nodes (3): dialog_guard(), guards(), network_guard()

### Community 144 - "dataclasses"
Cohesion: 0.12
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 149 - "_security.py"
Cohesion: 0.16
Nodes (4): StorageEvent, StorageKey, resolve(), StorageLocation

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 152 - "_storage.py"
Cohesion: 0.24
Nodes (3): fake_meta_post(), _FakeResponse, seed_storage()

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
Cohesion: 0.11
Nodes (4): FeatureEvents, AuthSignals, AuthController, AuthView

### Community 161 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.22
Nodes (6): OrdersSummaryMapper, OrderModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 166 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 183 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.27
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

### Community 204 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 862 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **108 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `main()` connect `AppCoordinator` to `AuthController`, `maria_cacau/core/network/__init__.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `NetworkError`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `AuthController` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._