# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 391 files · ~76,469 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 4872 nodes · 11297 edges · 301 communities (146 shown, 155 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1517 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2254e3b3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- RecordingClient
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- meta_conversion/domain/use_case.py
- Enum
- SheetBuilder
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SummaryView
- normalize_date
- maria_cacau/backend/data_source/errors/_errors.py
- CacheStorage
- _make_day_group
- SettingsView
- BackendSpy
- app-ci.yml
- test_response.py
- ErrorModel
- test_server.py
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
- clear-cache
- MetaRepository
- settings/domain/test_use_case.py
- maria_cacau/backend/utils/__init__.py
- SheetsUseCase
- bump
- MetaScreen
- call
- DSComboBox
- GoogleSheetsDataSource
- DataSourceProtocol
- meta_conversion/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- .test_first_setup_leaves_the_app_ready
- meta_conversion/data/repository.py
- ProductsScreen
- DSDialog
- StorageHandler
- shared/test_mapper.py
- test_client.py
- user_data
- source/controller.py
- _SheetsViewModel
- validate
- attributes
- json
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- StorageIndex
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- isolation.py
- bump
- list/schema.json
- AppCoordinator
- SheetsRepository
- SheetCreateView
- from_response
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SettingsScreen
- pytest
- connect
- .get_by_period
- DeliveryView
- maria_cacau/core/network/__init__.py
- NetworkError
- conversion/test_service.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- screens/settings.py
- BackendError
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- parametrize
- .find
- _sheets.py
- format_int
- AuthController
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- PaymentsRepository
- SaveDialog
- policies
- get_client
- frozen_datetime
- CallSpy
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- OrderNotFoundError
- Maria Cacau — App
- deliveries/response/example.json
- to_datetime
- pytest
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- screen_of
- TestBuildUserData
- KeychainStorage
- test_setup.py
- MockDataSource
- MetaConversionView
- DeliveriesSummary
- maria-cacau
- test_address.py
- test_isolation.py
- test_sheet_failures.py
- conversion_order
- item/example.json
- address
- financial
- DeliveriesRepository
- conversion/route.py
- OrderModel
- customer
- delivery
- receiver
- meta_conversion/presentation/controller.py
- _product
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- normalize_phone
- meta
- maria_cacau/core/error/__init__.py
- MetaConversionUseCase
- FileStorage
- OrderMapper
- maria_cacau/backend/features/auth/route.py
- TestOrderMapperProductsNote
- Backend
- _frame
- meta/_data.py
- maria_cacau/app/coordinator.py
- API
- SettingsController
- maria_cacau/features/auth/domain/events.py
- TestReportControllerMixinSave
- MainWindow
- SheetNormalizer
- _service
- maria_cacau/backend/_server.py
- .keychain_unavailable
- error/test_errors.py
- TestOrderMapperDelivery
- test_numbers.py
- AuthUseCase
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- DSLabel
- _SheetFormCard
- orders/test_service.py
- test_server.py
- .save
- _SecuritySection
- maria_cacau/core/network/_observability.py
- test_google_sheets.py
- FakeReply
- _service
- ProductsSummaryModel
- ReportControllerMixin
- TestAuthRoute
- _ReportView
- clean_config
- clean_config
- build_user_data
- meta
- signals

