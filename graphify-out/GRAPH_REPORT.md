# Graph Report - Maria-Cacau-App  (2026-12-14)

## Corpus Check
- 515 files · ~131,170 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 7250 nodes · 18101 edges · 344 communities (171 shown, 173 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 2536 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bcd9da22`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- DriverError
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- BackgroundTasks
- maria_cacau/core/network/__init__.py
- .log
- _Harness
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
- driver/session.py
- SummaryView
- test_utils.py
- maria_cacau/backend/data_source/errors/_errors.py
- ReleaseSource
- DayModel
- SettingsController
- BackendSpy
- Driver
- test_response.py
- maria_cacau/core/error/__init__.py
- DeliveriesSummary
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/app/coordinator.py
- clear-cache
- MetaRepository
- settings/domain/test_use_case.py
- Traffic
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
- FakeServer
- http_response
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
- driver/isolation.py
- driver
- Delivery
- cli.py
- bump
- list/schema.json
- API
- SheetsRepository
- HTTPResponse
- tests/conftest.py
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
- find
- conversion/test_service.py
- GoogleSheetsDataSource
- CpfValidationView
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- updates/data/repository.py
- from_response
- parametrize
- updates/domain/events.py
- _sheets.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- AuthController
- describe.py
- PaymentsRepository
- main
- policies
- StorageIndex
- frozen_datetime
- CallSpy
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- main
- Maria Cacau — App
- deliveries/response/example.json
- OrderNotFoundError
- AppInitUseCase
- start
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- meta_conversion/domain/models.py
- maria_cacau/backend/utils/__init__.py
- StorageLocation
- pytest
- MockDataSource
- MetaConversionView
- reports.py
- maria-cacau
- test_real_network.py
- support/isolation.py
- test_network.py
- .test_first_setup_leaves_the_app_ready
- item/example.json
- address
- financial
- Path
- SaveDialog
- OrderModel
- customer
- delivery
- receiver
- TestBuildUserData
- .click
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- masking.py
- meta
- FileAnswers
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- FileStorage
- .from_response
- maria_cacau/backend/features/auth/route.py
- ErrorModel
- Backend
- refuse_output
- pyqt6_qtwidgets
- _discard
- pipeline
- TestUnitIsolationNetwork
- test_helpers.py
- UpdatesRepository
- AppCoordinator
- SheetNormalizer
- .all_finished
- delivery/data/test_mapper.py
- .sheets
- UpdatesFooterView
- TestDescribe
- _read_app_info
- .last_check
- TestSecurityStorageIndexedKeychainUnavailable
- normalize_decimal
- test_coordinator.py
- UsageService
- CacheStorage
- _frame
- recheck.yml
- BackendError
- FakeReply
- .save
- .test_labels
- DeliveryViewModel
- ProductsSummaryModel
- _SheetFormCard
- driver
- AppEnvironment
- test_compare.py
- install
- _Response
- Browser
- policies
- AuthViewModel
- ReportControllerMixin
- _meta.py
- open_session
- test_real_meta.py
- install_locks
- Summary
- .test_every_test_starts_clean
- _HelpSection
- _SecuritySection
- WindowSpy
- .test_open_with_certificate_and_no_sheet_shows_error_on_query
- Entry
- TestDeliveriesReport
- meta
- updates/conftest.py
- is_secret_name
- .saving
- Rule
- maria_cacau/features/home/sub_features/summary/domain/events.py
- maria_cacau/features/home/sub_features/summary/domain/signals.py
- signals
- TestTimezone
- Item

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

## Communities (344 total, 173 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.06
Nodes (15): CpfValidationResult, DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, CpfValidationSignals, DeliverySignals (+7 more)

### Community 2 - "DriverError"
Cohesion: 0.06
Nodes (18): TestClipboardCommand, TestProtocol, TestRealRunnerStart, TestClient, dialog_title(), modal_dialog(), flask_route_exists(), _method() (+10 more)

### Community 3 - "SecurityStorage"
Cohesion: 0.08
Nodes (7): SecurityStorage, TestSecurityStorageDelete, TestSecurityStorageSave, _nested_storage(), TestRealStorageMetaToken, TestRealStorageReads, TestRealStorageWrites

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.05
Nodes (14): BackendServer, API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError (+6 more)

### Community 5 - "BackgroundTasks"
Cohesion: 0.08
Nodes (7): BackgroundTasks, _AlwaysBusy, _Gate, isolated_registry(), tasks(), TestBackgroundTasksExecution, TestBackgroundTasksIsFinished

### Community 6 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.05
Nodes (13): clear_override(), configure(), get_client(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+5 more)

### Community 7 - ".log"
Cohesion: 0.07
Nodes (8): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSLabel, DeliveryController, SummaryController, SummaryView

### Community 8 - "_Harness"
Cohesion: 0.02
Nodes (24): UpdateState, UpdateStatusModel, UpdatesSignals, BusyTasks, DeferredExecutor, InstallUseCaseSpy, TimerSpy, UseCaseSpy (+16 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.07
Nodes (19): ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row() (+11 more)

### Community 13 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.07
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.07
Nodes (17): ApiUsage, current_api_usage(), start_api_usage(), track_api_usage(), request(), BackendError, generic_mapper(), translate() (+9 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "driver/session.py"
Cohesion: 0.07
Nodes (19): temp_root(), TestSession, close_session(), is_real(), _log_tail(), state(), _terminate(), _wait_exit() (+11 more)

### Community 41 - "SummaryView"
Cohesion: 0.18
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "test_utils.py"
Cohesion: 0.13
Nodes (4): to_ranges(), TestDateRange, TestNormalizeDate, TestToRanges

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.04
Nodes (35): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError (+27 more)

### Community 66 - "ReleaseSource"
Cohesion: 0.05
Nodes (11): download_ready(), failed_twice(), TestUpdatesDownload, TestUpdatesFailures, TestUpdatesInstall, TestUpdatesOpen, TestUpdatesSettings, updates() (+3 more)

### Community 67 - "DayModel"
Cohesion: 0.22
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 68 - "SettingsController"
Cohesion: 0.09
Nodes (3): FeatureEvents, SettingsController, SettingsView

### Community 69 - "BackendSpy"
Cohesion: 0.05
Nodes (26): DisconnectAuthAPI, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, AuthUseCase, BackendSpy, install_backend() (+18 more)

### Community 70 - "Driver"
Cohesion: 0.07
Nodes (9): TestRealShotInTheApp, Driver, answer(), run(), settled(), _editor(), require_enabled(), scope() (+1 more)

### Community 72 - "maria_cacau/core/error/__init__.py"
Cohesion: 0.12
Nodes (7): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok(), TestHttpError, TestUnexpectedError

### Community 73 - "DeliveriesSummary"
Cohesion: 0.07
Nodes (11): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesRepository, _service() (+3 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.10
Nodes (12): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsMapper, _meta_order(), _paid(), _Item (+4 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/app/coordinator.py"
Cohesion: 0.06
Nodes (8): _EventBus, AppEvent, _Observability, FeatureEvents, MetaConversionSignals, Event, TestObservabilityFormat, viewmodel()

### Community 77 - "clear-cache"
Cohesion: 0.07
Nodes (28): secrets, uses, with, default, description, required, type, clear-cache (+20 more)

### Community 78 - "MetaRepository"
Cohesion: 0.06
Nodes (15): _Credentials, MetaRepository, graph_error(), GraphResponse, PostSpy, configure(), post(), TestMetaRepositoryCredentials (+7 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.07
Nodes (13): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel (+5 more)

### Community 81 - "SheetsUseCase"
Cohesion: 0.06
Nodes (13): unexpected_error(), _extract_sheet_id(), SheetModel, SheetsUseCase, SheetsViewModel, backend(), _in_use(), TestSheetsUseCaseBackendFailure (+5 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.09
Nodes (10): meta_error_response(), payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend (+2 more)

### Community 84 - "call"
Cohesion: 0.08
Nodes (11): ConnectAuthAPI, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI, AuthRepository, _extract_sheet_id(), SheetsRepository, AppInitUseCase (+3 more)

### Community 85 - "DriverWindow"
Cohesion: 0.09
Nodes (19): DriverWindow, driver(), replies(), Replies, send(), TestDriverClick, next_command(), TestDriverPress (+11 more)

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.07
Nodes (12): _create_client(), GoogleSheetsDataSource, ClientFactorySpies, no_prewarm(), numbers(), source(), spies(), TestCreateClient (+4 more)

### Community 88 - "KeychainStorage"
Cohesion: 0.10
Nodes (5): KeychainStorage, _set_platform_backend(), TestKeychainStorage, TestKeychainStoragePlatformChoice, TestRealStorageKeychain

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.10
Nodes (12): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, PaymentCols, ProductCols, SheetCols (+4 more)

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.10
Nodes (6): _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 93 - "FakeServer"
Cohesion: 0.04
Nodes (22): UpdatesDataSource, UpdatesUseCase, fake_app_info(), FakeServer, frozen_now(), manifest_of(), release_for(), _install_zip() (+14 more)

### Community 94 - "http_response"
Cohesion: 0.07
Nodes (11): OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder (+3 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.13
Nodes (3): _offline(), TestProductsQuery, TestProductsSum

### Community 96 - "Patches"
Cohesion: 0.11
Nodes (7): patches(), real_dir(), TestPatches, FakeClient, installed(), TestRealSheets, Patches

### Community 97 - "Recorder"
Cohesion: 0.08
Nodes (12): Clock, clock(), durations(), nearest(), recorder(), screen(), Screen, TestRecorderErrors (+4 more)

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.13
Nodes (13): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+5 more)

### Community 99 - "RecordingClient"
Cohesion: 0.07
Nodes (16): FailingClient, json_response(), RecordingClient, OrdersAPI, TestAPIRequest, TestAPIResponse, TestLocalClient, TestLocalClientLog (+8 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.08
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items(), SidebarView (+1 more)

### Community 102 - "test_install_use_case.py"
Cohesion: 0.10
Nodes (9): InstallUpdateUseCase, zip_of(), _download(), _fake_subprocess(), _Popen, _RepositoryStub, TestInstallUpdateUseCaseFile, TestInstallUpdateUseCaseLaunch (+1 more)

### Community 103 - "validate"
Cohesion: 0.06
Nodes (23): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+15 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.08
Nodes (9): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), ErrorModel (+1 more)

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "driver/isolation.py"
Cohesion: 0.07
Nodes (21): session_dir(), TestIsolationEnvironment, TestIsolationSandbox, TestIsolationViolations, quoted(), TestRealIsolation, build_environment(), canary_path() (+13 more)

### Community 109 - "driver"
Cohesion: 0.20
Nodes (9): driver(), make_driver(), replies(), Replies, send(), TestAnswerFileCommand, refuse(), TestRecordCommand (+1 more)

### Community 110 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 112 - "cli.py"
Cohesion: 0.07
Nodes (34): _action_text(), _body_argument(), _body_text(), _detail_text(), _directory(), _guard_path(), _headers_text(), _indent() (+26 more)

### Community 113 - "bump"
Cohesion: 0.05
Nodes (37): secrets, uses, with, default, description, options, required, type (+29 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "API"
Cohesion: 0.07
Nodes (8): API, HTTPMethod, ConnectAuthAPI, ConversionAPI, OrderAPI, RemoveSheetAPI, SelectSheetAPI, SaveAPI

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (12): SheetsRepository, seed_sheets(), backend(), _saved(), TestSheetsRepositoryActiveAtOpening, TestSheetsRepositoryBackendFailure, TestSheetsRepositoryConnect, TestSheetsRepositoryFind (+4 more)

### Community 117 - "HTTPResponse"
Cohesion: 0.08
Nodes (8): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse, ClockStub

### Community 118 - "tests/conftest.py"
Cohesion: 0.04
Nodes (24): MainWindow, pytest_collection_modifyitems(), find_main_window(), main_window(), open_app_with(), reopen_app(), restore_standard_state(), dialog_guard() (+16 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "Path"
Cohesion: 0.04
Nodes (18): TestDataMode, _Process, temp_root(), TestDataModeSelection, TestRealFolder, TestRealLifecycle, popen(), TestRealRunnerChecks (+10 more)

### Community 126 - "to_datetime"
Cohesion: 0.21
Nodes (3): DateFormat, to_datetime(), TestToDatetime

### Community 127 - "RequestTracker"
Cohesion: 0.11
Nodes (15): RequestSignals, declare(), ShownDialog, Collected, Dialogs, dialogs(), settler(), signals() (+7 more)

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.07
Nodes (6): connect(), DSButton, DSGroupBox, DSLoadingHandler, DeliveryView, DSTextView

### Community 131 - "find"
Cohesion: 0.26
Nodes (3): TestLocate, find(), _visible()

### Community 132 - "conversion/test_service.py"
Cohesion: 0.05
Nodes (16): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, ConversionService, SheetSpy, sheet(), TestConversionRepositoryGetByNumber (+8 more)

### Community 134 - "CpfValidationView"
Cohesion: 0.09
Nodes (5): DSDateInput, DSTextInput, CpfValidationController, CpfValidationView, SheetCreateView

### Community 135 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.17
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 136 - "updates/data/repository.py"
Cohesion: 0.09
Nodes (5): is_signed(), _matches(), _release_key(), TestIsSigned, TestPublicKeys

### Community 137 - "from_response"
Cohesion: 0.07
Nodes (17): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper (+9 more)

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 140 - "_sheets.py"
Cohesion: 0.10
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.17
Nodes (4): format_int(), SummaryStatsModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 143 - "describe.py"
Cohesion: 0.07
Nodes (21): TestElement, date_text(), describe(), _describe(), visit(), _flags(), _input(), _key() (+13 more)

### Community 145 - "main"
Cohesion: 0.09
Nodes (17): TestSessionState, call_in_thread(), run(), directory(), handler(), Handler, raw_line(), server() (+9 more)

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "StorageIndex"
Cohesion: 0.11
Nodes (5): StorageIndex, _to_location(), TestStorageIndexLoad, TestStorageIndexWrite, TestUnitIsolationIndexCreatedInside

### Community 148 - "frozen_datetime"
Cohesion: 0.07
Nodes (6): build_event(), event_id_from_order_number(), event_time_from_payment_date(), TestBuildEvent, TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.04
Nodes (15): CredentialsFormatError, BackendServer, CallSpy, DataSourceStub, post_auth(), TestAuthRoute, get(), ready_data_source() (+7 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.10
Nodes (6): _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport, TestSummaryUseCaseStats

### Community 152 - "DeliveriesScreen"
Cohesion: 0.18
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "main"
Cohesion: 0.06
Nodes (18): method(), Calls, calls(), detail(), entry(), TestCli, TestCliNetwork, Calls (+10 more)

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "OrderNotFoundError"
Cohesion: 0.11
Nodes (5): OrdersRepository, get_order(), get_orders(), OrdersMapper, OrdersService

### Community 157 - "AppInitUseCase"
Cohesion: 0.11
Nodes (3): AppInitUseCase, TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening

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
Cohesion: 0.08
Nodes (14): override(), Services, DeliveriesAPI, PaymentsPendentAPI, OrdersRepository, failing(), json_response(), MockHTTPClient (+6 more)

### Community 163 - "meta_conversion/domain/models.py"
Cohesion: 0.06
Nodes (9): MetaConversionUseCase, MetaConversionViewModel, frozen_datetime(), screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows, TestMetaConversionUseCaseSend (+1 more)

### Community 164 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.06
Nodes (12): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents(), TestNormalizeZip (+4 more)

### Community 165 - "StorageLocation"
Cohesion: 0.10
Nodes (8): resolve(), StorageLocation, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll, TestSecurityStorageRetrieve, _where()

### Community 166 - "pytest"
Cohesion: 0.04
Nodes (20): AppChannel, AppInfo, ProductsId, ProductsTab, UpdatesId, UpdatesInstallingDialog, UpdatesWaitingDialog, asset() (+12 more)

### Community 167 - "MockDataSource"
Cohesion: 0.09
Nodes (9): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber (+1 more)

### Community 168 - "MetaConversionView"
Cohesion: 0.13
Nodes (3): ConversionNoticeModel, MetaConversionController, MetaConversionView

### Community 170 - "reports.py"
Cohesion: 0.12
Nodes (10): format_brl(), CarrierRowModel, PendentTableRowModel, _carrier_rows(), _table_row(), _pendent(), _run(), _summary() (+2 more)

### Community 178 - "test_real_network.py"
Cohesion: 0.09
Nodes (9): prepared(), sent(), transport(), TestRealNetworkInstalled, TestRealNetworkRules, check(), install(), send() (+1 more)

### Community 179 - "support/isolation.py"
Cohesion: 0.07
Nodes (21): AppSession, fail_next_connect(), fail_next_read(), reset_faults(), fail_next_meta_post(), reset_meta_post(), connect_fault(), meta_events() (+13 more)

### Community 183 - "test_network.py"
Cohesion: 0.11
Nodes (10): GatedClient, commands(), hit(), replies(), Replies, TestCall, execute(), TestFlaskRouteExists (+2 more)

### Community 184 - ".test_first_setup_leaves_the_app_ready"
Cohesion: 0.13
Nodes (6): TestCertificate, TestSetup, write_certificate(), write_invalid_certificate(), Certificate, OpenDialog

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 188 - "Path"
Cohesion: 0.12
Nodes (9): launched(), stop(), TestOpenWithSource, TestSource, worktree(), check(), missing(), resolve() (+1 more)

### Community 189 - "SaveDialog"
Cohesion: 0.14
Nodes (4): TestProductsReport, SaveDialog, TestSaveTextFile, TestReportControllerMixinSave

### Community 190 - "OrderModel"
Cohesion: 0.14
Nodes (8): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, SpySummaryRepository, _payload(), TestOrdersSummaryMapper

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 194 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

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

### Community 200 - "masking.py"
Cohesion: 0.13
Nodes (8): TestMaskRaw, TestMaskValue, TestWholeBody, hides_whole_body(), mask_body(), mask_mapping(), mask_raw(), mask_value()

### Community 201 - "meta"
Cohesion: 0.67
Nodes (3): meta, sent_at, status

### Community 202 - "FileAnswers"
Cohesion: 0.15
Nodes (8): gated(), files(), answers(), original(), TestFileAnswers, Answered, FileAnswers, answer()

### Community 203 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.21
Nodes (6): DeliveryModel, DeliveryStatsModel, _build_report(), DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 204 - "FileStorage"
Cohesion: 0.06
Nodes (9): FileStorage, snapshot(), TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve, base(), TestOverlay, _check() (+1 more)

### Community 205 - ".from_response"
Cohesion: 0.15
Nodes (4): http_error(), ErrorMapper, failure(), TestErrorMapperFromResponse

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.08
Nodes (7): connect(), disconnect(), AuthService, put_conversion(), remove_sheet(), select_sheet(), SheetService

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "refuse_output"
Cohesion: 0.17
Nodes (6): real_dir(), TestOutputGuardOutside, TestOutputGuardRealFolder, TestOutputGuardRepository, enclosing_repository(), refuse_output()

### Community 210 - "pyqt6_qtwidgets"
Cohesion: 0.07
Nodes (11): DeliveriesId, MetaId, SidebarId, StatusBarId, AuthSignals, SettingsSignals, SidebarItem, FeatureEvents (+3 more)

### Community 212 - "_discard"
Cohesion: 0.16
Nodes (4): _discard(), _resolve_data_dir(), TestEnvironmentDataDir, TestEnvironmentDiscard

### Community 213 - "pipeline"
Cohesion: 0.11
Nodes (17): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+9 more)

### Community 222 - "test_helpers.py"
Cohesion: 0.05
Nodes (12): _decimal(), format_datetime(), format_relative_datetime(), format_size_progress(), save_text_file(), machine_zone(), TestFormatBrl, TestFormatDatetime (+4 more)

### Community 223 - "UpdatesRepository"
Cohesion: 0.04
Nodes (20): _parse_release(), UpdatesRepository, UpdateCancelledError, UpdateError, UpdateVerificationError, parse_version(), ReleaseModel, FakeResponse (+12 more)

### Community 228 - "delivery/data/test_mapper.py"
Cohesion: 0.16
Nodes (9): DeliveriesMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentRowModel, SpyDeliveryRepository, _order(), TestDeliveriesMapper (+1 more)

### Community 229 - ".sheets"
Cohesion: 0.36
Nodes (4): link(), _in_use_bar(), TestSheets, SheetRow

### Community 230 - "UpdatesFooterView"
Cohesion: 0.09
Nodes (4): UpdateOfferModel, UpdatesController, UpdatesFooterView, _warning_palette()

### Community 231 - "TestDescribe"
Cohesion: 0.19
Nodes (3): _lines(), TestDescribe, name_dialog()

### Community 232 - "_read_app_info"
Cohesion: 0.28
Nodes (4): _read_app_info(), _raw(), TestReadAppInfo, _use_file()

### Community 234 - "TestSecurityStorageIndexedKeychainUnavailable"
Cohesion: 0.16
Nodes (3): TestSecurityStorageIndexedKeychainUnavailable, TestSecurityStorageWithoutKeychain, fail()

### Community 235 - "normalize_decimal"
Cohesion: 0.10
Nodes (5): PaymentsRepository, get_payments_pendent(), PaymentsService, normalize_decimal(), TestNormalizeDecimal

### Community 237 - "test_coordinator.py"
Cohesion: 0.19
Nodes (3): CallCounter, launched(), TestAppCoordinatorLaunch

### Community 282 - "CacheStorage"
Cohesion: 0.04
Nodes (20): CacheStorage, StorageEvent, StorageHandler, StorageKey, MemoryKeyring, clear_meta_credentials(), seed_meta_credentials(), seed_storage() (+12 more)

### Community 284 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 285 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 286 - "FakeReply"
Cohesion: 0.10
Nodes (7): check_connection(), FakeReply, FakeSession, list_orders(), RecordingVM, TestSheetOpeningFailures, use_sheet()

### Community 289 - "DeliveryViewModel"
Cohesion: 0.21
Nodes (3): DeliveryModel, DeliveryUseCase, DeliveryViewModel

### Community 290 - "ProductsSummaryModel"
Cohesion: 0.13
Nodes (8): ProductsSummaryModel, _build_report(), _products_lines(), SummaryUseCase, _to_sorted_counts(), SummaryController, SummaryViewModel, Responsabilidade das classes

### Community 292 - "driver"
Cohesion: 0.17
Nodes (11): Antes e depois, Comandos, Dados reais, só para leitura, driver, Estrutura, Evidência: GIF, janelas de arquivo e antes e depois, Exemplo, GIF (+3 more)

### Community 293 - "AppEnvironment"
Cohesion: 0.24
Nodes (3): AppEnvironment, _resolve_environment(), TestEnvironmentResolve

### Community 294 - "test_compare.py"
Cohesion: 0.11
Nodes (7): save(), TestCompare, frame(), TestWrite, compare(), _open(), write()

### Community 295 - "install"
Cohesion: 0.12
Nodes (3): installed(), install(), _no_keychain()

### Community 298 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 300 - "ReportControllerMixin"
Cohesion: 0.20
Nodes (3): ReportControllerMixin, _ReportResult, _ReportView

### Community 301 - "_meta.py"
Cohesion: 0.25
Nodes (3): fake_meta_post(), _FakeResponse, received_meta_events()

### Community 302 - "open_session"
Cohesion: 0.13
Nodes (7): FakeLaunch, FakeProcess, launch(), install(), temp_root(), TestOpenSession, open_session()

### Community 304 - "test_real_meta.py"
Cohesion: 0.15
Nodes (10): TestRealMeta, token_reads(), MetaSendRefusedError, RealModeRefusedError, SheetWriteRefusedError, install(), _refuse(), install() (+2 more)

### Community 306 - "install_locks"
Cohesion: 0.17
Nodes (4): Base, Owner, TestInstallLocks, install_locks()

### Community 307 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 308 - ".test_every_test_starts_clean"
Cohesion: 0.18
Nodes (3): _module_storage(), TestUnitIsolationFixture, TestUnitIsolationKeychain

### Community 329 - "WindowSpy"
Cohesion: 0.22
Nodes (3): run(), TimerSpy, WindowSpy

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2546 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **173 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `UpdateStatusModel` connect `_Harness` to `UpdatesSectionView`, `ReleaseSource`, `UpdatesFooterView`, `pytest`, `UpdatesViewModel`, `pyqt6_qtwidgets`, `FakeServer`, `UpdatesRepository`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `DriverError` (e.g. with `TestDriverPress` and `Calls`) actually correct?**
  _`DriverError` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `ErrorModel` connect `ErrorModel` to `reports.py`, `ProductsSummaryModel`, `meta_conversion/domain/models.py`, `shared/test_report.py`, `BackendSpy`, `pytest`, `maria_cacau/core/network/__init__.py`, `maria_cacau/core/error/__init__.py`, `MetaConversionView`, `AuthViewModel`, `maria_cacau/features/home/sub_features/delivery/domain/use_case.py`, `.from_response`, `maria_cacau/app/coordinator.py`, `settings/domain/test_use_case.py`, `SheetsUseCase`, `pyqt6_qtwidgets`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `UpdatesScreen` (e.g. with `download_ready()` and `failed_twice()`) actually correct?**
  _`UpdatesScreen` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05584415584415584 - nodes in this community are weakly interconnected._