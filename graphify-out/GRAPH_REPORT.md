# Graph Report - Maria-Cacau-App  (2026-12-14)

## Corpus Check
- 515 files · ~130,758 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 7227 nodes · 18061 edges · 328 communities (168 shown, 160 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 2533 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2e5bdf13`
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
- open_session
- SummaryView
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/backend/data_source/errors/_errors.py
- ReleaseSource
- DayModel
- SettingsController
- BackendSpy
- Driver
- test_response.py
- ErrorModel
- DeliveriesSummary
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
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
- AppEnvironment
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- UpdatesDataSource
- http_response
- ProductsScreen
- Patches
- Recorder
- shared/test_mapper.py
- test_network.py
- user_data
- source/controller.py
- test_install_use_case.py
- validate
- attributes
- UpdatesViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- driver/isolation.py
- test_driver_evidence.py
- Delivery
- cli.py
- bump
- list/schema.json
- _SheetsViewModel
- SheetsRepository
- FakeServer
- UpdatesScreen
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
- UpdateStatusModel
- locate.py
- conversion/test_service.py
- GoogleSheetsDataSource
- CpfValidationView
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- updates/data/repository.py
- from_response
- parametrize
- screens/updates.py
- _sheets.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- AuthController
- describe.py
- PaymentsRepository
- main
- policies
- FakeResponse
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
- sheet/test_route.py
- pytest
- MockDataSource
- MetaConversionView
- reports.py
- maria-cacau
- test_real_network.py
- unit/test_isolation.py
- environment
- Calls
- item/example.json
- address
- financial
- Path
- shared/test_mapper.py
- OrderModel
- customer
- delivery
- receiver
- Reader
- _product
- SaveDialog
- customization
- item/schema.json
- list/example.json
- AuthUseCase
- meta
- .extract_installer
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- FileStorage
- OrderMapper
- orders/test_route.py
- TestOrderMapperProductsNote
- Backend
- refuse_output
- screens/settings.py
- environment.py
- pipeline
- TestUnitIsolationNetwork
- test_helpers.py
- UpdatesRepository
- MainWindow
- SheetNormalizer
- .all_finished
- delivery/data/test_mapper.py
- MetaConversionController
- UpdatesFooterView
- TestOrderMapperDelivery
- _read_app_info
- DeliveriesRepository
- TestAuthRoute
- PaymentsRepository
- test_background_tasks.py
- BackendServer
- CacheStorage
- .get_by_date
- recheck.yml
- test_google_sheets.py
- FakeReply
- .save
- ProductRowModel
- TestUpdatesDataSourceFetchManifest
- ProductsSummaryModel
- _SheetFormCard
- driver
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- write
- install
- _Response
- compare
- policies
- AuthViewModel
- parse_version
- session_dir
- FakeLaunch
- token_reads
- test_patching.py
- Summary
- maria_cacau/features/home/sub_features/delivery/domain/signals.py
- viewmodel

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

## Communities (328 total, 160 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.05
Nodes (15): CpfValidationResult, DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, CpfValidationSignals, DeliverySignals (+7 more)

### Community 2 - "DriverError"
Cohesion: 0.06
Nodes (12): TestProtocol, TestRealRunnerStart, TestRunnerIsolation, _open(), decode(), DriverError, encode(), failure() (+4 more)

### Community 3 - "SecurityStorage"
Cohesion: 0.03
Nodes (21): StorageEvent, StorageIndex, _to_location(), resolve(), StorageLocation, SecurityStorage, TestStorageIndexLoad, TestStorageIndexWrite (+13 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.05
Nodes (14): BackendServer, API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError (+6 more)

### Community 5 - "BackgroundTasks"
Cohesion: 0.11
Nodes (3): BackgroundTasks, TestBackgroundTasksExecution, TestBackgroundTasksIsFinished

### Community 6 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.03
Nodes (34): Como funciona, API, HTTPClientContract, LocalClient, clear_override(), configure(), get_client(), ErrorMessages (+26 more)

### Community 7 - ".log"
Cohesion: 0.08
Nodes (6): connect(), DSComboBox, DSLabel, DeliveryController, SummaryController, SummaryView

### Community 8 - "_Harness"
Cohesion: 0.02
Nodes (14): UpdatesSignals, BusyTasks, DeferredExecutor, InstallUseCaseSpy, TimerSpy, _found(), _Harness, TestUpdatesViewModelAcceptOffer (+6 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.20
Nodes (12): ConversionOrderModel, ConversionRowModel, MetaStatus, _build_screen(), _data_row(), _data_rows(), _handled_text(), _missing_fields() (+4 more)

### Community 13 - "Enum"
Cohesion: 0.15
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

### Community 32 - "open_session"
Cohesion: 0.05
Nodes (30): FakeProcess, launch(), temp_root(), TestOpenSession, TestSessionState, TestRealLifecycle, TestClient, temp_root() (+22 more)

### Community 41 - "SummaryView"
Cohesion: 0.16
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.06
Nodes (15): handle_api(), _is_valid_date(), _create_client(), track_api_usage(), request(), date_range(), DateFormat, normalize_date() (+7 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.06
Nodes (24): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+16 more)

### Community 66 - "ReleaseSource"
Cohesion: 0.08
Nodes (7): failed_twice(), TestUpdatesDownload, TestUpdatesFailures, TestUpdatesOpen, TestUpdatesSettings, _installer_payload(), ReleaseSource

### Community 67 - "DayModel"
Cohesion: 0.23
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 68 - "SettingsController"
Cohesion: 0.08
Nodes (3): SettingsScreenModel, SettingsController, SettingsView

### Community 69 - "BackendSpy"
Cohesion: 0.05
Nodes (17): ConnectAuthAPI, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, service_account(), write_bytes(), write_json() (+9 more)

### Community 70 - "Driver"
Cohesion: 0.06
Nodes (12): TestRealShotInTheApp, Driver, answer(), run(), settled(), _editor(), describe(), flask_route_exists() (+4 more)

### Community 72 - "ErrorModel"
Cohesion: 0.05
Nodes (14): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+6 more)

### Community 73 - "DeliveriesSummary"
Cohesion: 0.12
Nodes (9): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper, TestDeliveriesService (+1 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.08
Nodes (12): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsMapper, _meta_order(), _paid(), _Item (+4 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/core/observability.py"
Cohesion: 0.13
Nodes (4): AppEvent, _Observability, Event, TestObservabilityFormat

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (24): secrets, uses, with, default, description, required, type, clear-cache (+16 more)

### Community 78 - "MetaRepository"
Cohesion: 0.06
Nodes (15): _Credentials, MetaRepository, graph_error(), GraphResponse, PostSpy, configure(), post(), TestMetaRepositoryCredentials (+7 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.06
Nodes (11): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsUseCase, _SecuritySection, SettingsViewModel, seed_certificate() (+3 more)

### Community 80 - "Traffic"
Cohesion: 0.05
Nodes (15): asset(), TestMaskRaw, TestMaskValue, TestSecretNames, TestWholeBody, hides_whole_body(), is_secret_name(), mask_body() (+7 more)

### Community 81 - "SheetsUseCase"
Cohesion: 0.07
Nodes (16): SheetModel, SheetsUseCase, SheetsViewModel, BackendSpy, install_backend(), backend(), backend(), backend() (+8 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.07
Nodes (10): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+2 more)

### Community 84 - "call"
Cohesion: 0.08
Nodes (11): ConnectAuthAPI, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI, AuthRepository, _extract_sheet_id(), SheetsRepository, AppInitUseCase (+3 more)

### Community 85 - "DriverWindow"
Cohesion: 0.08
Nodes (20): DriverWindow, driver(), replies(), Replies, send(), TestDriverClick, next_command(), TestDriverPress (+12 more)

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (7): GoogleSheetsDataSource, numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder, TestPeriodWithSpaces

### Community 88 - "AppEnvironment"
Cohesion: 0.05
Nodes (10): StorageHandler, KeychainStorage, _set_platform_backend(), BackendDouble, TestKeychainStorage, TestKeychainStoragePlatformChoice, installed(), TestRealStorageKeychain (+2 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 93 - "UpdatesDataSource"
Cohesion: 0.07
Nodes (13): UpdatesDataSource, UpdateCancelledError, UpdateVerificationError, ReleaseModel, manifest_of(), release_for(), _install_zip(), server() (+5 more)

### Community 94 - "http_response"
Cohesion: 0.06
Nodes (14): ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper (+6 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.09
Nodes (14): ProductsId, ProductsTab, TestOpen, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs (+6 more)

### Community 96 - "Patches"
Cohesion: 0.06
Nodes (20): patches(), real_dir(), TestPatches, TestInstallLocks, FakeClient, FakeHttp, installed(), TestRealSheets (+12 more)

### Community 97 - "Recorder"
Cohesion: 0.08
Nodes (12): Clock, clock(), durations(), nearest(), recorder(), screen(), Screen, TestRecorderErrors (+4 more)

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+2 more)

### Community 99 - "test_network.py"
Cohesion: 0.06
Nodes (19): FailingClient, GatedClient, commands(), hit(), replies(), Replies, TestCall, execute() (+11 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.06
Nodes (16): DeliveriesId, MetaId, SidebarId, StatusBarId, HomeController, HomeFeaturesModel, HomeView, SidebarItem (+8 more)

### Community 102 - "test_install_use_case.py"
Cohesion: 0.10
Nodes (10): UpdateError, InstallUpdateUseCase, zip_of(), _download(), _fake_subprocess(), _Popen, _RepositoryStub, TestInstallUpdateUseCaseFile (+2 more)

### Community 103 - "validate"
Cohesion: 0.06
Nodes (21): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+13 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.09
Nodes (12): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService (+4 more)

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "driver/isolation.py"
Cohesion: 0.07
Nodes (21): session_dir(), TestIsolationEnvironment, TestIsolationSandbox, TestIsolationViolations, quoted(), TestRealIsolation, build_environment(), canary_path() (+13 more)

### Community 109 - "test_driver_evidence.py"
Cohesion: 0.08
Nodes (19): driver(), files(), make_driver(), replies(), Replies, send(), TestAnswerFileCommand, save() (+11 more)

### Community 110 - "Delivery"
Cohesion: 0.33
Nodes (5): Arquitetura, Delivery, Fluxo de erro, Fluxo principal, Responsabilidade das classes

### Community 112 - "cli.py"
Cohesion: 0.09
Nodes (32): _action_text(), _body_argument(), _body_text(), _detail_text(), _directory(), _guard_path(), _headers_text(), _indent() (+24 more)

### Community 113 - "bump"
Cohesion: 0.06
Nodes (33): secrets, uses, with, default, description, options, required, type (+25 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (5): SheetColumnNotFoundError, normalize_header(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 116 - "SheetsRepository"
Cohesion: 0.06
Nodes (11): SheetsRepository, seed_sheets(), _saved(), TestSheetsRepositoryActiveAtOpening, TestSheetsRepositoryBackendFailure, TestSheetsRepositoryConnect, TestSheetsRepositoryFind, TestSheetsRepositoryLink (+3 more)

### Community 117 - "FakeServer"
Cohesion: 0.10
Nodes (7): UpdatesUseCase, FakeServer, _download(), server(), TestUpdatesUseCaseCheck, TestUpdatesUseCaseLastCheck, TestUpdatesUseCasePending

### Community 118 - "UpdatesScreen"
Cohesion: 0.06
Nodes (7): download_ready(), TestUpdatesInstall, updates(), UpdatesScreen, Installer, QueryGate, gated()

### Community 119 - "unexpected_error"
Cohesion: 0.09
Nodes (6): ProductsViewData, SheetsUseCase, unexpected_error(), _products_lines(), SheetsViewModel, SummaryViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.14
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "Path"
Cohesion: 0.08
Nodes (9): method(), _Process, temp_root(), TestRealCli, open_session(), popen(), TestRealRunnerChecks, install_locks() (+1 more)

### Community 125 - "SettingsScreen"
Cohesion: 0.05
Nodes (15): SettingsId, link(), TestCertificate, empty_app(), TestSetup, _in_use_bar(), TestSheets, write_certificate() (+7 more)

### Community 126 - "to_datetime"
Cohesion: 0.21
Nodes (3): DateFormat, to_datetime(), TestToDatetime

### Community 127 - "RequestTracker"
Cohesion: 0.11
Nodes (14): RequestSignals, Collected, Dialogs, dialogs(), settler(), signals(), TestRequestTracker, TestSettler (+6 more)

### Community 128 - ".get_by_period"
Cohesion: 0.18
Nodes (4): _cast_numeric(), OrdersSummaryRepository, _to_dataframe(), get_orders()

### Community 129 - "DeliveryView"
Cohesion: 0.07
Nodes (5): DSButton, DSGroupBox, DSLoadingHandler, DeliveryView, DSTextView

### Community 130 - "UpdateStatusModel"
Cohesion: 0.06
Nodes (9): UpdateState, UpdateStatusModel, UpdatesSectionController, UpdatesSectionView, TestParseVersion, TestUpdateStateFailureText, TestUpdateStatusFailed, TestUpdateStatusFooterVisible (+1 more)

### Community 131 - "locate.py"
Cohesion: 0.09
Nodes (15): TestLocate, window(), visit(), _tab_elements(), dialog_title(), find(), identifier_of(), _identifiers() (+7 more)

### Community 132 - "conversion/test_service.py"
Cohesion: 0.05
Nodes (17): ConversionEvent, SheetStatus, ConversionRepository, ConversionService, meta_error_response(), SheetSpy, sheet(), TestConversionRepositoryGetByNumber (+9 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.10
Nodes (8): GoogleSheetsDataSource, _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), _SheetsViewModel

### Community 134 - "CpfValidationView"
Cohesion: 0.09
Nodes (5): DSDateInput, DSTextInput, CpfValidationController, CpfValidationView, SheetCreateView

### Community 135 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.16
Nodes (3): FeatureEvents, DeliveryController, DeliveryViewModel

### Community 136 - "updates/data/repository.py"
Cohesion: 0.08
Nodes (6): is_signed(), _matches(), signed(), _release_key(), TestIsSigned, TestPublicKeys

### Community 137 - "from_response"
Cohesion: 0.07
Nodes (17): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper (+9 more)

### Community 139 - "screens/updates.py"
Cohesion: 0.06
Nodes (9): AppChannel, AppInfo, FeatureEvents, asset(), fake_app_info(), frozen_now(), UseCaseSpy, h() (+1 more)

### Community 140 - "_sheets.py"
Cohesion: 0.11
Nodes (6): raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.24
Nodes (3): format_int(), SummaryStatsModel, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.08
Nodes (6): DSDialog, DSDialogIcon, DSDialogModel, AuthUseCase, AuthController, AuthViewModel

### Community 143 - "describe.py"
Cohesion: 0.10
Nodes (15): TestElement, date_text(), _describe(), _flags(), _input(), _key(), label_text(), _plain() (+7 more)

### Community 145 - "main"
Cohesion: 0.10
Nodes (14): call_in_thread(), run(), directory(), handler(), Handler, raw_line(), server(), TestServer (+6 more)

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "FakeResponse"
Cohesion: 0.11
Nodes (4): _parse_release(), FakeResponse, _manifest(), TestUpdatesRepositoryFetchLatest

### Community 148 - "frozen_datetime"
Cohesion: 0.06
Nodes (8): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal(), TestBuildEvent, TestEventId, TestEventTime, TestNormalizeDecimal

### Community 149 - "CallSpy"
Cohesion: 0.14
Nodes (6): CallSpy, get(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.10
Nodes (6): _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport, TestSummaryUseCaseStats

### Community 152 - "DeliveriesScreen"
Cohesion: 0.11
Nodes (7): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesReport, TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "main"
Cohesion: 0.14
Nodes (7): Calls, calls(), detail(), entry(), TestCli, TestCliNetwork, main()

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "OrderNotFoundError"
Cohesion: 0.10
Nodes (7): OrderNotFoundError, OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService

### Community 157 - "AppInitUseCase"
Cohesion: 0.13
Nodes (4): AppInitUseCase, backend(), TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening

### Community 158 - "start"
Cohesion: 0.10
Nodes (8): FakeBus, FakeWindow, start(), Start, TestRunnerFileWindows, TestRunnerOutputGuard, TestRunnerSource, refuse()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.06
Nodes (18): _EventBus, override(), Services, DeliveriesAPI, PaymentsPendentAPI, OrdersRepository, OrdersSummaryAPI, SummaryRepository (+10 more)

### Community 163 - "meta_conversion/domain/models.py"
Cohesion: 0.04
Nodes (14): ConversionState, NoticeLevel, MetaConversionUseCase, frozen_datetime(), conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState (+6 more)

### Community 164 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.04
Nodes (15): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents(), sha() (+7 more)

### Community 165 - "sheet/test_route.py"
Cohesion: 0.21
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 166 - "pytest"
Cohesion: 0.04
Nodes (24): yesterday_evening(), pytest_collection_modifyitems(), dialog_guard(), DialogAnswer, expected_dialog(), declare(), guards(), reject_exec() (+16 more)

### Community 167 - "MockDataSource"
Cohesion: 0.09
Nodes (9): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber (+1 more)

### Community 168 - "MetaConversionView"
Cohesion: 0.18
Nodes (3): ConversionNoticeModel, ConversionScreenModel, MetaConversionView

### Community 170 - "reports.py"
Cohesion: 0.16
Nodes (5): _pendent(), _run(), _summary(), TestDeliveryUseCaseReport, TestDeliveryUseCaseSummary

### Community 178 - "test_real_network.py"
Cohesion: 0.09
Nodes (7): prepared(), sent(), transport(), TestRealNetworkInstalled, TestRealNetworkRules, check(), NetworkRefusedError

### Community 179 - "unit/test_isolation.py"
Cohesion: 0.04
Nodes (30): fail_next_connect(), fail_next_read(), raise_pending_connect(), reset_faults(), MemoryKeyring, fail_next_meta_post(), fake_meta_post(), _FakeResponse (+22 more)

### Community 183 - "environment"
Cohesion: 0.10
Nodes (9): TestDataMode, TestDataModeSelection, TestRealFolder, check_real_folder(), environment(), prepare_data(), real_data_dir(), real_dir_of() (+1 more)

### Community 184 - "Calls"
Cohesion: 0.14
Nodes (7): Calls, calls(), frames(), TestAnswerFileCommand, TestClipboardAndCompare, TestRecordCommand, TestRecordInRealMode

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
Cohesion: 0.14
Nodes (8): launched(), stop(), TestOpenWithSource, TestSource, worktree(), check(), resolve(), use()

### Community 190 - "OrderModel"
Cohesion: 0.14
Nodes (6): OrdersSummaryMapper, OrderModel, SpySummaryRepository, _payload(), TestOrdersSummaryMapper, TestOrderModel

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 194 - "Reader"
Cohesion: 0.11
Nodes (5): api_error(), FakeResponse, Reader, TestHandleApi, read()

### Community 195 - "_product"
Cohesion: 0.12
Nodes (3): _product(), TestOrderMapperFinancial, TestOrderMapperProducts

### Community 196 - "SaveDialog"
Cohesion: 0.05
Nodes (13): save_text_file(), ReportControllerMixin, TestProductsReport, SpyReportView, SaveDialog, TestSaveTextFile, _Controller, _Event (+5 more)

### Community 197 - "customization"
Cohesion: 0.40
Nodes (5): customization, box_art, box_name, label_name, label_theme

### Community 198 - "item/schema.json"
Cohesion: 0.40
Nodes (4): description, $ref, $schema, title

### Community 199 - "list/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 200 - "AuthUseCase"
Cohesion: 0.13
Nodes (4): AuthUseCase, TestAuthUseCaseClear, TestAuthUseCaseConfigure, TestAuthUseCaseConfigureRestoresSheet

### Community 201 - "meta"
Cohesion: 0.67
Nodes (3): meta, sent_at, status

### Community 203 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.20
Nodes (8): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row()

### Community 204 - "FileStorage"
Cohesion: 0.06
Nodes (9): FileStorage, snapshot(), TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve, base(), TestOverlay, _check() (+1 more)

### Community 206 - "orders/test_route.py"
Cohesion: 0.12
Nodes (5): connect(), disconnect(), AuthService, DataSourceStub, ready_data_source()

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "refuse_output"
Cohesion: 0.18
Nodes (6): real_dir(), TestOutputGuardOutside, TestOutputGuardRealFolder, TestOutputGuardRepository, enclosing_repository(), refuse_output()

### Community 210 - "screens/settings.py"
Cohesion: 0.04
Nodes (16): UpdatesId, FeatureEvents, AuthSignals, FeatureEvents, MetaConversionSignals, SettingsSignals, FeatureEvents, SummarySignals (+8 more)

### Community 212 - "environment.py"
Cohesion: 0.05
Nodes (18): AppCoordinator, _post(), AppEnvironment, _discard(), _resolve_data_dir(), _resolve_environment(), main(), find_main_window() (+10 more)

### Community 213 - "pipeline"
Cohesion: 0.11
Nodes (17): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+9 more)

### Community 222 - "test_helpers.py"
Cohesion: 0.06
Nodes (12): _decimal(), format_brl(), format_datetime(), format_relative_datetime(), format_size_progress(), machine_zone(), TestFormatBrl, TestFormatDatetime (+4 more)

### Community 223 - "UpdatesRepository"
Cohesion: 0.07
Nodes (9): UpdatesRepository, _download_zip(), files(), repo(), server(), TestUpdatesRepositoryDownloadAndClear, TestUpdatesRepositoryLastCheck, TestUpdatesRepositoryPrepareInstaller (+1 more)

### Community 224 - "MainWindow"
Cohesion: 0.18
Nodes (3): MenuHandler, MainWindow, AuthView

### Community 227 - ".all_finished"
Cohesion: 0.11
Nodes (3): _Gate, TestBackgroundTasksAllFinished, TestViewModelBackgroundTasks

### Community 228 - "delivery/data/test_mapper.py"
Cohesion: 0.16
Nodes (9): DeliveriesMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentRowModel, SpyDeliveryRepository, _order(), TestDeliveriesMapper (+1 more)

### Community 230 - "UpdatesFooterView"
Cohesion: 0.09
Nodes (4): UpdateOfferModel, UpdatesController, UpdatesFooterView, _warning_palette()

### Community 232 - "_read_app_info"
Cohesion: 0.28
Nodes (4): _read_app_info(), _raw(), TestReadAppInfo, _use_file()

### Community 235 - "PaymentsRepository"
Cohesion: 0.08
Nodes (6): put_conversion(), PaymentsRepository, get_payments_pendent(), PaymentsService, _frame(), TestPaymentsRepository

### Community 237 - "test_background_tasks.py"
Cohesion: 0.25
Nodes (3): _AlwaysBusy, isolated_registry(), tasks()

### Community 281 - "BackendServer"
Cohesion: 0.08
Nodes (6): BackendServer, TestSheetRoute, delete_sheet(), server(), TestBackendServerUsageLog, UsageService

### Community 282 - "CacheStorage"
Cohesion: 0.05
Nodes (20): AppSession, CacheStorage, StorageKey, RemoveSheetAPI, clear_meta_credentials(), seed_meta_credentials(), seed_storage(), open_app_with() (+12 more)

### Community 283 - ".get_by_date"
Cohesion: 0.16
Nodes (3): get_deliveries(), to_response(), get_payments_pendent()

### Community 284 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 285 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 287 - ".save"
Cohesion: 0.08
Nodes (3): _extract_sheet_id(), TestCacheStorageDelete, TestCacheStorageSaveRetrieve

### Community 288 - "ProductRowModel"
Cohesion: 0.19
Nodes (5): ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts(), TestProductRowModel

### Community 289 - "TestUpdatesDataSourceFetchManifest"
Cohesion: 0.19
Nodes (3): _manifest(), TestUpdatesDataSourceFetchManifest, TestUpdatesDataSourceReadMetadata

### Community 290 - "ProductsSummaryModel"
Cohesion: 0.16
Nodes (5): ProductsSummaryModel, SummaryUseCase, SummaryController, SummaryViewModel, TestProductsSummaryModel

### Community 292 - "driver"
Cohesion: 0.17
Nodes (11): Antes e depois, Comandos, Dados reais, só para leitura, driver, Estrutura, Evidência: GIF, janelas de arquivo e antes e depois, Exemplo, GIF (+3 more)

### Community 293 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.22
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 294 - "write"
Cohesion: 0.29
Nodes (3): frame(), TestWrite, write()

### Community 297 - "compare"
Cohesion: 0.42
Nodes (3): save(), TestCompare, compare()

### Community 298 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 307 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2533 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **160 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `from_response`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `DriverError` (e.g. with `TestDriverPress` and `Calls`) actually correct?**
  _`DriverError` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `BackgroundTasks` connect `BackgroundTasks` to `ProductsSummaryModel`, `.all_finished`, `MetaConversionController`, `UpdatesFooterView`, `maria_cacau/features/home/sub_features/delivery/presentation/controller.py`, `ErrorModel`, `UpdatesViewModel`, `_Harness`, `AuthViewModel`, `screens/updates.py`, `maria_cacau/features/home/sub_features/delivery/domain/use_case.py`, `test_background_tasks.py`, `pytest`, `SheetsUseCase`, `screens/settings.py`, `viewmodel`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `UpdatesScreen` (e.g. with `download_ready()` and `failed_twice()`) actually correct?**
  _`UpdatesScreen` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05201636469900643 - nodes in this community are weakly interconnected._