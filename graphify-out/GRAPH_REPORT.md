# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 270 files · ~34,376 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2836 nodes · 5936 edges · 204 communities (105 shown, 99 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 885 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `172a696f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- SidebarItem
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- MetaConversionView
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SummaryView
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- SettingsController
- unexpected_error
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- AppCoordinator
- clear-cache
- validation.py
- settings/domain/use_case.py
- utils/__init__.py
- SheetsRepository
- bump
- maria_cacau/core/network/_observability.py
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- meta_conversion/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- NetworkError
- pre-merge.yml
- test_setup.py
- maria_cacau/features/auth/data/repository.py
- products.py
- DSDialog
- ProductsScreen
- shared/mapper.py
- products.py
- user_data
- .sheets
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- SecurityStorage
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- MainWindow
- bump
- list/schema.json
- StatusBarController
- _SecuritySection
- connect
- from_response
- unexpected_error
- ._loading
- ErrorMessages
- code-standardize.yml
- DeliveryView
- ReportScreen
- .find
- strings.py
- .get_by_period
- DeliveryView
- StorageHandler
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- CpfValidationUseCase
- BackendError
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- settings.py
- _sheets.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- KeychainStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- policies
- pull_request_template.md
- _SheetsGuard
- maria_cacau/features/auth/domain/events.py
- orders/service.py
- Maria Cacau — App
- deliveries/response/example.json
- CacheStorage
- .get_by_date
- payments/response/example.json
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- HomeFeaturesModel
- OrderMapper
- SummaryUseCase
- maria-cacau
- maria_cacau/backend/data_source/_google_sheets.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- item/example.json
- address
- financial
- API
- customer
- delivery
- receiver
- .get_by_date
- customization
- item/schema.json
- list/example.json
- meta
- DeliveriesService
- Delivery
- app.py
- Backend
- Summary

## God Nodes (most connected - your core abstractions)
1. `SettingsScreen` - 75 edges
2. `ProductsScreen` - 63 edges
3. `DeliveriesScreen` - 39 edges
4. `ErrorModel` - 32 edges
5. `MetaConversionView` - 29 edges
6. `_SheetsViewModel` - 28 edges
7. `DataSourceError` - 28 edges
8. `HTTPResponse` - 28 edges
9. `SettingsController` - 28 edges
10. `_SheetsSection` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (204 total, 99 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.18
Nodes (4): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.21
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

### Community 3 - "AuthController"
Cohesion: 0.13
Nodes (3): AuthUseCase, AuthController, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (14): API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError (+6 more)

### Community 5 - "SheetsRepository"
Cohesion: 0.28
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 6 - "SidebarItem"
Cohesion: 0.05
Nodes (13): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+5 more)

### Community 7 - ".log"
Cohesion: 0.13
Nodes (3): connect(), DeliveryController, SummaryController

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 12 - "MetaConversionView"
Cohesion: 0.05
Nodes (21): OrderMapper, FeatureEvents, ConversionNoticeModel, ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, NoticeLevel (+13 more)

### Community 13 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 15 - "DSChart"
Cohesion: 0.18
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.14
Nodes (12): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error() (+4 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel

### Community 41 - "SummaryView"
Cohesion: 0.20
Nodes (3): _current_week(), _make_groups_layout(), SummaryView

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (18): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+10 more)

### Community 67 - "_make_day_group"
Cohesion: 0.27
Nodes (6): _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_groups_page(), _make_order_group()

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.15
Nodes (8): Como funciona, HTTPClientContract, LocalClient, clear_override(), override(), HTTPResponseError, HTTPRequest, HTTPResponse

### Community 72 - "ErrorModel"
Cohesion: 0.11
Nodes (8): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel, ErrorMapper

### Community 73 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.06
Nodes (12): connect(), disconnect(), AuthService, DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper (+4 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.13
Nodes (8): PaymentCols, ProductCols, SheetCols, SheetTabs, _Item, _money(), _Order, _row()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "AppCoordinator"
Cohesion: 0.14
Nodes (6): AppCoordinator, BackendServer, configure(), AppEvent, _Observability, main()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "validation.py"
Cohesion: 0.17
Nodes (14): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+6 more)

### Community 79 - "settings/domain/use_case.py"
Cohesion: 0.13
Nodes (9): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel (+1 more)

### Community 80 - "utils/__init__.py"
Cohesion: 0.09
Nodes (13): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+5 more)

### Community 81 - "SheetsRepository"
Cohesion: 0.08
Nodes (7): unexpected_error(), AppInitUseCase, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsViewModel

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 84 - "call"
Cohesion: 0.20
Nodes (3): ConnectAuthAPI, AuthRepository, AppInitUseCase

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 88 - "meta_conversion/data/repository.py"
Cohesion: 0.18
Nodes (3): ConversionAPI, OrderAPI, MetaConversionRepository

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 91 - "NetworkError"
Cohesion: 0.14
Nodes (4): get_client(), HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "test_setup.py"
Cohesion: 0.13
Nodes (7): TestCertificate, TestSetup, write_certificate(), write_invalid_certificate(), DialogAnswer, Certificate, OpenDialog

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.15
Nodes (5): ConnectAuthAPI, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError

