# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 387 files · ~74,317 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 4774 nodes · 11040 edges · 281 communities (136 shown, 145 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1483 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0a4da0a4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- DeliveryController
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
- HTTPRequest
- _make_day_group
- SettingsController
- BackendSpy
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- test_server.py
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
- clear-cache
- MetaRepository
- SettingsUseCase
- maria_cacau/backend/utils/__init__.py
- SheetModel
- bump
- MetaScreen
- CacheStorage
- DSComboBox
- GoogleSheetsDataSource
- DataSourceProtocol
- meta_conversion/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- .test_first_setup_leaves_the_app_ready
- ConnectAuthAPI
- ProductsScreen
- DSDialog
- StorageLocation
- shared/mapper.py
- pytest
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
- test_isolation.py
- bump
- list/schema.json
- AppCoordinator
- SheetsRepository
- CpfValidationView
- from_response
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- summary/domain/use_case.py
- SettingsScreen
- settings.py
- CacheStorage
- .get_by_period
- DeliveryView
- RecordingClient
- NetworkError
- conversion/test_service.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- OrderMapper
- BackendError
- call
- parametrize
- .find
- _sheets.py
- format_int
- AuthUseCase
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- payments/test_service.py
- SaveDialog
- policies
- Delivery
- test_payload.py
- CallSpy
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- OrderNotFoundError
- Maria Cacau — App
- deliveries/response/example.json
- to_datetime
- auth/data/test_repository.py
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- screen_of
- TestBuildUserData
- KeychainStorage
- ProductRowModel
- MockDataSource
- MetaConversionView
- DeliveriesSummary
- maria-cacau
- test_address.py
- MemoryKeyring
- test_sheet_failures.py
- SheetNormalizer
- item/example.json
- address
- financial
- AppInitUseCase
- maria_cacau/backend/features/auth/route.py
- .from_response
- customer
- delivery
- receiver
- MetaConversionController
- _product
- SpyReportView
- customization
- item/schema.json
- list/example.json
- normalize_phone
- meta
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- MetaConversionUseCase
- FileStorage
- UsageService
- maria_cacau/backend/features/sheet/route.py
- TestOrderMapperProductsNote
- Backend
- _frame
- DSDateInput
- settings
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- build_user_data
- .day_groups
- TestOrderMapperDelivery
- TestDeliveriesReport
- shared/test_mapper.py
- maria_cacau/core/network/_observability.py
- meta
- .keychain_unavailable
- .test_brazilian_currency
- .test_number_label
- test_numbers.py
- TestUnitIsolationNetwork
- DSLabel
- meta_conversion/domain/events.py
- TestDeliveriesMapper

## God Nodes (most connected - your core abstractions)
1. `BackendSpy` - 93 edges
2. `SettingsScreen` - 86 edges
3. `SecurityStorage` - 68 edges
4. `ProductsScreen` - 68 edges
5. `MetaScreen` - 61 edges
6. `SheetModel` - 57 edges
7. `SheetsRepository` - 54 edges
8. `HTTPResponse` - 52 edges
9. `CacheStorage` - 50 edges
10. `AuthRepository` - 50 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `_tracked_init()` --uses--> `StorageIndex`  [INFERRED]
  tests/support/isolation.py → maria_cacau/core/storage/_index.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `TestSheetRoute` --uses--> `BackendServer`  [INFERRED]
  tests/unit/backend/features/sheet/test_route.py → maria_cacau/backend/_server.py
