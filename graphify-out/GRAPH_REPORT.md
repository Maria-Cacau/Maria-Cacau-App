# Graph Report - Maria-Cacau-App  (2026-12-14)

## Corpus Check
- 464 files · ~110,834 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 6224 nodes · 15135 edges · 318 communities (156 shown, 162 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1925 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b602cdf3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- driver/session.py
- maria_cacau/core/network/__init__.py
- .log
- SettingsScreen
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
- Driver
- DriverWindow
- SettingsController
- BackendSpy
- driver/isolation.py
- test_response.py
- ErrorModel
- Recorder
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
- clear-cache
- MetaRepository
- settings/domain/test_use_case.py
- maria_cacau/backend/utils/__init__.py
- RecordingClient
- bump
- MetaScreen
- call
- DayModel
- GoogleSheetsDataSource
- DataSourceProtocol
- DriverError
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- .test_first_setup_leaves_the_app_ready
- http_response
- ProductsScreen
- test_driver_evidence.py
- _events.py
- shared/test_mapper.py
- test_client.py
- user_data
- source/controller.py
- _SheetsViewModel
- validate
- attributes
- open_session
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- describe.py
- Delivery
- isolation.py
- bump
- list/schema.json
- cli.py
- SheetsRepository
- SheetCreateView
- Path
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- main
- RequestTracker
- pytest
- .test_open_with_certificate_and_no_sheet_shows_error_on_query
- .get_by_period
- connect
- test_network.py
- start
- conversion/test_service.py
- GoogleSheetsDataSource
- CpfValidationView
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- BackendError
- from_response
- test_handler.py
- .find
- _sheets.py
- test_real_network.py
- Calls
- environment
- payments/test_service.py
- SaveDialog
- policies
- test_describe.py
- frozen_datetime
- orders/test_route.py
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- refuse_output
- Maria Cacau — App
- deliveries/response/example.json
- to_datetime
- AppInitUseCase
- Summary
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
- MemoryKeyring
- Patches
- conversion_order
- item/example.json
- address
- financial
- DeliveriesRepository
- shared/test_mapper.py
- Traffic
- customer
- delivery
- receiver
- pipeline
- _product
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- normalize_phone
- meta
- test_real_meta.py
- MetaConversionUseCase
- FileStorage
- OrderMapper
- maria_cacau/backend/features/auth/route.py
- TestOrderMapperProductsNote
- Backend
- mask_raw
- recheck.yml
- AppCoordinator
- .test_brazilian_currency
- TestUnitIsolationNetwork
- DeliveryViewModel
- _frame
- driver
- SheetNormalizer
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- write
- .keychain_unavailable
- install
- TestOrderMapperDelivery
- _usage.py
- maria_cacau/backend/features/sheet/route.py
- compare
- policies
- .send
- orders/test_service.py
- CallSpy
- CacheStorage
- mask_value
- session_dir
- test_google_sheets.py
- FakeReply
- Entry
- Rule
- frozen_datetime
- strings.py
- is_secret_name
- patches
- DSComboBox
- DSLabel
- build_user_data
- deliveries
- products
- TestTimezone
- signals
- Origin

## God Nodes (most connected - your core abstractions)
1. `DriverError` - 128 edges
2. `BackendSpy` - 98 edges
3. `SettingsScreen` - 87 edges
4. `SecurityStorage` - 84 edges
5. `ProductsScreen` - 68 edges
6. `Driver` - 64 edges
7. `MetaScreen` - 61 edges
8. `HTTPResponse` - 59 edges
9. `CacheStorage` - 59 edges
10. `SheetsRepository` - 57 edges

## Surprising Connections (you probably didn't know these)
- `request()` --calls--> `original()`  [INFERRED]
  maria_cacau/backend/data_source/_usage.py → tests/unit/tools/driver/test_files.py
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `_tracked_init()` --uses--> `StorageIndex`  [INFERRED]
  tests/support/isolation.py → maria_cacau/core/storage/_index.py
- `Estrutura` --references--> `DriverError`  [INFERRED]
  tools/driver/README.md → tools/driver/protocol.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (318 total, 162 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.05
Nodes (12): CpfValidationResult, DeliveriesSummary, PendentOrder, CpfValidationSignals, DeliverySignals, SummarySignals, AuthUseCase, CpfValidationUseCase (+4 more)

### Community 2 - "environment.py"
Cohesion: 0.11
Nodes (6): _discard(), _resolve_data_dir(), _resolve_environment(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 3 - "SecurityStorage"
Cohesion: 0.03
Nodes (32): StorageHandler, StorageIndex, _to_location(), resolve(), StorageLocation, SecurityStorage, fail_next_read(), snapshot() (+24 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (13): API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError (+5 more)

### Community 5 - "driver/session.py"
Cohesion: 0.04
Nodes (41): temp_root(), TestSessionState, TestRealLifecycle, call_in_thread(), run(), directory(), handler(), Handler (+33 more)

### Community 6 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.04
Nodes (18): API, clear_override(), configure(), get_client(), ErrorMessages, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+10 more)

### Community 7 - ".log"
Cohesion: 0.06
Nodes (7): DSDialog, asset(), AuthController, DeliveryController, SummaryController, SummaryView, AuthViewModel

### Community 8 - "SettingsScreen"
Cohesion: 0.09
Nodes (7): link(), empty_app(), _in_use_bar(), TestSheets, settings(), SettingsScreen, SheetRow

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 11 - "_SheetsSection"
Cohesion: 0.07
Nodes (3): _SecuritySection, _SheetFormCard, _SheetsSection

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.13
Nodes (16): format_brl(), ConversionOrderModel, ConversionRowModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row() (+8 more)

### Community 13 - "Enum"
Cohesion: 0.12
Nodes (9): DSDialogIcon, DSDialogModel, DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent (+1 more)

### Community 14 - "SheetBuilder"
Cohesion: 0.07
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.08
Nodes (11): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody (+3 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (9): DeliveriesMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentRowModel, SpyDeliveryRepository, _order(), TestDeliveriesMapper (+1 more)

### Community 41 - "SummaryView"
Cohesion: 0.09
Nodes (12): ProductsSummaryModel, SummaryController, _current_week(), _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_groups_layout() (+4 more)

### Community 55 - "normalize_date"
Cohesion: 0.07
Nodes (12): _create_client(), track_api_usage(), request(), date_range(), DateFormat, normalize_date(), to_datetime(), to_ranges() (+4 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.06
Nodes (25): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+17 more)

### Community 66 - "Driver"
Cohesion: 0.05
Nodes (16): Driver, answer(), run(), settled(), _editor(), describe(), modal_dialog(), require_enabled() (+8 more)

### Community 67 - "DriverWindow"
Cohesion: 0.08
Nodes (20): DriverWindow, driver(), replies(), Replies, send(), TestDriverClick, next_command(), TestDriverPress (+12 more)

### Community 68 - "SettingsController"
Cohesion: 0.06
Nodes (8): _EventBus, FeatureEvents, AuthViewModel, SettingsScreenModel, SettingsController, SettingsView, FeatureEvents, SheetsSignals

### Community 69 - "BackendSpy"
Cohesion: 0.05
Nodes (25): AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, AuthUseCase, BackendSpy, install_backend(), service_account() (+17 more)

### Community 70 - "driver/isolation.py"
Cohesion: 0.06
Nodes (21): session_dir(), TestIsolationEnvironment, TestIsolationSandbox, TestIsolationViolations, quoted(), TestRealIsolation, build_environment(), canary_path() (+13 more)

### Community 72 - "ErrorModel"
Cohesion: 0.04
Nodes (14): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+6 more)

### Community 73 - "Recorder"
Cohesion: 0.08
Nodes (12): Clock, clock(), durations(), nearest(), recorder(), screen(), Screen, TestRecorderErrors (+4 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.08
Nodes (14): PaymentCols, ProductCols, SheetCols, SheetTabs, event_id_from_order_number(), normalize_decimal(), _meta_order(), _paid() (+6 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/core/observability.py"
Cohesion: 0.10
Nodes (5): AppEvent, _Observability, FeatureEvents, Event, TestObservabilityFormat

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (24): secrets, uses, with, default, description, required, type, clear-cache (+16 more)

### Community 78 - "MetaRepository"
Cohesion: 0.06
Nodes (20): MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository, _post(), AppEnvironment (+12 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.08
Nodes (11): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SheetRowModel, SettingsUseCase, SettingsViewModel, _save_certificate() (+3 more)

### Community 80 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.19
Nodes (3): split_city_state(), strip_accents(), TestStripAccents

### Community 81 - "RecordingClient"
Cohesion: 0.08
Nodes (14): json_response(), RecordingClient, pytest_collection_modifyitems(), Item, OrdersAPI, TestAPIResponse, get(), make() (+6 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.09
Nodes (9): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+1 more)

### Community 84 - "call"
Cohesion: 0.08
Nodes (10): ConnectAuthAPI, RemoveSheetAPI, SelectSheetAPI, AuthRepository, _extract_sheet_id(), SheetsRepository, AppInitUseCase, SheetModel (+2 more)

### Community 85 - "DayModel"
Cohesion: 0.09
Nodes (8): format_int(), DayModel, SummaryStatsModel, TestDayModel, TestOrderModel, TestProductRowModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (6): GoogleSheetsDataSource, numbers(), TestFetch, TestIsReady, TestUpdateOrder, TestPeriodWithSpaces

### Community 88 - "DriverError"
Cohesion: 0.05
Nodes (10): isolated_state(), TestProtocol, TestRealRunnerStart, TestRunnerIsolation, _open(), decode(), DriverError, encode() (+2 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.08
Nodes (9): get_deliveries(), to_response(), _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService (+1 more)

### Community 91 - "StatusBarController"
Cohesion: 0.11
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 93 - ".test_first_setup_leaves_the_app_ready"
Cohesion: 0.14
Nodes (6): TestCertificate, TestSetup, write_certificate(), write_invalid_certificate(), Certificate, OpenDialog

### Community 94 - "http_response"
Cohesion: 0.06
Nodes (12): OrderAPI, OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, TestMetaConversionRepositoryErrors (+4 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.11
Nodes (11): _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, DayGroup, _group_quantities() (+3 more)

### Community 96 - "test_driver_evidence.py"
Cohesion: 0.08
Nodes (19): driver(), files(), make_driver(), replies(), Replies, send(), TestAnswerFileCommand, save() (+11 more)

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.22
Nodes (11): PaymentsMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+3 more)

### Community 99 - "test_client.py"
Cohesion: 0.08
Nodes (11): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse, FailingClient (+3 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.11
Nodes (8): HomeController, HomeFeaturesModel, HomeView, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items(), SidebarView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (5): SheetColumnNotFoundError, normalize_header(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "validate"
Cohesion: 0.07
Nodes (16): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), days_ago() (+8 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "open_session"
Cohesion: 0.06
Nodes (16): FakeLaunch, FakeProcess, launch(), install(), TestOpenSession, launched(), stop(), TestOpenWithSource (+8 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService, ErrorModel

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.10
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 109 - "describe.py"
Cohesion: 0.08
Nodes (20): TestElement, date_text(), _describe(), visit(), _flags(), _input(), _key(), label_text() (+12 more)

### Community 110 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 112 - "isolation.py"
Cohesion: 0.04
Nodes (33): AppSession, StorageKey, DisconnectAuthAPI, fail_next_connect(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse (+25 more)

### Community 113 - "bump"
Cohesion: 0.06
Nodes (33): secrets, uses, with, default, description, options, required, type (+25 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "cli.py"
Cohesion: 0.09
Nodes (32): _action_text(), _body_argument(), _body_text(), _detail_text(), _directory(), _guard_path(), _headers_text(), _indent() (+24 more)

### Community 116 - "SheetsRepository"
Cohesion: 0.03
Nodes (27): HTTPRequestError, RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsViewModel (+19 more)

### Community 118 - "Path"
Cohesion: 0.08
Nodes (10): _Process, temp_root(), TestInstallLocks, TestRealFolder, popen(), TestRealRunnerChecks, install_locks(), check_real_folder() (+2 more)

### Community 119 - "unexpected_error"
Cohesion: 0.10
Nodes (5): SheetsUseCase, unexpected_error(), _products_lines(), SheetsViewModel, SummaryViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "main"
Cohesion: 0.10
Nodes (10): Calls, calls(), detail(), entry(), TestCli, TestCliNetwork, TestRealCli, open_session() (+2 more)

### Community 125 - "RequestTracker"
Cohesion: 0.11
Nodes (15): RequestSignals, TestRealShotInTheApp, Collected, Dialogs, dialogs(), settler(), signals(), TestRequestTracker (+7 more)

### Community 126 - "pytest"
Cohesion: 0.06
Nodes (12): DeliveriesId, MetaId, ProductsId, ProductsTab, SettingsId, SidebarId, StatusBarId, AuthSignals (+4 more)

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "connect"
Cohesion: 0.07
Nodes (6): connect(), DSButton, DSGroupBox, DSLoadingHandler, DeliveryView, DSTextView

### Community 130 - "test_network.py"
Cohesion: 0.12
Nodes (10): GatedClient, commands(), hit(), replies(), Replies, TestCall, execute(), TestFlaskRouteExists (+2 more)

### Community 131 - "start"
Cohesion: 0.10
Nodes (9): source(), FakeBus, FakeWindow, start(), Start, TestRunnerFileWindows, TestRunnerOutputGuard, TestRunnerSource (+1 more)

### Community 132 - "conversion/test_service.py"
Cohesion: 0.08
Nodes (12): ConversionService, meta_error_response(), SheetSpy, configured(), logged(), order(), sheet(), shop_clock() (+4 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.10
Nodes (8): GoogleSheetsDataSource, _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), _SheetsViewModel

### Community 134 - "CpfValidationView"
Cohesion: 0.14
Nodes (4): DSDateInput, DSTextInput, CpfValidationController, CpfValidationView

### Community 135 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.16
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (7): BackendServer, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "from_response"
Cohesion: 0.06
Nodes (20): DeliveriesAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, from_response() (+12 more)

### Community 138 - "test_handler.py"
Cohesion: 0.05
Nodes (8): handle_api(), api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 139 - ".find"
Cohesion: 0.07
Nodes (3): method(), ReportScreen, Screen

### Community 140 - "_sheets.py"
Cohesion: 0.10
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "test_real_network.py"
Cohesion: 0.10
Nodes (7): prepared(), transport(), TestRealNetworkInstalled, TestRealNetworkRules, check(), send(), NetworkRefusedError

### Community 142 - "Calls"
Cohesion: 0.14
Nodes (7): Calls, calls(), frames(), TestAnswerFileCommand, TestClipboardAndCompare, TestRecordCommand, TestRecordInRealMode

### Community 143 - "environment"
Cohesion: 0.13
Nodes (7): TestDataMode, TestDataModeSelection, environment(), prepare_data(), real_data_dir(), real_dir_of(), violations()

### Community 144 - "payments/test_service.py"
Cohesion: 0.09
Nodes (6): PaymentsRepository, get_payments_pendent(), PaymentsService, _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 145 - "SaveDialog"
Cohesion: 0.09
Nodes (6): save_text_file(), TestDeliveriesReport, TestProductsReport, SaveDialog, TestSaveTextFile, TestReportControllerMixinSave

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "test_describe.py"
Cohesion: 0.15
Nodes (4): _lines(), TestDescribe, window(), name_dialog()

### Community 148 - "frozen_datetime"
Cohesion: 0.08
Nodes (4): build_event(), event_time_from_payment_date(), TestBuildEvent, TestEventTime

### Community 149 - "orders/test_route.py"
Cohesion: 0.05
Nodes (16): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, DataSourceStub, _service(), TestDeliveriesMapper (+8 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.06
Nodes (19): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, _build_report(), _products_lines(), SummaryUseCase (+11 more)

### Community 152 - "DeliveriesScreen"
Cohesion: 0.19
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "refuse_output"
Cohesion: 0.18
Nodes (6): real_dir(), TestOutputGuardOutside, TestOutputGuardRealFolder, TestOutputGuardRepository, enclosing_repository(), refuse_output()

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "to_datetime"
Cohesion: 0.17
Nodes (3): DateFormat, to_datetime(), TestToDatetime

### Community 157 - "AppInitUseCase"
Cohesion: 0.11
Nodes (4): AppInitUseCase, seed_certificate(), TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening

### Community 158 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.08
Nodes (14): override(), Services, DeliveriesAPI, PaymentsPendentAPI, OrdersRepository, failing(), json_response(), MockHTTPClient (+6 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (4): screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 165 - "KeychainStorage"
Cohesion: 0.09
Nodes (5): KeychainStorage, _set_platform_backend(), BackendDouble, TestKeychainStorage, TestKeychainStoragePlatformChoice

### Community 166 - "test_setup.py"
Cohesion: 0.07
Nodes (14): pytest_collection_modifyitems(), dialog_guard(), DialogAnswer, expected_dialog(), declare(), guards(), reject_exec(), network_guard() (+6 more)

### Community 167 - "MockDataSource"
Cohesion: 0.07
Nodes (12): get_order(), get_orders(), OrdersMapper, MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), _row() (+4 more)

### Community 168 - "MetaConversionView"
Cohesion: 0.12
Nodes (4): ConversionNoticeModel, ConversionScreenModel, MetaConversionController, MetaConversionView

### Community 170 - "DeliveriesSummary"
Cohesion: 0.10
Nodes (15): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row() (+7 more)

### Community 178 - "test_address.py"
Cohesion: 0.13
Nodes (4): state_from_zip(), TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 179 - "MemoryKeyring"
Cohesion: 0.10
Nodes (5): MemoryKeyring, block_system_keychain(), refuse_system(), SystemKeychainBlocked, TestUnitIsolationKeychain

### Community 183 - "Patches"
Cohesion: 0.07
Nodes (14): Base, Owner, TestPatches, sent(), FakeClient, FakeHttp, installed(), TestRealSheets (+6 more)

### Community 184 - "conversion_order"
Cohesion: 0.13
Nodes (3): conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay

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

### Community 194 - "pipeline"
Cohesion: 0.11
Nodes (17): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+9 more)

### Community 195 - "_product"
Cohesion: 0.12
Nodes (3): _product(), TestOrderMapperFinancial, TestOrderMapperProducts

### Community 196 - "shared/test_report.py"
Cohesion: 0.09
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

### Community 202 - "test_real_meta.py"
Cohesion: 0.18
Nodes (6): TestRealMeta, token_reads(), MetaSendRefusedError, RealModeRefusedError, install(), _refuse()

### Community 203 - "MetaConversionUseCase"
Cohesion: 0.15
Nodes (4): MetaConversionUseCase, MetaConversionViewModel, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 204 - "FileStorage"
Cohesion: 0.07
Nodes (8): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve, base(), TestOverlay, _check(), Overlay

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.27
Nodes (3): connect(), disconnect(), AuthService

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "mask_raw"
Cohesion: 0.17
Nodes (5): TestMaskRaw, TestWholeBody, hides_whole_body(), mask_body(), mask_raw()

### Community 210 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 212 - "AppCoordinator"
Cohesion: 0.06
Nodes (12): AppCoordinator, MenuHandler, MainWindow, main(), find_main_window(), main_window(), CallCounter, launched() (+4 more)

### Community 222 - "DeliveryViewModel"
Cohesion: 0.19
Nodes (4): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 224 - "driver"
Cohesion: 0.17
Nodes (11): Antes e depois, Comandos, Dados reais, só para leitura, driver, Estrutura, Evidência: GIF, janelas de arquivo e antes e depois, Exemplo, GIF (+3 more)

### Community 227 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.22
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 228 - "write"
Cohesion: 0.29
Nodes (3): frame(), TestWrite, write()

### Community 232 - "_usage.py"
Cohesion: 0.24
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 233 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 234 - "compare"
Cohesion: 0.42
Nodes (3): save(), TestCompare, compare()

### Community 235 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 281 - "CallSpy"
Cohesion: 0.05
Nodes (10): SheetNotFoundError, BackendServer, CallSpy, post_auth(), TestAuthRoute, TestSheetRoute, delete_sheet(), TestBackendServerErrors (+2 more)

### Community 282 - "CacheStorage"
Cohesion: 0.09
Nodes (5): CacheStorage, TestCacheStorageCleanAll, TestCacheStorageDelete, TestCacheStorageRoot, TestCacheStorageSaveRetrieve

### Community 283 - "mask_value"
Cohesion: 0.32
Nodes (3): TestMaskValue, mask_mapping(), mask_value()

### Community 285 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 290 - "strings.py"
Cohesion: 0.08
Nodes (5): FeatureEvents, SummarySignals, ReportControllerMixin, _ReportResult, _ReportView

### Community 295 - "build_user_data"
Cohesion: 0.33
Nodes (3): build_user_data(), _hash(), normalize_zip()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2141 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **162 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SettingsScreen` connect `SettingsScreen` to `SettingsController`, `.find`, `.test_first_setup_leaves_the_app_ready`, `pytest`, `.test_open_with_certificate_and_no_sheet_shows_error_on_query`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `DriverError` (e.g. with `TestDriverPress` and `Calls`) actually correct?**
  _`DriverError` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `SecurityStorage` connect `SecurityStorage` to `_events.py`, `KeychainStorage`, `BackendSpy`, `test_real_meta.py`, `FileStorage`, `MetaRepository`, `settings/domain/test_use_case.py`, `isolation.py`, `environment`, `Path`, `DriverError`, `CacheStorage`, `AppInitUseCase`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05387205387205387 - nodes in this community are weakly interconnected._