## God Nodes (most connected - your core abstractions)
1. `BackendSpy` - 98 edges
2. `SettingsScreen` - 87 edges
3. `SecurityStorage` - 70 edges
4. `ProductsScreen` - 68 edges
5. `MetaScreen` - 61 edges
6. `SheetsRepository` - 57 edges
7. `SheetModel` - 57 edges
8. `CacheStorage` - 53 edges
9. `HTTPResponse` - 52 edges
10. `AuthRepository` - 52 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `_tracked_init()` --uses--> `StorageIndex`  [INFERRED]
  tests/support/isolation.py → maria_cacau/core/storage/_index.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `launched()` --uses--> `AppCoordinator`  [INFERRED]
  tests/unit/app/test_coordinator.py → maria_cacau/app/coordinator.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (301 total, 155 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.10
Nodes (5): _discard(), _resolve_data_dir(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 3 - "SecurityStorage"
Cohesion: 0.06
Nodes (14): StorageEvent, resolve(), StorageLocation, SecurityStorage, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll (+6 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.08
Nodes (8): API, entity(), clear_override(), configure(), override(), HTTPRequest, HTTPResponse, StorageHandler

### Community 5 - "SheetsRepository"
Cohesion: 0.29
Nodes (3): _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "RecordingClient"
Cohesion: 0.10
Nodes (10): configure(), json_response(), RecordingClient, pytest_collection_modifyitems(), Item, OrdersAPI, TestAPIClientChoice, TestAPIRequest (+2 more)

### Community 7 - ".log"
Cohesion: 0.11
Nodes (3): DeliveryController, SummaryController, SummaryView

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.17
Nodes (15): ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row() (+7 more)

### Community 13 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.07
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.18
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.11
Nodes (10): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody (+2 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.10
Nodes (12): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel (+4 more)

### Community 41 - "SummaryView"
Cohesion: 0.19
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "normalize_date"
Cohesion: 0.11
Nodes (6): _is_valid_date(), normalize_date(), to_ranges(), TestDateRange, TestNormalizeDate, TestToRanges

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.07
Nodes (21): ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, InvalidCredentialsError, InvalidDateFormatError (+13 more)

### Community 66 - "CacheStorage"
Cohesion: 0.04
Nodes (22): AppSession, CacheStorage, StorageKey, DisconnectAuthAPI, InvalidMetaCredentialsError, NoCachedCredentialsError, clear_meta_credentials(), seed_meta_credentials() (+14 more)

### Community 67 - "_make_day_group"
Cohesion: 0.39
Nodes (5): _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 69 - "BackendSpy"
Cohesion: 0.06
Nodes (17): AuthRepository, AppInitUseCase, BackendSpy, seed_certificate(), service_account(), write_json(), _nothing_saved(), _saved_credentials() (+9 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 73 - "test_server.py"
Cohesion: 0.13
Nodes (9): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper, TestDeliveriesService (+1 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.09
Nodes (12): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsMapper, _meta_order(), _paid(), _Item (+4 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/core/observability.py"
Cohesion: 0.13
Nodes (4): AppEvent, _Observability, Event, TestObservabilityFormat

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "MetaRepository"
Cohesion: 0.05
Nodes (23): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository, _post() (+15 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.07
Nodes (12): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel (+4 more)

### Community 80 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.18
Nodes (3): split_city_state(), strip_accents(), TestStripAccents

### Community 81 - "SheetsUseCase"
Cohesion: 0.06
Nodes (10): unexpected_error(), SheetsUseCase, SheetsViewModel, _in_use(), TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseQueries, TestSheetsUseCaseRemove (+2 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.10
Nodes (5): sent_label(), TestMetaFailures, TestMetaQuery, TestMetaSend, MetaScreen

### Community 84 - "call"
Cohesion: 0.10
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call(), CacheStorage

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (7): GoogleSheetsDataSource, numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder, TestPeriodWithSpaces

### Community 88 - "meta_conversion/data/repository.py"
Cohesion: 0.08
Nodes (5): API, ConnectAuthAPI, ConversionAPI, OrderAPI, SaveAPI

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.10
Nodes (6): _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.11
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - ".test_first_setup_leaves_the_app_ready"
Cohesion: 0.17
Nodes (4): TestCertificate, TestSetup, Certificate, OpenDialog

### Community 94 - "meta_conversion/data/repository.py"
Cohesion: 0.11
Nodes (3): OrderMapper, body(), TestOrderMapper

### Community 95 - "ProductsScreen"
Cohesion: 0.10
Nodes (10): TestOpen, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, _group_quantities() (+2 more)

### Community 96 - "DSDialog"
Cohesion: 0.17
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.25
Nodes (11): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+3 more)

### Community 99 - "test_client.py"
Cohesion: 0.08
Nodes (9): Como funciona, HTTPClientContract, LocalClient, HTTPRequest, HTTPResponse, FailingClient, post_auth(), ClockStub (+1 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.11
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+1 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (4): SheetColumnNotFoundError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "validate"
Cohesion: 0.07
Nodes (16): NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal(), days_ago() (+8 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "json"
Cohesion: 0.16
Nodes (8): MetaConversionRepository, ClientStub, http_response(), TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder, TestMetaConversionRepositoryProgress, TestMetaConversionRepositorySend, use_client()

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (7): DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), ErrorModel, get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.10
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 109 - "StorageIndex"
Cohesion: 0.10
Nodes (6): StorageIndex, _to_location(), TestStorageIndexLoad, TestStorageIndexWrite, _module_storage(), TestUnitIsolationIndexCreatedInside

### Community 110 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.14
Nodes (10): DeliveryModel, DeliveryStatsModel, _build_report(), DeliveryUseCase, DeliveryViewModel, Arquitetura, Delivery, Fluxo de erro (+2 more)

### Community 112 - "isolation.py"
Cohesion: 0.07
Nodes (18): fail_next_connect(), fail_next_read(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events(), reset_meta_post() (+10 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "AppCoordinator"
Cohesion: 0.17
Nodes (4): AppCoordinator, main(), find_main_window(), main_window()

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (17): HTTPMethod, RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, seed_sheets(), backend() (+9 more)

### Community 118 - "from_response"
Cohesion: 0.18
Nodes (7): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, http_error()

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 121 - "AppCoordinator"
Cohesion: 0.16
Nodes (3): AppCoordinator, MainWindow, BackendServer

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "DeliveryView"
Cohesion: 0.12
Nodes (4): FeatureEvents, DeliverySummaryModel, DeliveryController, DeliveryView

### Community 124 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (3): ErrorMapper, failure(), TestErrorMapperFromResponse

### Community 125 - "SettingsScreen"
Cohesion: 0.10
Nodes (6): link(), _in_use_bar(), TestSheets, settings(), SettingsScreen, SheetRow

### Community 126 - "pytest"
Cohesion: 0.07
Nodes (14): DeliveriesId, ProductsId, ProductsTab, SettingsId, SidebarId, StatusBarId, empty_app(), write_certificate() (+6 more)

### Community 127 - "connect"
Cohesion: 0.14
Nodes (4): connect(), DSButton, CpfValidationController, CpfValidationView

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.10
Nodes (5): DSGroupBox, DSDateInput, DSTextInput, DeliveryView, DSTextView

### Community 130 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (7): clear_override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError, TestNetworkErrors

### Community 131 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 132 - "conversion/test_service.py"
Cohesion: 0.08
Nodes (12): ConversionService, meta_error_response(), SheetSpy, configured(), logged(), order(), sheet(), shop_clock() (+4 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.10
Nodes (8): GoogleSheetsDataSource, _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), _SheetsViewModel

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.12
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 135 - "screens/settings.py"
Cohesion: 0.07
Nodes (9): _EventBus, MetaId, AuthSignals, DeliverySignals, MetaConversionSignals, SettingsSignals, SummarySignals, FeatureEvents (+1 more)

### Community 136 - "BackendError"
Cohesion: 0.17
Nodes (8): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, BackendError, generic_mapper(), translate()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 140 - "_sheets.py"
Cohesion: 0.10
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "format_int"
Cohesion: 0.16
Nodes (5): format_int(), SummaryStatsModel, TestFormatBrl, TestFormatInt, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.11
Nodes (8): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, view_title(), _products_lines(), SummaryViewModel

### Community 144 - "PaymentsRepository"
Cohesion: 0.19
Nodes (3): PaymentsRepository, get_payments_pendent(), PaymentsService

### Community 145 - "SaveDialog"
Cohesion: 0.16
Nodes (4): save_text_file(), TestProductsReport, SaveDialog, TestSaveTextFile

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "frozen_datetime"
Cohesion: 0.06
Nodes (7): build_event(), event_id_from_order_number(), event_time_from_payment_date(), frozen_datetime(), TestBuildEvent, TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.10
Nodes (9): CallSpy, method(), DataSourceStub, get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute (+1 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.08
Nodes (7): SpySummaryRepository, _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport, TestSummaryUseCaseStats

### Community 152 - "DeliveriesScreen"
Cohesion: 0.13
Nodes (7): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesReport, TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "OrderNotFoundError"
Cohesion: 0.16
Nodes (6): DataSourceNotReadyError, check_connection(), get_order(), get_orders(), OrdersMapper, Order

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "to_datetime"
Cohesion: 0.21
Nodes (3): DateFormat, to_datetime(), TestToDatetime

### Community 157 - "pytest"
Cohesion: 0.11
Nodes (8): InvalidCertificateFileError, install_backend(), write_bytes(), backend(), backend(), TestAuthUseCaseConfigure, TestAuthUseCaseConfigureOverExisting, backend()

### Community 158 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.09
Nodes (10): OrdersSummaryAPI, FeatureEvents, SummaryUseCase, SummaryController, SummaryViewModel, Arquitetura, Fluxo de erro, Fluxo principal (+2 more)

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.09
Nodes (12): override(), Services, SummaryRepository, failing(), json_response(), MockHTTPClient, raw_response(), RequestSignals (+4 more)

### Community 163 - "screen_of"
Cohesion: 0.12
Nodes (4): screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 165 - "KeychainStorage"
Cohesion: 0.11
Nodes (3): KeychainStorage, TestKeychainStorage, TestKeychainStoragePlatformChoice

### Community 166 - "test_setup.py"
Cohesion: 0.08
Nodes (14): pytest_collection_modifyitems(), dialog_guard(), expected_dialog(), declare(), guards(), reject_exec(), network_guard(), _press() (+6 more)

### Community 167 - "MockDataSource"
Cohesion: 0.15
Nodes (3): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

### Community 168 - "MetaConversionView"
Cohesion: 0.13
Nodes (3): ConversionNoticeModel, MetaConversionController, MetaConversionView

### Community 170 - "DeliveriesSummary"
Cohesion: 0.12
Nodes (10): format_brl(), CarrierRowModel, PendentTableRowModel, _carrier_rows(), _table_row(), _pendent(), _run(), _summary() (+2 more)

### Community 178 - "test_address.py"
Cohesion: 0.18
Nodes (3): normalize_zip(), TestNormalizeZip, TestSplitCityState

### Community 179 - "test_isolation.py"
Cohesion: 0.06
Nodes (11): MemoryKeyring, block_system_keychain(), refuse_system(), SystemKeychainBlocked, _dirty(), _nested_storage(), _snapshot(), TestUnitIsolationFixture (+3 more)

### Community 183 - "test_sheet_failures.py"
Cohesion: 0.10
Nodes (8): handle_api(), _create_client(), track_api_usage(), date_range(), DateFormat, normalize_header(), to_datetime(), RecordingVM

### Community 184 - "conversion_order"
Cohesion: 0.13
Nodes (4): conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 189 - "conversion/route.py"
Cohesion: 0.17
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 190 - "OrderModel"
Cohesion: 0.11
Nodes (9): OrdersSummaryMapper, DayModel, OrderModel, ProductRowModel, _payload(), TestOrdersSummaryMapper, TestDayModel, TestOrderModel (+1 more)

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 195 - "_product"
Cohesion: 0.12
Nodes (3): _product(), TestOrderMapperFinancial, TestOrderMapperProducts

### Community 196 - "shared/test_report.py"
Cohesion: 0.10
Nodes (7): SpyReportView, _Controller, _Event, setup(), _Setup, TestReportControllerMixinClearAndError, TestReportControllerMixinCopy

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

### Community 202 - "maria_cacau/core/error/__init__.py"
Cohesion: 0.22
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 203 - "MetaConversionUseCase"
Cohesion: 0.12
Nodes (4): MetaConversionUseCase, MetaConversionViewModel, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 204 - "FileStorage"
Cohesion: 0.11
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.14
Nodes (4): connect(), disconnect(), AuthService, put_conversion()

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 210 - "meta/_data.py"
Cohesion: 0.20
Nodes (4): payment_label(), today(), TestMetaData, DataField

### Community 212 - "maria_cacau/app/coordinator.py"
Cohesion: 0.13
Nodes (5): CallCounter, launched(), run(), TestAppCoordinatorLaunch, WindowSpy

### Community 213 - "API"
Cohesion: 0.20
Nodes (5): DeliveriesAPI, PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI, OrdersRepository

### Community 228 - "maria_cacau/backend/_server.py"
Cohesion: 0.22
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 233 - "AuthUseCase"
Cohesion: 0.07
Nodes (4): AuthUseCase, AuthViewModel, TestAuthUseCaseClear, TestAuthUseCaseConfigureRestoresSheet

### Community 281 - "test_server.py"
Cohesion: 0.07
Nodes (9): ApiQuotaExceededError, SheetNotFoundError, BackendServer, TestSheetRoute, delete_sheet(), server(), TestBackendServerErrors, TestBackendServerUsageLog (+1 more)

### Community 285 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 287 - "_service"
Cohesion: 0.16
Nodes (6): MockDataSource, _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 288 - "ProductsSummaryModel"
Cohesion: 0.17
Nodes (5): ProductsSummaryModel, _build_report(), _products_lines(), _to_sorted_counts(), TestProductsSummaryModel

### Community 295 - "build_user_data"
Cohesion: 0.16
Nodes (4): build_user_data(), _hash(), state_from_zip(), TestStateFromZip

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1769 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **155 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ProductsScreen` connect `ProductsScreen` to `source/controller.py`, `test_setup.py`, `.find`, `SaveDialog`, `DeliveriesScreen`, `.test_first_setup_leaves_the_app_ready`, `pytest`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `SettingsScreen` connect `SettingsScreen` to `SettingsView`, `source/controller.py`, `screens/settings.py`, `.find`, `.test_first_setup_leaves_the_app_ready`, `pytest`, `ProductsScreen`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12554112554112554 - nodes in this community are weakly interconnected._