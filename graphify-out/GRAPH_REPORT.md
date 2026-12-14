# Graph Report - Maria-Cacau-App  (2026-12-14)

## Corpus Check
- 515 files · ~130,851 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 7235 nodes · 18068 edges · 336 communities (177 shown, 159 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 2533 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ae1abacc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- from_response
- protocol.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- BackgroundTasks
- HTTPResponse
- .log
- _Harness
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- meta_conversion/domain/models.py
- Enum
- SheetBuilder
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- pathlib
- SummaryView
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/backend/data_source/errors/_errors.py
- ReleaseSource
- ReleaseModel
- settings/presentation/controller.py
- BackendSpy
- Driver
- SheetsRepository
- ErrorModel
- DeliveriesSummary
- maria_cacau/backend/data_source/sheet_mapper.py
- deliveries/response/schema.json
- test_observability.py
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
- UpdatesDataSource
- http_response
- ProductsScreen
- TestRealSheets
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
- ReleaseSource
- tests/conftest.py
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- Path
- SettingsScreen
- to_datetime
- test_real_mode.py
- .get_by_period
- DeliveryView
- UpdatesSectionView
- locate.py
- conversion/test_service.py
- GoogleSheetsDataSource
- CpfValidationView
- auth/domain/test_use_case.py
- updates/data/repository.py
- _SheetsViewModel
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
- ConnectAuthAPI
- start
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- screen_of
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
- UseCaseSpy
- SaveDialog
- Reader
- customer
- delivery
- receiver
- UpdatesController
- .click
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- masking.py
- meta
- FileAnswers
- meta_conversion/domain/use_case.py
- FileStorage
- meta_conversion/domain/test_use_case.py
- backend/test_server.py
- MonkeyPatch
- Backend
- refuse_output
- typing
- _discard
- pipeline
- TestUnitIsolationNetwork
- test_helpers.py
- FakeServer
- AppCoordinator
- SheetNormalizer
- test_real_sheets.py
- delivery/data/test_mapper.py
- MainWindow
- footer_view.py
- DriverWindow
- _read_app_info
- app.py
- TestSecurityStorageIndexedKeychainUnavailable
- normalize_decimal
- launched
- original
- parametrize
- _frame
- recheck.yml
- BackendError
- FakeReply
- CacheStorage
- .respond
- .day_groups
- SheetCreateView
- TestRealNetworkInstalled
- driver
- TestProductsReport
- test_compare.py
- Overlay
- _Response
- session_dir
- policies
- DSDateInput
- seed_meta_credentials
- open_session
- test_real_meta.py
- updates
- Patches
- Summary
- MemoryKeyring
- _installer_payload
- .test_open_with_certificate_and_no_sheet_shows_error_on_query
- Entry
- updates/conftest.py
- mask_value
- Rule
- signals
- TestTimezone

## God Nodes (most connected - your core abstractions)
1. `DriverError` - 128 edges
2. `UpdatesScreen` - 105 edges
3. `BackendSpy` - 98 edges
4. `SettingsScreen` - 90 edges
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

## Communities (336 total, 159 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "from_response"
Cohesion: 0.06
Nodes (18): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, DeliveriesSummary, DeliveryCount (+10 more)

### Community 2 - "protocol.py"
Cohesion: 0.13
Nodes (9): TestProtocol, handler(), raw_line(), _application(), decode(), encode(), failure(), request() (+1 more)

### Community 3 - "SecurityStorage"
Cohesion: 0.06
Nodes (11): SecurityStorage, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll, TestSecurityStorageDelete, TestSecurityStorageRetrieve, TestSecurityStorageSave (+3 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (13): API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError (+5 more)

### Community 5 - "BackgroundTasks"
Cohesion: 0.05
Nodes (11): BackgroundTasks, SummaryViewModel, _AlwaysBusy, _Gate, isolated_registry(), tasks(), TestBackgroundTasksAllFinished, TestBackgroundTasksExecution (+3 more)

### Community 6 - "HTTPResponse"
Cohesion: 0.04
Nodes (19): HTTPClientContract, clear_override(), get_client(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+11 more)

### Community 7 - ".log"
Cohesion: 0.07
Nodes (9): connect(), DSComboBox, ProductsViewData, DSLabel, DeliveryController, SummaryController, SummaryView, _products_lines() (+1 more)

### Community 8 - "_Harness"
Cohesion: 0.02
Nodes (19): UpdateOfferModel, UpdateState, UpdateStatusModel, BusyTasks, TestUpdateStateFailureText, TestUpdateStatusFailed, TestUpdateStatusFooterVisible, TestUpdateStatusPercent (+11 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "_SheetsSection"
Cohesion: 0.05
Nodes (4): _SecuritySection, SettingsView, _SheetFormCard, _SheetsSection

### Community 12 - "meta_conversion/domain/models.py"
Cohesion: 0.10
Nodes (6): ConversionState, days_ago(), conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState

### Community 13 - "Enum"
Cohesion: 0.15
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.08
Nodes (15): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error() (+7 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "pathlib"
Cohesion: 0.06
Nodes (9): patches(), real_dir(), _log_tail(), _terminate(), _wait_exit(), pid_alive(), _process_times(), runs_session() (+1 more)

### Community 41 - "SummaryView"
Cohesion: 0.13
Nodes (9): _current_week(), _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_groups_layout(), _make_groups_page(), _make_order_group() (+1 more)

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.07
Nodes (13): handle_api(), _is_valid_date(), _create_client(), track_api_usage(), request(), date_range(), DateFormat, normalize_date() (+5 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.06
Nodes (25): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+17 more)

### Community 66 - "ReleaseSource"
Cohesion: 0.08
Nodes (5): failed_twice(), TestUpdatesDownload, TestUpdatesFailures, TestUpdatesSettings, UpdatesScreen

### Community 67 - "ReleaseModel"
Cohesion: 0.06
Nodes (10): _parse_release(), parse_version(), ReleaseModel, UpdatesUseCase, TestParseVersion, TestReleaseIsNewerThan, _download(), TestUpdatesUseCaseCheck (+2 more)

### Community 68 - "settings/presentation/controller.py"
Cohesion: 0.08
Nodes (7): _EventBus, FeatureEvents, AuthSignals, AuthViewModel, SettingsController, SettingsViewModel, FeatureEvents

### Community 69 - "BackendSpy"
Cohesion: 0.06
Nodes (16): StorageKey, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, service_account(), write_bytes(), write_json() (+8 more)

### Community 70 - "Driver"
Cohesion: 0.07
Nodes (6): Driver, answer(), run(), settled(), _editor(), success()

### Community 71 - "SheetsRepository"
Cohesion: 0.07
Nodes (5): _extract_sheet_id(), SheetsRepository, TestSheetsRepositoryActiveAtOpening, TestSheetsRepositoryFind, TestSheetsRepositoryLink

### Community 72 - "ErrorModel"
Cohesion: 0.04
Nodes (14): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+6 more)

### Community 73 - "DeliveriesSummary"
Cohesion: 0.09
Nodes (10): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesRepository, _service() (+2 more)

### Community 74 - "maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.20
Nodes (7): SheetTabs, _meta_order(), _paid(), _Item, _money(), _Order, _row()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "test_observability.py"
Cohesion: 0.13
Nodes (4): AppEvent, _Observability, Event, TestObservabilityFormat

### Community 77 - "clear-cache"
Cohesion: 0.07
Nodes (28): secrets, uses, with, default, description, required, type, clear-cache (+20 more)

### Community 78 - "MetaRepository"
Cohesion: 0.05
Nodes (17): _Credentials, MetaRepository, _post(), put_conversion(), graph_error(), GraphResponse, PostSpy, configure() (+9 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.09
Nodes (12): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, seed_certificate() (+4 more)

### Community 81 - "SheetsUseCase"
Cohesion: 0.08
Nodes (10): SheetModel, SheetsUseCase, SheetsViewModel, _in_use(), TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseQueries, TestSheetsUseCaseRemove (+2 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.08
Nodes (10): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+2 more)

### Community 84 - "call"
Cohesion: 0.05
Nodes (18): ConnectAuthAPI, DeliveriesAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI (+10 more)

### Community 85 - "DriverWindow"
Cohesion: 0.10
Nodes (16): driver(), replies(), Replies, send(), TestDriverClick, next_command(), TestDriverPress, TestDriverRead (+8 more)

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.09
Nodes (6): GoogleSheetsDataSource, numbers(), TestFetch, TestUpdateOrder, RecordingVM, TestPeriodWithSpaces

### Community 88 - "KeychainStorage"
Cohesion: 0.08
Nodes (6): KeychainStorage, _set_platform_backend(), BackendDouble, TestKeychainStorage, TestKeychainStoragePlatformChoice, TestRealStorageKeychain

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.10
Nodes (6): _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.12
Nodes (4): StatusBarId, StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 93 - "UpdatesDataSource"
Cohesion: 0.04
Nodes (23): AppChannel, UpdatesDataSource, UpdateCancelledError, UpdateError, UpdateVerificationError, fake_app_info(), manifest_of(), zip_of() (+15 more)

### Community 94 - "http_response"
Cohesion: 0.07
Nodes (10): MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder, TestMetaConversionRepositoryProgress (+2 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.14
Nodes (7): _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, ProductsScreen

### Community 97 - "Recorder"
Cohesion: 0.08
Nodes (12): Clock, clock(), durations(), nearest(), recorder(), screen(), Screen, TestRecorderErrors (+4 more)

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.13
Nodes (13): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+5 more)

### Community 99 - "RecordingClient"
Cohesion: 0.05
Nodes (21): configure(), FailingClient, json_response(), RecordingClient, pytest_collection_modifyitems(), clean_config(), Item, OrdersAPI (+13 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.10
Nodes (11): SidebarId, HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController (+3 more)

### Community 102 - "test_install_use_case.py"
Cohesion: 0.11
Nodes (8): InstallUpdateUseCase, _download(), _fake_subprocess(), _Popen, _RepositoryStub, TestInstallUpdateUseCaseFile, TestInstallUpdateUseCaseLaunch, use_case()

### Community 103 - "validate"
Cohesion: 0.05
Nodes (23): PaymentCols, ProductCols, SheetCols, ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError (+15 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (7): DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), ErrorModel, get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "driver/isolation.py"
Cohesion: 0.06
Nodes (21): session_dir(), TestIsolationEnvironment, TestIsolationSandbox, TestIsolationViolations, quoted(), TestRealIsolation, build_environment(), canary_path() (+13 more)

### Community 109 - "driver"
Cohesion: 0.15
Nodes (11): driver(), replies(), Replies, send(), TestAnswerFileCommand, save(), refuse(), TestClipboardCommand (+3 more)

### Community 110 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 112 - "cli.py"
Cohesion: 0.08
Nodes (36): _action_text(), _body_argument(), _body_text(), _detail_text(), _directory(), _guard_path(), _headers_text(), _indent() (+28 more)

### Community 113 - "bump"
Cohesion: 0.05
Nodes (37): secrets, uses, with, default, description, options, required, type (+29 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "API"
Cohesion: 0.08
Nodes (8): API, HTTPMethod, DisconnectAuthAPI, ConversionAPI, OrderAPI, RemoveSheetAPI, SelectSheetAPI, SaveAPI

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (13): BackendSpy, seed_sheets(), TestAuthRepositoryClear, TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening, backend(), _saved(), TestSheetsRepositoryBackendFailure (+5 more)

### Community 117 - "ReleaseSource"
Cohesion: 0.09
Nodes (5): download_ready(), TestUpdatesInstall, TestUpdatesOpen, Installer, ReleaseSource

### Community 118 - "tests/conftest.py"
Cohesion: 0.06
Nodes (18): pytest_collection_modifyitems(), dialog_guard(), expected_dialog(), declare(), guards(), reject_exec(), network_guard(), _press() (+10 more)

### Community 119 - "unexpected_error"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 121 - "AppCoordinator"
Cohesion: 0.16
Nodes (3): AppCoordinator, MainWindow, BackendServer

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "DeliveryView"
Cohesion: 0.09
Nodes (6): FeatureEvents, DeliverySummaryModel, DeliveryController, DeliveryView, DeliveryViewModel, ReportControllerMixin

### Community 124 - "Path"
Cohesion: 0.05
Nodes (19): TestDataMode, _Process, temp_root(), TestDataModeSelection, TestInstallLocks, TestRealFolder, TestRealLifecycle, popen() (+11 more)

### Community 125 - "SettingsScreen"
Cohesion: 0.09
Nodes (7): link(), empty_app(), _in_use_bar(), TestSheets, settings(), SettingsScreen, SheetRow

### Community 126 - "to_datetime"
Cohesion: 0.21
Nodes (3): DateFormat, to_datetime(), TestToDatetime

### Community 127 - "test_real_mode.py"
Cohesion: 0.06
Nodes (22): RequestSignals, make_driver(), TestRealShotInTheApp, Collected, Dialogs, dialogs(), settler(), signals() (+14 more)

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.07
Nodes (5): DSButton, DSGroupBox, DSLoadingHandler, DeliveryView, DSTextView

### Community 131 - "locate.py"
Cohesion: 0.18
Nodes (10): dialog_title(), identifier_of(), _identifiers(), modal_dialog(), name_dialog(), require_enabled(), scope(), tab_identifiers() (+2 more)

### Community 132 - "conversion/test_service.py"
Cohesion: 0.05
Nodes (15): ConversionEvent, SheetStatus, ConversionRepository, ConversionService, SheetSpy, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark (+7 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.10
Nodes (8): GoogleSheetsDataSource, _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), _SheetsViewModel

### Community 134 - "CpfValidationView"
Cohesion: 0.08
Nodes (9): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView (+1 more)

### Community 135 - "auth/domain/test_use_case.py"
Cohesion: 0.08
Nodes (8): AuthUseCase, install_backend(), backend(), backend(), TestAuthUseCaseClear, TestAuthUseCaseConfigure, TestAuthUseCaseConfigureOverExisting, TestAuthUseCaseConfigureRestoresSheet

### Community 136 - "updates/data/repository.py"
Cohesion: 0.05
Nodes (9): is_signed(), _matches(), FakeResponse, signed(), _manifest(), TestUpdatesRepositoryFetchLatest, _release_key(), TestIsSigned (+1 more)

### Community 137 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (5): SheetColumnNotFoundError, normalize_header(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 140 - "_sheets.py"
Cohesion: 0.11
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.09
Nodes (7): format_int(), ProductsSummaryModel, SummaryStatsModel, TestOrderModel, TestProductRowModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.08
Nodes (7): DSDialog, DSDialogIcon, DSDialogModel, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 143 - "describe.py"
Cohesion: 0.09
Nodes (18): TestElement, date_text(), describe(), _describe(), visit(), _flags(), _input(), _key() (+10 more)

### Community 144 - "PaymentsRepository"
Cohesion: 0.19
Nodes (3): _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 145 - "main"
Cohesion: 0.06
Nodes (20): TestSessionState, call_in_thread(), run(), directory(), Handler, server(), TestClient, TestServer (+12 more)

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "StorageIndex"
Cohesion: 0.11
Nodes (5): StorageIndex, TestStorageIndexLoad, TestStorageIndexWrite, TestUnitIsolationIndexCreatedInside, TestRealStorageReads

### Community 148 - "frozen_datetime"
Cohesion: 0.05
Nodes (9): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal(), frozen_datetime(), TestBuildEvent, TestEventId, TestEventTime (+1 more)

### Community 149 - "CallSpy"
Cohesion: 0.04
Nodes (16): SheetNotFoundError, Como funciona, BackendServer, LocalClient, track(), HTTPRequest, CallSpy, post_auth() (+8 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.05
Nodes (20): OrdersSummaryAPI, OrdersSummaryMapper, DayModel, OrderModel, ProductRowModel, _build_report(), _products_lines(), SummaryUseCase (+12 more)

### Community 152 - "DeliveriesScreen"
Cohesion: 0.17
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "main"
Cohesion: 0.06
Nodes (20): method(), Calls, calls(), detail(), entry(), TestCli, TestCliNetwork, Calls (+12 more)

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "OrderNotFoundError"
Cohesion: 0.11
Nodes (5): OrdersRepository, get_order(), get_orders(), OrdersMapper, OrdersService

### Community 158 - "start"
Cohesion: 0.09
Nodes (9): FakeBus, FakeWindow, start(), Start, TestRunnerFileWindows, TestRunnerOutputGuard, TestRunnerSource, refuse() (+1 more)

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.04
Nodes (8): _product(), _row(), TestOrderMapperDelivery, TestOrderMapperFinancial, TestOrderMapperOptionalFields, TestOrderMapperPayments, TestOrderMapperProducts, TestOrderMapperProductsNote

### Community 161 - "reports.py"
Cohesion: 0.09
Nodes (13): override(), Services, OrdersRepository, SummaryRepository, failing(), json_response(), MockHTTPClient, raw_response() (+5 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (5): NoticeLevel, screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.04
Nodes (15): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents(), sha() (+7 more)

### Community 165 - "StorageLocation"
Cohesion: 0.10
Nodes (5): StorageEvent, StorageHandler, _to_location(), resolve(), StorageLocation

### Community 166 - "pytest"
Cohesion: 0.05
Nodes (12): AppInfo, DeliveriesId, ProductsId, ProductsTab, SettingsId, UpdatesId, UpdatesInstallingDialog, UpdatesWaitingDialog (+4 more)

### Community 167 - "MockDataSource"
Cohesion: 0.09
Nodes (9): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber (+1 more)

### Community 168 - "MetaConversionView"
Cohesion: 0.12
Nodes (4): ConversionNoticeModel, ConversionScreenModel, MetaConversionController, MetaConversionView

### Community 170 - "reports.py"
Cohesion: 0.10
Nodes (14): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row() (+6 more)

### Community 178 - "test_real_network.py"
Cohesion: 0.17
Nodes (3): TestRealNetworkRules, check(), NetworkRefusedError

### Community 179 - "support/isolation.py"
Cohesion: 0.06
Nodes (25): AppSession, fail_next_connect(), fail_next_read(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, meta_error_response() (+17 more)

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

### Community 188 - "UseCaseSpy"
Cohesion: 0.07
Nodes (6): UpdatesSignals, DeferredExecutor, frozen_now(), InstallUseCaseSpy, TimerSpy, UseCaseSpy

### Community 189 - "SaveDialog"
Cohesion: 0.07
Nodes (8): save_text_file(), TestDeliveriesReport, SaveDialog, TestSaveTextFile, _Setup, TestReportControllerMixinClearAndError, TestReportControllerMixinCopy, TestReportControllerMixinSave

### Community 190 - "Reader"
Cohesion: 0.11
Nodes (5): api_error(), FakeResponse, Reader, TestHandleApi, read()

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 196 - "shared/test_report.py"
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

### Community 200 - "masking.py"
Cohesion: 0.15
Nodes (6): TestMaskRaw, TestSecretNames, TestWholeBody, hides_whole_body(), mask_body(), mask_raw()

### Community 201 - "meta"
Cohesion: 0.67
Nodes (3): meta, sent_at, status

### Community 202 - "FileAnswers"
Cohesion: 0.25
Nodes (4): TestFileAnswers, Answered, FileAnswers, answer()

### Community 203 - "meta_conversion/domain/use_case.py"
Cohesion: 0.20
Nodes (12): ConversionOrderModel, ConversionRowModel, MetaStatus, _build_screen(), _data_row(), _data_rows(), _handled_text(), _missing_fields() (+4 more)

### Community 204 - "FileStorage"
Cohesion: 0.11
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 205 - "meta_conversion/domain/test_use_case.py"
Cohesion: 0.19
Nodes (3): MetaConversionUseCase, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 206 - "backend/test_server.py"
Cohesion: 0.04
Nodes (14): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService, DataSourceStub, get() (+6 more)

### Community 207 - "MonkeyPatch"
Cohesion: 0.17
Nodes (5): ClientFactorySpies, no_prewarm(), source(), spies(), TestCreateClient

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "refuse_output"
Cohesion: 0.16
Nodes (6): real_dir(), TestOutputGuardOutside, TestOutputGuardRealFolder, TestOutputGuardRepository, enclosing_repository(), refuse_output()

### Community 210 - "typing"
Cohesion: 0.05
Nodes (10): MetaId, DeliverySignals, MetaConversionSignals, SettingsSignals, FeatureEvents, SummarySignals, SheetsSignals, _ReportResult (+2 more)

### Community 212 - "_discard"
Cohesion: 0.10
Nodes (6): _discard(), _resolve_data_dir(), _resolve_environment(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 213 - "pipeline"
Cohesion: 0.11
Nodes (17): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+9 more)

### Community 222 - "test_helpers.py"
Cohesion: 0.06
Nodes (12): _decimal(), format_brl(), format_datetime(), format_relative_datetime(), format_size_progress(), machine_zone(), TestFormatBrl, TestFormatDatetime (+4 more)

### Community 223 - "FakeServer"
Cohesion: 0.06
Nodes (8): UpdatesRepository, FakeServer, release_for(), TestUpdatesDataSourceDownload, _download_zip(), TestUpdatesRepositoryDownloadAndClear, TestUpdatesRepositoryLastCheck, TestUpdatesRepositoryPrepareInstaller

### Community 224 - "AppCoordinator"
Cohesion: 0.23
Nodes (5): AppCoordinator, AppEnvironment, main(), seed_storage(), TestAppCoordinatorLaunch

### Community 227 - "test_real_sheets.py"
Cohesion: 0.23
Nodes (6): FakeHttp, installed(), SheetWriteRefusedError, install(), request(), _refuse_write()

### Community 228 - "delivery/data/test_mapper.py"
Cohesion: 0.11
Nodes (11): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentRowModel, SpyDeliveryRepository (+3 more)

### Community 230 - "footer_view.py"
Cohesion: 0.13
Nodes (3): UpdatesFooterView, _warning_palette(), fitted_width()

### Community 231 - "DriverWindow"
Cohesion: 0.11
Nodes (7): DriverWindow, _lines(), TestDescribe, window(), TestLocate, window(), find()

### Community 232 - "_read_app_info"
Cohesion: 0.28
Nodes (4): _read_app_info(), _raw(), TestReadAppInfo, _use_file()

### Community 233 - "app.py"
Cohesion: 0.19
Nodes (5): AppInitUseCase, find_main_window(), main_window(), reopen_app(), restore_standard_state()

### Community 234 - "TestSecurityStorageIndexedKeychainUnavailable"
Cohesion: 0.16
Nodes (3): TestSecurityStorageIndexedKeychainUnavailable, TestSecurityStorageWithoutKeychain, fail()

### Community 235 - "normalize_decimal"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 237 - "launched"
Cohesion: 0.11
Nodes (5): CallCounter, launched(), run(), TimerSpy, WindowSpy

### Community 281 - "original"
Cohesion: 0.15
Nodes (7): block_system_keychain(), refuse_system(), gated(), original(), sent(), install(), send()

### Community 282 - "parametrize"
Cohesion: 0.12
Nodes (6): _fresh_security(), TestStorageKeyLegacyCache, TestStorageKeyLegacySecurity, TestStorageKeyNames, _write_credential_file(), _write_index()

### Community 284 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 285 - "BackendError"
Cohesion: 0.17
Nodes (8): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, BackendError, generic_mapper(), translate()

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 287 - "CacheStorage"
Cohesion: 0.09
Nodes (7): CacheStorage, clear_meta_credentials(), open_app_with(), TestCacheStorageCleanAll, TestCacheStorageDelete, TestCacheStorageRoot, TestCacheStorageSaveRetrieve

### Community 289 - ".day_groups"
Cohesion: 0.25
Nodes (4): DayGroup, _group_quantities(), OrderGroup, _quantity()

### Community 291 - "TestRealNetworkInstalled"
Cohesion: 0.25
Nodes (3): prepared(), transport(), TestRealNetworkInstalled

### Community 292 - "driver"
Cohesion: 0.17
Nodes (11): Antes e depois, Comandos, Dados reais, só para leitura, driver, Estrutura, Evidência: GIF, janelas de arquivo e antes e depois, Exemplo, GIF (+3 more)

### Community 294 - "test_compare.py"
Cohesion: 0.11
Nodes (7): save(), TestCompare, frame(), TestWrite, compare(), _open(), write()

### Community 295 - "Overlay"
Cohesion: 0.10
Nodes (8): snapshot(), base(), TestOverlay, installed(), _check(), Overlay, install(), _no_keychain()

### Community 298 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 300 - "seed_meta_credentials"
Cohesion: 0.50
Nodes (3): seed_meta_credentials(), configured(), prepare_data()

### Community 302 - "open_session"
Cohesion: 0.06
Nodes (16): FakeLaunch, FakeProcess, launch(), install(), temp_root(), TestOpenSession, session(), launched() (+8 more)

### Community 304 - "test_real_meta.py"
Cohesion: 0.18
Nodes (6): TestRealMeta, token_reads(), MetaSendRefusedError, RealModeRefusedError, install(), _refuse()

### Community 306 - "Patches"
Cohesion: 0.16
Nodes (6): files(), answers(), Base, Owner, TestPatches, Patches

### Community 307 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 308 - "MemoryKeyring"
Cohesion: 0.08
Nodes (5): MemoryKeyring, SystemKeychainBlocked, _module_storage(), TestUnitIsolationFixture, TestUnitIsolationKeychain

### Community 336 - "mask_value"
Cohesion: 0.25
Nodes (4): TestMaskValue, is_secret_name(), mask_mapping(), mask_value()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2542 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **159 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DriverError` connect `cli.py` to `protocol.py`, `locate.py`, `main`, `main`, `start`, `pathlib`, `.respond`, `driver`, `test_compare.py`, `session_dir`, `open_session`, `test_network.py`, `Driver`, `FileAnswers`, `refuse_output`, `typing`, `DriverWindow`, `Recorder`, `DriverWindow`, `driver`, `Path`, `test_real_mode.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `DriverError` (e.g. with `TestDriverPress` and `Calls`) actually correct?**
  _`DriverError` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `ErrorModel` connect `ErrorModel` to `reports.py`, `settings/presentation/controller.py`, `BackendSpy`, `HTTPResponse`, `MetaConversionView`, `reports.py`, `typing`, `OrderModel`, `SaveDialog`, `http_response`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `UpdatesScreen` (e.g. with `download_ready()` and `failed_twice()`) actually correct?**
  _`UpdatesScreen` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `from_response` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._