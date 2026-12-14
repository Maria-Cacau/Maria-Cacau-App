# Graph Report - Maria-Cacau-App  (2026-12-14)

## Corpus Check
- 546 files · ~141,625 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .toml 2, .icns 1)

## Summary
- 7632 nodes · 18989 edges · 356 communities (185 shown, 171 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 2599 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f24b8b2b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/backend/_server.py
- DriverError
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- BackgroundTasks
- docs_site/__main__.py
- .log
- _Harness
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- meta_conversion/domain/use_case.py
- Enum
- SheetBuilder
- DSChart
- test_google_sheets.py
- from_response
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- open_session
- SummaryView
- test_utils.py
- maria_cacau/backend/data_source/errors/_errors.py
- UpdatesScreen
- UseCaseSpy
- SettingsView
- BackendSpy
- Driver
- HTTPResponse
- ErrorModel
- DeliveriesRepository
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
- clear-cache
- MetaRepository
- SettingsUseCase
- dataclasses
- SheetsUseCase
- bump
- MetaScreen
- call
- DriverWindow
- GoogleSheetsDataSource
- DataSourceProtocol
- KeychainStorage
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- DSDialog
- TestOrderMapper
- ProductsScreen
- Patches
- Recorder
- shared/test_mapper.py
- RecordingClient
- user_data
- source/controller.py
- test_install_use_case.py
- validate
- attributes
- UpdatesViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- build_environment
- test_driver_evidence.py
- FakeSheet
- cli.py
- bump
- list/schema.json
- API
- SheetsRepository
- Path
- QueryGate
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- Path
- SettingsScreen
- to_datetime
- RequestTracker
- .get_by_period
- DeliveryView
- UpdatesSectionView
- page.py
- conversion/test_service.py
- GoogleSheetsDataSource
- connect
- ProductRowModel
- support/updates.py
- TestBuildUserData
- parametrize
- _SheetsViewModel
- _sheets.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- FakeServer
- describe.py
- screens/meta.py
- main
- policies
- StorageIndex
- frozen_datetime
- CallSpy
- pull_request_template.md
- _summarize
- DeliveriesScreen
- main
- Maria Cacau — App
- deliveries/response/example.json
- orders/route.py
- AppInitUseCase
- start
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- screen_of
- maria_cacau/backend/utils/__init__.py
- _security.py
- pytest
- MockDataSource
- MetaConversionView
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- maria-cacau
- test_real_network.py
- unit/test_isolation.py
- test_network.py
- settings/presentation/controller.py
- item/example.json
- address
- financial
- ProductsSummaryModel
- SaveDialog
- .from_response
- customer
- delivery
- receiver
- SheetCols
- test_main.py
- customization
- item/schema.json
- list/example.json
- test_app_info.py
- meta
- Calls
- FakeResponse
- FileStorage
- Errors
- maria_cacau/backend/features/auth/route.py
- DayModel
- Backend
- refuse_output
- MetaConversionViewModel
- _discard
- pipeline
- Overlay
- test_helpers.py
- driver/test_isolation.py
- maria_cacau/app/coordinator.py
- DeliveryUseCase
- meta_conversion/domain/use_case.py
- site.js
- UpdatesController
- DriverWindow
- broken_links
- .last_check
- .keychain_unavailable
- payments/test_service.py
- test_page.py
- check.py
- StorageKey
- _frame
- recheck.yml
- BackendError
- FakeReply
- Path
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- meta/_data.py
- UsageService
- driver
- AuthUseCase
- write
- content.py
- _Response
- environment
- policies
- sent_label
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- _SheetFormCard
- wiki-sync
- test_real_meta.py
- access.py
- driver/conftest.py
- maria_cacau/features/home/sub_features/summary/data/repository.py
- TestUnitIsolationNetwork
- _HelpSection
- _SecuritySection
- test_access.py
- generator.py
- compare
- Section
- meta
- SheetNormalizer
- session_dir
- .send
- .test_number_label
- FakeClient
- test_numbers.py
- http_response
- TestPaymentsMapper
- check_real_folder
- RecordingVM
- HTTPMethod
- CacheStorage
- updates/domain/test_models.py
- Planilha de teste

## God Nodes (most connected - your core abstractions)
1. `DriverError` - 128 edges
2. `UpdatesScreen` - 105 edges
3. `BackendSpy` - 98 edges
4. `SettingsScreen` - 96 edges
5. `SecurityStorage` - 84 edges
6. `FakeServer` - 79 edges
7. `ProductsScreen` - 78 edges
8. `UpdateStatusModel` - 76 edges
9. `_Harness` - 76 edges
10. `UpdatesDataSource` - 69 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `_tracked_init()` --uses--> `StorageIndex`  [INFERRED]
  tests/support/isolation.py → maria_cacau/core/storage/_index.py
- `Estrutura` --references--> `DriverError`  [INFERRED]
  tools/driver/README.md → tools/driver/protocol.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `main()` --uses--> `MainWindow`  [INFERRED]
  tools/driver/runner.py → maria_cacau/app/window.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (356 total, 171 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "maria_cacau/backend/_server.py"
Cohesion: 0.08
Nodes (15): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error() (+7 more)

### Community 2 - "DriverError"
Cohesion: 0.04
Nodes (25): AuthSignals, DeliverySignals, MetaConversionSignals, SettingsSignals, SummarySignals, SheetsSignals, TestProtocol, TestRealRunnerStart (+17 more)

### Community 3 - "SecurityStorage"
Cohesion: 0.06
Nodes (14): resolve(), StorageLocation, SecurityStorage, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll, TestSecurityStorageDelete (+6 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (11): API, clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError, NetworkError (+3 more)

### Community 5 - "BackgroundTasks"
Cohesion: 0.05
Nodes (10): BackgroundTasks, _AlwaysBusy, _Gate, isolated_registry(), tasks(), TestBackgroundTasksAllFinished, TestBackgroundTasksExecution, TestBackgroundTasksIsFinished (+2 more)

### Community 6 - "docs_site/__main__.py"
Cohesion: 0.11
Nodes (9): clean_config(), clean_config(), _build(), _config(), main(), _wiki(), _write_page(), _write_sources() (+1 more)

### Community 7 - ".log"
Cohesion: 0.08
Nodes (5): DSComboBox, DSLabel, DeliveryController, SummaryController, SummaryView

### Community 8 - "_Harness"
Cohesion: 0.03
Nodes (22): AppChannel, AppInfo, UpdateCancelledError, UpdateError, UpdateVerificationError, UpdateOfferModel, UpdateState, UpdateStatusModel (+14 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.13
Nodes (4): conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState

### Community 13 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.07
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 17 - "from_response"
Cohesion: 0.07
Nodes (16): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, SummaryRepository, NoCachedCredentialsError, DaySummary (+8 more)

### Community 32 - "open_session"
Cohesion: 0.05
Nodes (26): FakeLaunch, FakeProcess, launch(), install(), temp_root(), TestOpenSession, TestSessionState, TestRealLifecycle (+18 more)

### Community 41 - "SummaryView"
Cohesion: 0.15
Nodes (9): _current_week(), _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_groups_layout(), _make_groups_page(), _make_order_group() (+1 more)

### Community 55 - "test_utils.py"
Cohesion: 0.10
Nodes (8): date_range(), DateFormat, normalize_date(), to_datetime(), to_ranges(), TestDateRange, TestNormalizeDate, TestToRanges

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.08
Nodes (27): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+19 more)

### Community 66 - "UpdatesScreen"
Cohesion: 0.05
Nodes (12): download_ready(), failed_twice(), TestUpdatesDownload, TestUpdatesFailures, TestUpdatesInstall, TestUpdatesOpen, TestUpdatesSettings, updates() (+4 more)

### Community 67 - "UseCaseSpy"
Cohesion: 0.09
Nodes (4): DeferredExecutor, InstallUseCaseSpy, TimerSpy, UseCaseSpy

### Community 69 - "BackendSpy"
Cohesion: 0.06
Nodes (18): AuthRepository, InvalidCertificateFileError, BackendSpy, service_account(), write_bytes(), write_json(), _nothing_saved(), _saved_credentials() (+10 more)

### Community 70 - "Driver"
Cohesion: 0.05
Nodes (14): TestRealShotInTheApp, Driver, answer(), run(), settled(), _editor(), describe(), modal_dialog() (+6 more)

### Community 71 - "HTTPResponse"
Cohesion: 0.04
Nodes (19): Como funciona, HTTPClientContract, LocalClient, clear_override(), ErrorMessages, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+11 more)

### Community 72 - "ErrorModel"
Cohesion: 0.03
Nodes (21): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+13 more)

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.08
Nodes (15): PaymentCols, ProductCols, SheetCols, SheetTabs, normalize_decimal(), _meta_order(), _paid(), _Item (+7 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/core/observability.py"
Cohesion: 0.13
Nodes (4): AppEvent, _Observability, Event, TestObservabilityFormat

### Community 77 - "clear-cache"
Cohesion: 0.05
Nodes (38): permissions, secrets, uses, with, default, description, required, type (+30 more)

### Community 78 - "MetaRepository"
Cohesion: 0.06
Nodes (20): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository, _post() (+12 more)

### Community 79 - "SettingsUseCase"
Cohesion: 0.10
Nodes (9): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsUseCase, _save_certificate(), TestSettingsUseCaseCertificate, TestSettingsUseCaseCheckLink (+1 more)

### Community 80 - "dataclasses"
Cohesion: 0.08
Nodes (8): _error(), TestErrorMessage, TestLoad, ErrorGroup, ErrorMessage, load_errors(), inline(), slug()

### Community 81 - "SheetsUseCase"
Cohesion: 0.07
Nodes (13): HTTPRequestError, _extract_sheet_id(), SheetModel, SheetsUseCase, SheetsViewModel, backend(), _in_use(), TestSheetsUseCaseBackendFailure (+5 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.17
Nodes (3): TestMetaFailures, TestMetaQuery, MetaScreen

### Community 84 - "call"
Cohesion: 0.06
Nodes (16): ConnectAuthAPI, DeliveriesAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI (+8 more)

### Community 85 - "DriverWindow"
Cohesion: 0.06
Nodes (18): driver(), replies(), Replies, send(), TestDriverClick, next_command(), TestDriverPress, TestDriverRead (+10 more)

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (7): GoogleSheetsDataSource, numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder, TestPeriodWithSpaces

### Community 88 - "KeychainStorage"
Cohesion: 0.08
Nodes (7): AppEnvironment, KeychainStorage, _set_platform_backend(), BackendDouble, TestKeychainStorage, TestKeychainStoragePlatformChoice, TestRealStorageKeychain

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.10
Nodes (6): _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.12
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 93 - "DSDialog"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogIcon, DSDialogModel, BackendServer, asset(), entity(), HTTPResponse, AuthController (+1 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.09
Nodes (12): TestOpen, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, DayGroup (+4 more)

### Community 96 - "Patches"
Cohesion: 0.06
Nodes (20): _create_client(), track_api_usage(), request(), gated(), original(), Base, Owner, TestPatches (+12 more)

### Community 97 - "Recorder"
Cohesion: 0.08
Nodes (12): Clock, clock(), durations(), nearest(), recorder(), screen(), Screen, TestRecorderErrors (+4 more)

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.14
Nodes (13): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+5 more)

### Community 99 - "RecordingClient"
Cohesion: 0.05
Nodes (20): configure(), get_client(), override(), pytest_collection_modifyitems(), json_response(), RecordingClient, Item, OrdersAPI (+12 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.18
Nodes (4): HomeController, HomeFeaturesModel, HomeView, SidebarScreen

### Community 102 - "test_install_use_case.py"
Cohesion: 0.10
Nodes (8): InstallUpdateUseCase, _download(), _fake_subprocess(), _Popen, _RepositoryStub, TestInstallUpdateUseCaseFile, TestInstallUpdateUseCaseLaunch, use_case()

### Community 103 - "validate"
Cohesion: 0.07
Nodes (15): NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), days_ago(), sheet_order() (+7 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "UpdatesViewModel"
Cohesion: 0.10
Nodes (3): FeatureEvents, UpdatesViewModel, on_progress()

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (7): DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), ErrorModel, get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "build_environment"
Cohesion: 0.12
Nodes (13): quoted(), TestRealIsolation, build_environment(), canary_path(), home_path(), prepare_directories(), _quote(), _same() (+5 more)

### Community 109 - "test_driver_evidence.py"
Cohesion: 0.10
Nodes (17): driver(), files(), make_driver(), replies(), Replies, send(), TestAnswerFileCommand, save() (+9 more)

### Community 110 - "FakeSheet"
Cohesion: 0.15
Nodes (4): FakeSheet, FakeTab, TestDifferences, TestFill

### Community 112 - "cli.py"
Cohesion: 0.10
Nodes (31): _action_text(), _body_argument(), _body_text(), _detail_text(), _directory(), _guard_path(), _headers_text(), _indent() (+23 more)

### Community 113 - "bump"
Cohesion: 0.05
Nodes (37): secrets, uses, with, default, description, options, required, type (+29 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "API"
Cohesion: 0.10
Nodes (6): API, ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, SaveAPI

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (11): SheetsRepository, seed_sheets(), _saved(), TestSheetsRepositoryActiveAtOpening, TestSheetsRepositoryBackendFailure, TestSheetsRepositoryConnect, TestSheetsRepositoryFind, TestSheetsRepositoryLink (+3 more)

### Community 117 - "Path"
Cohesion: 0.14
Nodes (8): launched(), stop(), TestOpenWithSource, TestSource, worktree(), check(), resolve(), use()

### Community 118 - "QueryGate"
Cohesion: 0.19
Nodes (5): busy_query(), installer(), Launch, QueryGate, release_source()

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.14
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "DeliveryView"
Cohesion: 0.12
Nodes (4): FeatureEvents, DeliverySummaryModel, DeliveryController, DeliveryView

### Community 124 - "Path"
Cohesion: 0.11
Nodes (8): _Process, temp_root(), TestInstallLocks, popen(), TestRealRunnerChecks, session(), install_locks(), _check_isolation()

### Community 125 - "SettingsScreen"
Cohesion: 0.05
Nodes (16): SettingsId, link(), TestCertificate, empty_app(), TestSetup, _in_use_bar(), TestSheets, write_certificate() (+8 more)

### Community 126 - "to_datetime"
Cohesion: 0.14
Nodes (4): DateFormat, to_datetime(), TestTimezone, TestToDatetime

### Community 127 - "RequestTracker"
Cohesion: 0.11
Nodes (14): RequestSignals, Collected, Dialogs, dialogs(), settler(), signals(), TestRequestTracker, TestSettler (+6 more)

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.06
Nodes (7): DSButton, DSGroupBox, DSLoadingHandler, DSDateInput, DSTextInput, DeliveryView, DSTextView

### Community 131 - "page.py"
Cohesion: 0.12
Nodes (11): Content, _dress(), _icon(), _list(), _one_line(), PageReader, _split(), Step (+3 more)

### Community 132 - "conversion/test_service.py"
Cohesion: 0.08
Nodes (12): ConversionService, meta_error_response(), SheetSpy, configured(), logged(), order(), sheet(), shop_clock() (+4 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.10
Nodes (8): GoogleSheetsDataSource, _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), _SheetsViewModel

### Community 134 - "connect"
Cohesion: 0.12
Nodes (4): connect(), CpfValidationController, CpfValidationView, SheetCreateView

### Community 135 - "ProductRowModel"
Cohesion: 0.17
Nodes (5): OrdersSummaryMapper, ProductRowModel, _payload(), TestOrdersSummaryMapper, TestProductRowModel

### Community 136 - "support/updates.py"
Cohesion: 0.04
Nodes (14): is_signed(), _matches(), frozen_now(), manifest_of(), zip_of(), signed(), server(), source() (+6 more)

### Community 137 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 139 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (5): SheetColumnNotFoundError, normalize_header(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 140 - "_sheets.py"
Cohesion: 0.10
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.20
Nodes (4): format_int(), SummaryStatsModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 142 - "FakeServer"
Cohesion: 0.04
Nodes (21): UpdatesDataSource, UpdatesRepository, ReleaseModel, UpdatesUseCase, FakeServer, release_for(), _install_zip(), TestUpdatesDataSourceClear (+13 more)

### Community 143 - "describe.py"
Cohesion: 0.09
Nodes (17): TestElement, date_text(), _describe(), visit(), _flags(), _input(), _key(), label_text() (+9 more)

### Community 144 - "screens/meta.py"
Cohesion: 0.13
Nodes (6): SidebarId, SidebarItem, SidebarItemModel, SidebarController, make_sidebar_items(), SidebarView

### Community 145 - "main"
Cohesion: 0.09
Nodes (17): install_locks(), call_in_thread(), run(), directory(), handler(), Handler, raw_line(), server() (+9 more)

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "StorageIndex"
Cohesion: 0.09
Nodes (7): StorageIndex, _to_location(), TestStorageIndexLoad, TestStorageIndexWrite, TestUnitIsolationIndexCreatedInside, TestRealStorageReads, TestRealStorageWrites

### Community 148 - "frozen_datetime"
Cohesion: 0.06
Nodes (7): build_event(), event_id_from_order_number(), event_time_from_payment_date(), frozen_datetime(), TestBuildEvent, TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.04
Nodes (23): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, BackendServer, CallSpy, DataSourceStub (+15 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "_summarize"
Cohesion: 0.08
Nodes (9): OrderModel, SummaryUseCase, SpySummaryRepository, _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport (+1 more)

### Community 152 - "DeliveriesScreen"
Cohesion: 0.17
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "main"
Cohesion: 0.09
Nodes (12): method(), Calls, calls(), detail(), entry(), TestCli, TestCliNetwork, TestRealCli (+4 more)

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "orders/route.py"
Cohesion: 0.09
Nodes (6): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService

### Community 157 - "AppInitUseCase"
Cohesion: 0.09
Nodes (9): AppInitUseCase, install_backend(), seed_certificate(), backend(), backend(), TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening, backend() (+1 more)

### Community 158 - "start"
Cohesion: 0.10
Nodes (8): FakeBus, FakeWindow, start(), Start, TestRunnerFileWindows, TestRunnerOutputGuard, TestRunnerSource, refuse()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.04
Nodes (8): _product(), _row(), TestOrderMapperDelivery, TestOrderMapperFinancial, TestOrderMapperOptionalFields, TestOrderMapperPayments, TestOrderMapperProducts, TestOrderMapperProductsNote

### Community 161 - "reports.py"
Cohesion: 0.09
Nodes (11): Services, SummaryRepository, failing(), json_response(), MockHTTPClient, raw_response(), RequestSignals, signals() (+3 more)

### Community 163 - "screen_of"
Cohesion: 0.08
Nodes (7): MetaConversionUseCase, screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 164 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.06
Nodes (12): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents(), TestNormalizeZip (+4 more)

### Community 166 - "pytest"
Cohesion: 0.04
Nodes (28): DeliveriesId, MetaId, ProductsId, ProductsTab, StatusBarId, UpdatesId, UpdatesInstallingDialog, UpdatesWaitingDialog (+20 more)

### Community 167 - "MockDataSource"
Cohesion: 0.09
Nodes (9): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber (+1 more)

### Community 168 - "MetaConversionView"
Cohesion: 0.10
Nodes (5): FeatureEvents, ConversionNoticeModel, ConversionScreenModel, MetaConversionController, MetaConversionView

### Community 170 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.09
Nodes (16): format_brl(), DeliveriesMapper, CarrierRowModel, DeliveriesSummary, DeliveryCount, PendentRowModel, PendentTableRowModel, _carrier_rows() (+8 more)

### Community 178 - "test_real_network.py"
Cohesion: 0.09
Nodes (7): prepared(), sent(), transport(), TestRealNetworkInstalled, TestRealNetworkRules, check(), NetworkRefusedError

### Community 179 - "unit/test_isolation.py"
Cohesion: 0.04
Nodes (32): AppSession, fail_next_connect(), fail_next_read(), reset_faults(), MemoryKeyring, fail_next_meta_post(), fake_meta_post(), _FakeResponse (+24 more)

### Community 183 - "test_network.py"
Cohesion: 0.12
Nodes (10): GatedClient, commands(), hit(), replies(), Replies, TestCall, execute(), TestFlaskRouteExists (+2 more)

### Community 184 - "settings/presentation/controller.py"
Cohesion: 0.11
Nodes (5): FeatureEvents, SettingsScreenModel, SettingsController, SettingsViewModel, FeatureEvents

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 188 - "ProductsSummaryModel"
Cohesion: 0.15
Nodes (4): FeatureEvents, ProductsSummaryModel, SummaryController, SummaryViewModel

### Community 189 - "SaveDialog"
Cohesion: 0.07
Nodes (8): save_text_file(), TestDeliveriesReport, TestProductsReport, SaveDialog, TestSaveTextFile, _Setup, TestReportControllerMixinCopy, TestReportControllerMixinSave

### Community 190 - ".from_response"
Cohesion: 0.15
Nodes (3): ErrorMapper, failure(), TestErrorMapperFromResponse

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 194 - "SheetCols"
Cohesion: 0.11
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 196 - "test_main.py"
Cohesion: 0.12
Nodes (8): sheet_ids(), main(), _run(), sheets(), TestCertificate, TestEnvironment, TestFillAndCheck, TestTable

### Community 197 - "customization"
Cohesion: 0.40
Nodes (5): customization, box_art, box_name, label_name, label_theme

### Community 198 - "item/schema.json"
Cohesion: 0.40
Nodes (4): description, $ref, $schema, title

### Community 199 - "list/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 200 - "test_app_info.py"
Cohesion: 0.05
Nodes (17): _read_app_info(), _raw(), TestReadAppInfo, _use_file(), asset(), TestMaskRaw, TestMaskValue, TestSecretNames (+9 more)

### Community 201 - "meta"
Cohesion: 0.67
Nodes (3): meta, sent_at, status

### Community 202 - "Calls"
Cohesion: 0.14
Nodes (7): Calls, calls(), frames(), TestAnswerFileCommand, TestClipboardAndCompare, TestRecordCommand, TestRecordInRealMode

### Community 203 - "FakeResponse"
Cohesion: 0.08
Nodes (6): FakeResponse, _manifest(), TestUpdatesDataSourceFetchManifest, TestUpdatesDataSourceReadMetadata, _manifest(), TestUpdatesRepositoryFetchLatest

### Community 204 - "FileStorage"
Cohesion: 0.11
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 205 - "Errors"
Cohesion: 0.12
Nodes (8): load(), build(), TestLoadNews, Errors, load_news(), Novelty, Version, _version()

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.10
Nodes (7): connect(), disconnect(), AuthService, put_conversion(), remove_sheet(), select_sheet(), SheetService

### Community 207 - "DayModel"
Cohesion: 0.18
Nodes (5): DayModel, _build_report(), _products_lines(), _to_sorted_counts(), TestDayModel

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "refuse_output"
Cohesion: 0.18
Nodes (6): real_dir(), TestOutputGuardOutside, TestOutputGuardRealFolder, TestOutputGuardRepository, enclosing_repository(), refuse_output()

### Community 212 - "_discard"
Cohesion: 0.10
Nodes (6): _discard(), _resolve_data_dir(), _resolve_environment(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 213 - "pipeline"
Cohesion: 0.11
Nodes (17): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+9 more)

### Community 214 - "Overlay"
Cohesion: 0.08
Nodes (8): snapshot(), base(), TestOverlay, installed(), _check(), Overlay, install(), _no_keychain()

### Community 222 - "test_helpers.py"
Cohesion: 0.06
Nodes (11): _decimal(), format_datetime(), format_relative_datetime(), format_size_progress(), machine_zone(), TestFormatBrl, TestFormatDatetime, TestFormatInt (+3 more)

### Community 223 - "driver/test_isolation.py"
Cohesion: 0.12
Nodes (5): session_dir(), TestIsolationEnvironment, TestIsolationSandbox, TestIsolationViolations, sandbox_active()

### Community 224 - "maria_cacau/app/coordinator.py"
Cohesion: 0.06
Nodes (11): AppCoordinator, MainWindow, main(), find_main_window(), main_window(), CallCounter, launched(), run() (+3 more)

### Community 227 - "DeliveryUseCase"
Cohesion: 0.17
Nodes (10): DeliveryModel, DeliveryStatsModel, _build_report(), DeliveryUseCase, DeliveryViewModel, Arquitetura, Delivery, Fluxo de erro (+2 more)

### Community 228 - "meta_conversion/domain/use_case.py"
Cohesion: 0.15
Nodes (14): ConversionOrderModel, ConversionRowModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row(), _data_rows() (+6 more)

### Community 229 - "site.js"
Cohesion: 0.16
Nodes (20): element(), filter, filterErrors(), findPages(), header, IGNORED, mark(), matches() (+12 more)

### Community 230 - "UpdatesController"
Cohesion: 0.06
Nodes (5): UpdatesController, UpdatesFooterView, _warning_palette(), UpdatesHandler, fitted_width()

### Community 231 - "DriverWindow"
Cohesion: 0.07
Nodes (15): DriverWindow, _lines(), TestDescribe, window(), TestLocate, window(), dialog_title(), find() (+7 more)

### Community 232 - "broken_links"
Cohesion: 0.12
Nodes (6): folders(), TestBrokenLinks, TestUnfinished, broken_links(), _Links, unfinished()

### Community 235 - "payments/test_service.py"
Cohesion: 0.08
Nodes (7): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 237 - "test_page.py"
Cohesion: 0.16
Nodes (6): read(), build(), TestBlocks, TestErrors, TestLook, TestSections

### Community 281 - "check.py"
Cohesion: 0.12
Nodes (11): app(), _errors(), _site(), TestGoneCodes, TestMissingHelp, _codes(), gone_codes(), missing_help() (+3 more)

### Community 282 - "StorageKey"
Cohesion: 0.12
Nodes (7): StorageKey, _fresh_security(), TestStorageKeyLegacyCache, TestStorageKeyLegacySecurity, TestStorageKeyNames, _write_credential_file(), _write_index()

### Community 284 - "recheck.yml"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, contents (+6 more)

### Community 285 - "BackendError"
Cohesion: 0.17
Nodes (8): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, BackendError, generic_mapper(), translate()

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 288 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.05
Nodes (16): CpfValidationResult, DeliveriesSummary, DeliveryModel, DeliveryViewData, PendentOrder, CpfValidationSignals, DeliverySignals, SummarySignals (+8 more)

### Community 289 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (4): DeliveriesAPI, PaymentsPendentAPI, PaymentsMapper, OrdersRepository

### Community 290 - "meta/_data.py"
Cohesion: 0.18
Nodes (4): payment_label(), today(), TestMetaData, DataField

### Community 292 - "driver"
Cohesion: 0.17
Nodes (11): Antes e depois, Comandos, Dados reais, só para leitura, driver, Estrutura, Evidência: GIF, janelas de arquivo e antes e depois, Exemplo, GIF (+3 more)

### Community 293 - "AuthUseCase"
Cohesion: 0.12
Nodes (3): _EventBus, AuthUseCase, AuthViewModel

### Community 294 - "write"
Cohesion: 0.29
Nodes (3): frame(), TestWrite, write()

### Community 295 - "content.py"
Cohesion: 0.15
Nodes (5): site(), TestLoad, load(), picture(), Picture

### Community 297 - "environment"
Cohesion: 0.16
Nodes (6): TestDataMode, TestDataModeSelection, environment(), real_data_dir(), real_dir_of(), violations()

### Community 298 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 300 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 302 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 304 - "test_real_meta.py"
Cohesion: 0.18
Nodes (6): TestRealMeta, token_reads(), MetaSendRefusedError, RealModeRefusedError, install(), _refuse()

### Community 305 - "access.py"
Cohesion: 0.17
Nodes (6): connect(), credentials(), _from_keychain(), open_sheet(), SheetAccessError, _write_certificate()

### Community 307 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.15
Nodes (6): OrdersSummaryAPI, Arquitetura, Fluxo de erro, Fluxo principal, Responsabilidade das classes, Summary

### Community 329 - "test_access.py"
Cohesion: 0.21
Nodes (4): empty_keychain(), encoded(), TestConnect, TestCredentials

### Community 330 - "generator.py"
Cohesion: 0.25
Nodes (3): differences(), fill(), _tab()

### Community 331 - "compare"
Cohesion: 0.42
Nodes (3): save(), TestCompare, compare()

### Community 341 - "http_response"
Cohesion: 0.12
Nodes (8): ClientStub, http_response(), signals(), TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder, TestMetaConversionRepositoryProgress, TestMetaConversionRepositorySend, use_client()

### Community 348 - "HTTPMethod"
Cohesion: 0.12
Nodes (4): HTTPMethod, ConnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 351 - "CacheStorage"
Cohesion: 0.07
Nodes (12): CacheStorage, DisconnectAuthAPI, clear_meta_credentials(), seed_meta_credentials(), seed_storage(), open_app_with(), reopen_app(), restore_standard_state() (+4 more)

### Community 355 - "updates/domain/test_models.py"
Cohesion: 0.06
Nodes (8): _parse_release(), parse_version(), TestParseVersion, TestReleaseIsNewerThan, TestUpdateStateFailureText, TestUpdateStatusFailed, TestUpdateStatusFooterVisible, TestUpdateStatusPercent

### Community 359 - "Planilha de teste"
Cohesion: 0.40
Nodes (4): Conta e chave, Criar outra planilha, Planilha de teste, Refazer a conta de teste

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2694 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **171 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `UpdatesScreen` connect `UpdatesScreen` to `UpdatesSectionView`, `.__init__`, `pytest`, `_Harness`, `UpdatesViewModel`, `screens/meta.py`, `SettingsScreen`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `DriverError` (e.g. with `TestDriverPress` and `Calls`) actually correct?**
  _`DriverError` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `UpdateStatusModel` connect `_Harness` to `UpdatesSectionView`, `updates/domain/test_models.py`, `UpdatesScreen`, `UpdatesController`, `test_install_use_case.py`, `UpdatesViewModel`, `FakeServer`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `UpdatesScreen` (e.g. with `download_ready()` and `failed_twice()`) actually correct?**
  _`UpdatesScreen` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `maria_cacau/backend/_server.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07641196013289037 - nodes in this community are weakly interconnected._