### Community 95 - "products.py"
Cohesion: 0.13
Nodes (5): DeliveriesId, ProductsId, ProductsTab, SidebarId, StatusBarId

### Community 96 - "DSDialog"
Cohesion: 0.22
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 97 - "ProductsScreen"
Cohesion: 0.05
Nodes (20): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesReport, TestDeliveriesSummary, _offline(), TestProductsQuery, TestProductsReport (+12 more)

### Community 98 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 99 - "products.py"
Cohesion: 0.06
Nodes (15): pytest_collection_modifyitems(), sheet_fault(), dialog_guard(), expected_dialog(), declare(), guards(), reject_exec(), network_guard() (+7 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - ".sheets"
Cohesion: 0.28
Nodes (4): link(), _in_use_bar(), TestSheets, SheetRow

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (3): SheetColumnNotFoundError, normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.25
Nodes (6): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch()

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.17
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.14
Nodes (5): ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 109 - "SecurityStorage"
Cohesion: 0.12
Nodes (5): StorageEvent, StorageIndex, resolve(), StorageLocation, SecurityStorage

### Community 110 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.15
Nodes (11): format_brl(), CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase (+3 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "StatusBarController"
Cohesion: 0.07
Nodes (6): AppCoordinator, MainWindow, BackendServer, StatusBarState, StatusBarController, StatusBarView

### Community 117 - "connect"
Cohesion: 0.14
Nodes (4): DSDateInput, DSTextInput, CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.16
Nodes (9): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentOrder (+1 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "DeliveryView"
Cohesion: 0.15
Nodes (3): DeliverySummaryModel, DeliveryController, DeliveryView

### Community 125 - ".find"
Cohesion: 0.11
Nodes (3): SettingsId, empty_app(), SettingsScreen

### Community 126 - "strings.py"
Cohesion: 0.11
Nodes (5): save_text_file(), FeatureEvents, ReportControllerMixin, _ReportResult, _ReportView

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.15
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.16
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 135 - "CpfValidationUseCase"
Cohesion: 0.13
Nodes (10): CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel, Arquitetura, CPF Validation, Fluxo principal (+2 more)

### Community 136 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (4): OrdersSummaryAPI, path(), SummaryRepository, NoCachedCredentialsError

### Community 139 - "settings.py"
Cohesion: 0.08
Nodes (6): _EventBus, AuthSignals, DeliverySignals, SettingsSignals, SummarySignals, SheetsSignals

### Community 140 - "_sheets.py"
Cohesion: 0.06
Nodes (10): fail_next_read(), raise_pending(), reset_faults(), MemoryKeyring, fake_meta_post(), _FakeResponse, _FakeClient, _FakeSpreadsheet (+2 more)

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.12
Nodes (7): format_int(), DayModel, ProductRowModel, SummaryStatsModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.07
Nodes (12): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, CpfValidationSignals, DeliverySignals, SummarySignals (+4 more)

### Community 144 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "_SheetsGuard"
Cohesion: 0.10
Nodes (9): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetFieldNotWritableError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard (+1 more)

### Community 153 - "orders/service.py"
Cohesion: 0.16
Nodes (7): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, Order

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 161 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.21
Nodes (5): Services, OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel

### Community 166 - "SummaryUseCase"
Cohesion: 0.12
Nodes (6): FeatureEvents, ProductsSummaryModel, SummaryUseCase, SummaryController, SummaryViewModel, Responsabilidade das classes

### Community 183 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.16
Nodes (6): UnexpectedSheetStructureError, handle_api(), _create_client(), track_api_usage(), AppEnvironment, create_sheets_client()

### Community 184 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 189 - "API"
Cohesion: 0.22
Nodes (5): DeliveriesAPI, PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI, OrdersRepository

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

### Community 205 - "app.py"
Cohesion: 0.09
Nodes (8): AppSession, CacheStorage, StorageKey, seed_storage(), find_main_window(), main_window(), reopen_app(), restore_standard_state()

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 946 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **99 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSDialog` connect `DSDialog` to `DeliveryView`, `AuthController`, `SummaryView`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `SettingsScreen` (e.g. with `TestCertificate` and `empty_app()`) actually correct?**
  _`SettingsScreen` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `SheetsRepository` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`, `StatusBarController`, `call`, `CacheStorage`, `API`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `ProductsScreen` (e.g. with `TestDeliveriesQuery` and `TestProductsQuery`) actually correct?**
  _`ProductsScreen` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `AuthController` be split into smaller, more focused modules?**
  _Cohesion score 0.1286549707602339 - nodes in this community are weakly interconnected._