- `TestIsReady` --uses--> `CredentialsFormatError`  [INFERRED]
  tests/unit/backend/data_source/test_google_sheets.py → maria_cacau/backend/data_source/errors/_errors.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (281 total, 145 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.09
Nodes (8): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, view_title(), DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.10
Nodes (6): _discard(), _resolve_data_dir(), _resolve_environment(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 3 - "SecurityStorage"
Cohesion: 0.06
Nodes (13): SecurityStorage, clear_meta_credentials(), seed_meta_credentials(), seed_storage(), _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll (+5 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.09
Nodes (6): API, entity(), HTTPMethod, HTTPRequest, HTTPResponse, StorageHandler

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 7 - ".log"
Cohesion: 0.11
Nodes (3): DeliveryController, SummaryController, SummaryView

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 11 - "_SheetsSection"
Cohesion: 0.07
Nodes (3): _SecuritySection, _SheetFormCard, _SheetsSection

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.06
Nodes (19): ConversionOrderModel, ConversionRowModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row(), _data_rows() (+11 more)

### Community 13 - "Enum"
Cohesion: 0.13
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.07
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.07
Nodes (15): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error() (+7 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.11
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, PendentRowModel, _order(), TestPaymentsMapper

### Community 41 - "SummaryView"
Cohesion: 0.15
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "normalize_date"
Cohesion: 0.12
Nodes (5): normalize_date(), to_ranges(), TestDateRange, TestNormalizeDate, TestToRanges

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.06
Nodes (26): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+18 more)

### Community 66 - "HTTPRequest"
Cohesion: 0.06
Nodes (10): Como funciona, BackendServer, LocalClient, HTTPRequest, FailingClient, list_orders(), post_auth(), TestAuthRoute (+2 more)

### Community 67 - "_make_day_group"
Cohesion: 0.23
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 68 - "SettingsController"
Cohesion: 0.06
Nodes (6): _EventBus, FeatureEvents, AuthViewModel, SettingsController, SettingsView, FeatureEvents

### Community 69 - "BackendSpy"
Cohesion: 0.07
Nodes (17): AuthRepository, AuthUseCase, BackendSpy, service_account(), write_bytes(), write_json(), _nothing_saved(), _saved_credentials() (+9 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.06
Nodes (13): HTTPClientContract, clear_override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError, HTTPResponse (+5 more)

### Community 72 - "ErrorModel"
Cohesion: 0.06
Nodes (11): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+3 more)

### Community 73 - "test_server.py"
Cohesion: 0.07
Nodes (12): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesRepository, _service() (+4 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.15
Nodes (10): PaymentCols, ProductCols, SheetCols, SheetTabs, _meta_order(), _paid(), _Item, _money() (+2 more)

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
Cohesion: 0.06
Nodes (16): MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository, _post(), graph_error() (+8 more)

### Community 79 - "SettingsUseCase"
Cohesion: 0.07
Nodes (13): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel (+5 more)

### Community 80 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.18
Nodes (3): split_city_state(), strip_accents(), TestStripAccents

### Community 81 - "SheetModel"
Cohesion: 0.08
Nodes (11): SheetModel, SheetsUseCase, SheetsViewModel, backend(), _in_use(), TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseQueries (+3 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.09
Nodes (9): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+1 more)

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.09
Nodes (8): GoogleSheetsDataSource, no_prewarm(), numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder, TestPeriodWithSpaces

### Community 88 - "meta_conversion/data/repository.py"
Cohesion: 0.07
Nodes (7): API, HTTPMethod, DisconnectAuthAPI, ConversionAPI, OrderAPI, OrdersSummaryAPI, RemoveSheetAPI

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.11
Nodes (10): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, PaymentCols, ProductCols, SheetCols (+2 more)

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.11
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - ".test_first_setup_leaves_the_app_ready"
Cohesion: 0.11
Nodes (7): TestCertificate, empty_app(), TestSetup, write_certificate(), write_invalid_certificate(), Certificate, OpenDialog

### Community 95 - "ProductsScreen"
Cohesion: 0.13
Nodes (9): ProductsTab, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, OrderGroup (+1 more)

### Community 96 - "DSDialog"
Cohesion: 0.10
Nodes (6): DSDialog, DSDialogIcon, DSDialogModel, asset(), AuthController, AuthViewModel

### Community 97 - "StorageLocation"
Cohesion: 0.09
Nodes (5): StorageEvent, StorageHandler, _to_location(), resolve(), StorageLocation

### Community 98 - "shared/mapper.py"
Cohesion: 0.27
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+2 more)

### Community 99 - "pytest"
Cohesion: 0.05
Nodes (18): pytest_collection_modifyitems(), dialog_guard(), DialogAnswer, expected_dialog(), declare(), guards(), reject_exec(), network_guard() (+10 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.08
Nodes (14): DeliveriesId, MetaId, ProductsId, SidebarId, StatusBarId, HomeController, HomeFeaturesModel, HomeView (+6 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.09
Nodes (8): SheetColumnNotFoundError, date_range(), DateFormat, normalize_header(), normalize_order_number(), to_datetime(), to_dicts(), _SheetsViewModel

### Community 103 - "validate"
Cohesion: 0.07
Nodes (17): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal() (+9 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "json"
Cohesion: 0.06
Nodes (13): Services, OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, signals() (+5 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.10
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 109 - "StorageIndex"
Cohesion: 0.12
Nodes (4): StorageIndex, TestStorageIndexLoad, TestStorageIndexWrite, TestUnitIsolationIndexCreatedInside

### Community 110 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.27
Nodes (6): DeliveryModel, DeliveryStatsModel, _build_report(), DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 112 - "test_isolation.py"
Cohesion: 0.05
Nodes (26): AppSession, fail_next_connect(), fail_next_read(), raise_pending_connect(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse (+18 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "AppCoordinator"
Cohesion: 0.09
Nodes (7): AppCoordinator, MenuHandler, MainWindow, main(), AuthView, find_main_window(), main_window()

### Community 116 - "SheetsRepository"
Cohesion: 0.06
Nodes (11): SheetsRepository, seed_sheets(), _saved(), TestSheetsRepositoryActiveAtOpening, TestSheetsRepositoryBackendFailure, TestSheetsRepositoryConnect, TestSheetsRepositoryFind, TestSheetsRepositoryLink (+3 more)

### Community 117 - "CpfValidationView"
Cohesion: 0.12
Nodes (4): connect(), CpfValidationController, CpfValidationView, SheetCreateView

### Community 118 - "from_response"
Cohesion: 0.13
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, OrdersRepository (+1 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.14
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "summary/domain/use_case.py"
Cohesion: 0.11
Nodes (10): _build_report(), _products_lines(), SummaryUseCase, _to_sorted_counts(), SummaryViewModel, Arquitetura, Fluxo de erro, Fluxo principal (+2 more)

### Community 125 - "SettingsScreen"
Cohesion: 0.13
Nodes (6): SettingsId, link(), _in_use_bar(), TestSheets, SettingsScreen, SheetRow

### Community 126 - "settings.py"
Cohesion: 0.07
Nodes (5): AuthSignals, DeliverySignals, MetaConversionSignals, SettingsSignals, SheetsSignals

### Community 127 - "CacheStorage"
Cohesion: 0.06
Nodes (10): CacheStorage, SelectSheetAPI, _extract_sheet_id(), open_app_with(), reopen_app(), restore_standard_state(), TestCacheStorageCleanAll, TestCacheStorageDelete (+2 more)

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 130 - "RecordingClient"
Cohesion: 0.06
Nodes (15): configure(), get_client(), json_response(), RecordingClient, pytest_collection_modifyitems(), clean_config(), Item, OrdersAPI (+7 more)

### Community 131 - "NetworkError"
Cohesion: 0.11
Nodes (8): clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 132 - "conversion/test_service.py"
Cohesion: 0.08
Nodes (12): ConversionService, meta_error_response(), SheetSpy, configured(), logged(), order(), sheet(), shop_clock() (+4 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.14
Nodes (3): GoogleSheetsDataSource, fetch(), _SheetsViewModel

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.12
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.11
Nodes (11): BackendServer, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel (+3 more)

### Community 137 - "call"
Cohesion: 0.10
Nodes (8): ConnectAuthAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), AuthRepository, SummaryRepository, NoCachedCredentialsError, call()

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 140 - "_sheets.py"
Cohesion: 0.11
Nodes (6): raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "format_int"
Cohesion: 0.33
Nodes (3): format_int(), SummaryStatsModel, TestSummaryStatsModel

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.17
Nodes (7): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, _products_lines(), SummaryViewModel

### Community 144 - "payments/test_service.py"
Cohesion: 0.08
Nodes (7): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 145 - "SaveDialog"
Cohesion: 0.07
Nodes (8): save_text_file(), TestProductsReport, SaveDialog, TestSaveTextFile, _Setup, TestReportControllerMixinClearAndError, TestReportControllerMixinCopy, TestReportControllerMixinSave

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 148 - "test_payload.py"
Cohesion: 0.07
Nodes (6): build_event(), event_id_from_order_number(), event_time_from_payment_date(), TestBuildEvent, TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.09
Nodes (9): CallSpy, method(), DataSourceStub, get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute (+1 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.09
Nodes (8): OrderModel, SpySummaryRepository, _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport, TestSummaryUseCaseStats

### Community 152 - "DeliveriesScreen"
Cohesion: 0.16
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "OrderNotFoundError"
Cohesion: 0.07
Nodes (12): OrderNotFoundError, OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, _row() (+4 more)

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "to_datetime"
Cohesion: 0.21
Nodes (3): DateFormat, to_datetime(), TestToDatetime

### Community 157 - "auth/data/test_repository.py"
Cohesion: 0.10
Nodes (9): StorageKey, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, install_backend(), backend(), backend(), backend() (+1 more)

### Community 158 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.10
Nodes (6): FeatureEvents, SummarySignals, SummaryController, ReportControllerMixin, _ReportResult, _ReportView

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.09
Nodes (11): override(), SummaryRepository, failing(), json_response(), MockHTTPClient, raw_response(), RequestSignals, signals() (+3 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (4): screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 165 - "KeychainStorage"
Cohesion: 0.13
Nodes (3): KeychainStorage, _set_platform_backend(), TestKeychainStorage

### Community 166 - "ProductRowModel"
Cohesion: 0.12
Nodes (7): OrdersSummaryMapper, ProductRowModel, ProductsSummaryModel, _payload(), TestOrdersSummaryMapper, TestProductRowModel, TestProductsSummaryModel

### Community 167 - "MockDataSource"
Cohesion: 0.14
Nodes (4): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

### Community 168 - "MetaConversionView"
Cohesion: 0.18
Nodes (3): ConversionNoticeModel, ConversionScreenModel, MetaConversionView

### Community 170 - "DeliveriesSummary"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, SpyDeliveryRepository, _pendent(), _run(), _summary(), TestDeliveryUseCaseReport

### Community 178 - "test_address.py"
Cohesion: 0.12
Nodes (4): normalize_zip(), TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 183 - "test_sheet_failures.py"
Cohesion: 0.08
Nodes (10): handle_api(), _create_client(), track_api_usage(), AppEnvironment, create_sheets_client(), FakeReply, FakeSession, RecordingVM (+2 more)

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 188 - "AppInitUseCase"
Cohesion: 0.15
Nodes (3): AppInitUseCase, TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening

### Community 189 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.13
Nodes (4): connect(), disconnect(), AuthService, put_conversion()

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

### Community 196 - "SpyReportView"
Cohesion: 0.14
Nodes (3): SpyReportView, _Controller, setup()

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

### Community 202 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.24
Nodes (7): format_brl(), CarrierRowModel, DeliveryCount, PendentTableRowModel, _carrier_rows(), _table_row(), TestDeliveryUseCaseSummary

### Community 203 - "MetaConversionUseCase"
Cohesion: 0.20
Nodes (3): MetaConversionUseCase, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 204 - "FileStorage"
Cohesion: 0.10
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 206 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.19
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 213 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.22
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 214 - "build_user_data"
Cohesion: 0.29
Nodes (3): build_user_data(), _hash(), state_from_zip()

### Community 222 - ".day_groups"
Cohesion: 0.28
Nodes (3): DayGroup, _group_quantities(), _quantity()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1732 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **145 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SettingsScreen` connect `SettingsScreen` to `pytest`, `SettingsController`, `source/controller.py`, `.find`, `settings`, `.test_first_setup_leaves_the_app_ready`, `settings.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 25 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `ProductsScreen` connect `ProductsScreen` to `pytest`, `source/controller.py`, `.find`, `SaveDialog`, `settings`, `DeliveriesScreen`, `.test_first_setup_leaves_the_app_ready`, `.day_groups`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08901515151515152 - nodes in this community are weakly interconnected._