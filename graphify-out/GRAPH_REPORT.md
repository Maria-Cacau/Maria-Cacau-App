# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 407 files · ~78,647 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 4993 nodes · 11598 edges · 289 communities (147 shown, 142 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1561 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85158e94`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- HTTPRequest
- maria_cacau/core/network/__init__.py
- .log
- conversion/test_service.py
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
- CacheStorage
- SummaryView
- test_utils.py
- maria_cacau/backend/data_source/errors/_errors.py
- test_keys.py
- DayModel
- SettingsController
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
- build_user_data
- SheetsUseCase
- bump
- MetaScreen
- call
- .test_number_label
- GoogleSheetsDataSource
- DataSourceProtocol
- API
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- ReleaseModel
- http_response
- ProductsScreen
- .test_by_day_groups_products_by_delivery_date
- _security.py
- shared/test_mapper.py
- maria_cacau/core/network/__init__.py
- user_data
- source/controller.py
- updates/presentation/viewmodel.py
- validate
- attributes
- UpdatesViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- StorageIndex
- Delivery
- isolation.py
- bump
- list/schema.json
- SheetsRepository
- SheetsRepository
- connect
- DSButton
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SettingsScreen
- TestTimezone
- .test_open_with_certificate_and_no_sheet_shows_error_on_query
- .get_by_period
- DeliveryView
- CacheStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- conversion/test_service.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- BackendError
- from_response
- parametrize
- data_source.py
- _sheets.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- AuthController
- SummaryViewModel
- PaymentsRepository
- SaveDialog
- policies
- TestBuildEvent
- frozen_datetime
- CallSpy
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- orders/route.py
- Maria Cacau — App
- deliveries/response/example.json
- maria_cacau/backend/utils/__init__.py
- sheets/data/test_repository.py
- DSDialog
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- screen_of
- TestBuildUserData
- sheet/test_route.py
- pytest
- MockDataSource
- MetaConversionView
- DeliveriesSummary
- maria-cacau
- test_address.py
- MemoryKeyring
- _usage.py
- conversion_order
- item/example.json
- address
- financial
- DeliveriesRepository
- shared/test_mapper.py
- ProductRowModel
- customer
- delivery
- receiver
- TestAuthRoute
- _product
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- normalize_phone
- meta
- _frame
- MetaConversionUseCase
- FileStorage
- OrderMapper
- maria_cacau/backend/features/auth/route.py
- TestOrderMapperProductsNote
- Backend
- UpdatesRepository
- screens/meta.py
- maria_cacau/app/coordinator.py
- .test_brazilian_currency
- TestUnitIsolationNetwork
- app_info.py
- MainWindow
- SheetNormalizer
- storage/handler.py
- DSDateInput
- TestSecurityStorageIndexedKeychainUnavailable
- DSComboBox
- TestOrderMapperDelivery
- DSLabel
- AuthUseCase
- meta_conversion/domain/events.py
- delete_sheet
- CacheStorage
- test_google_sheets.py
- FakeReply
- ProductsSummaryModel
- shared/test_report.py
- signals

## God Nodes (most connected - your core abstractions)
1. `BackendSpy` - 98 edges
2. `SettingsScreen` - 87 edges
3. `SecurityStorage` - 70 edges
4. `ProductsScreen` - 68 edges
5. `MetaScreen` - 61 edges
6. `SheetsRepository` - 57 edges
7. `SheetModel` - 57 edges
8. `CacheStorage` - 55 edges
9. `HTTPResponse` - 52 edges
10. `AuthRepository` - 52 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `_tracked_init()` --uses--> `StorageIndex`  [INFERRED]
  tests/support/isolation.py → maria_cacau/core/storage/_index.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py
- `TestAuthRoute` --uses--> `BackendServer`  [INFERRED]
  tests/unit/backend/features/auth/test_route.py → maria_cacau/backend/_server.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (289 total, 142 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.08
Nodes (10): AppEnvironment, _discard(), _resolve_data_dir(), _resolve_environment(), _set_platform_backend(), BackendDouble, TestKeychainStoragePlatformChoice, TestEnvironmentDataDir (+2 more)

### Community 3 - "SecurityStorage"
Cohesion: 0.08
Nodes (10): StorageLocation, SecurityStorage, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll, TestSecurityStorageDelete, TestSecurityStorageRetrieve (+2 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.07
Nodes (12): API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError (+4 more)

### Community 5 - "HTTPRequest"
Cohesion: 0.10
Nodes (7): SheetNotFoundError, Como funciona, BackendServer, HTTPRequest, TestSheetRoute, delete_sheet(), TestBackendServerErrors

### Community 6 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.04
Nodes (21): LocalClient, clear_override(), configure(), get_client(), ErrorMessages, NetworkNotConfiguredError, FailingClient, json_response() (+13 more)

### Community 7 - ".log"
Cohesion: 0.10
Nodes (4): _Observability, DeliveryController, SummaryController, SummaryView

### Community 8 - "conversion/test_service.py"
Cohesion: 0.15
Nodes (9): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, ZeroTotalError, _Credentials, _post() (+1 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "_SheetsSection"
Cohesion: 0.07
Nodes (3): _SecuritySection, _SheetFormCard, _SheetsSection

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.15
Nodes (15): format_brl(), ConversionOrderModel, ConversionRowModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row() (+7 more)

### Community 13 - "Enum"
Cohesion: 0.17
Nodes (6): DSButtonState, AppEvent, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.06
Nodes (7): FailingWriteWorksheet, SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.10
Nodes (11): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), start_usage_tracking() (+3 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "CacheStorage"
Cohesion: 0.11
Nodes (8): CacheStorage, clear_meta_credentials(), seed_meta_credentials(), seed_storage(), restore_standard_state(), configured(), TestCacheStorageCleanAll, TestCacheStorageRoot

### Community 41 - "SummaryView"
Cohesion: 0.19
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "test_utils.py"
Cohesion: 0.13
Nodes (4): to_ranges(), TestDateRange, TestNormalizeDate, TestToRanges

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.04
Nodes (33): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+25 more)

### Community 66 - "test_keys.py"
Cohesion: 0.10
Nodes (7): _fresh_security(), TestStorageKeyLegacyCache, TestStorageKeyLegacyConsumer, TestStorageKeyLegacySecurity, TestStorageKeyNames, _write_credential_file(), _write_index()

### Community 67 - "DayModel"
Cohesion: 0.23
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 68 - "SettingsController"
Cohesion: 0.06
Nodes (7): FeatureEvents, AuthSignals, AuthViewModel, SettingsSignals, SettingsController, SettingsView, FeatureEvents

### Community 69 - "BackendSpy"
Cohesion: 0.06
Nodes (16): ConnectAuthAPI, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, BackendSpy, service_account(), write_json() (+8 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 72 - "ErrorModel"
Cohesion: 0.06
Nodes (11): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+3 more)

### Community 73 - "test_server.py"
Cohesion: 0.13
Nodes (9): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper, TestDeliveriesService (+1 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.08
Nodes (12): PaymentCols, ProductCols, SheetCols, SheetTabs, _meta_order(), _paid(), _Item, _money() (+4 more)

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
Nodes (13): MetaRepository, graph_error(), GraphResponse, PostSpy, configure(), post(), TestMetaRepositoryCredentials, TestMetaRepositoryErrors (+5 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.08
Nodes (12): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel (+4 more)

### Community 80 - "build_user_data"
Cohesion: 0.17
Nodes (6): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), strip_accents()

### Community 81 - "SheetsUseCase"
Cohesion: 0.08
Nodes (11): SheetModel, SheetsUseCase, SheetsViewModel, backend(), _in_use(), TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseQueries (+3 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.07
Nodes (11): meta_error_response(), payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend (+3 more)

### Community 84 - "call"
Cohesion: 0.14
Nodes (7): ConnectAuthAPI, DeliveriesAPI, DisconnectAuthAPI, PaymentsPendentAPI, AuthRepository, OrdersRepository, call()

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.09
Nodes (8): GoogleSheetsDataSource, numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder, RecordingVM, TestPeriodWithSpaces

### Community 88 - "API"
Cohesion: 0.06
Nodes (12): API, DeliveriesAPI, PaymentsPendentAPI, ConversionAPI, OrderAPI, OrdersSummaryAPI, Arquitetura, Fluxo de erro (+4 more)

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
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "ReleaseModel"
Cohesion: 0.15
Nodes (3): UpdatesDataSource, UpdateVerificationError, ReleaseModel

### Community 94 - "http_response"
Cohesion: 0.08
Nodes (11): OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder (+3 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.11
Nodes (8): _offline(), TestProductsQuery, TestProductsReport, week_result(), TestProductsSum, TestAppStarts, ProductsScreen, _quantity()

### Community 96 - ".test_by_day_groups_products_by_delivery_date"
Cohesion: 0.18
Nodes (5): ProductsTab, TestProductsTabs, DayGroup, _group_quantities(), OrderGroup

### Community 97 - "_security.py"
Cohesion: 0.13
Nodes (3): StorageEvent, StorageHandler, resolve()

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+2 more)

### Community 99 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.06
Nodes (6): HTTPClientContract, NetworkError, NetworkEvent, track(), HTTPResponse, TestNetworkErrors

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.11
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+1 more)

### Community 102 - "updates/presentation/viewmodel.py"
Cohesion: 0.14
Nodes (5): UpdateCancelledError, UpdateError, FeatureEvents, InstallUpdateUseCase, UpdatesUseCase

### Community 103 - "validate"
Cohesion: 0.06
Nodes (15): NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, validate(), days_ago(), frozen_datetime(), sheet_order() (+7 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "UpdatesViewModel"
Cohesion: 0.15
Nodes (3): UpdateStatusModel, UpdatesViewModel, on_progress()

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (7): DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), ErrorModel, get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.13
Nodes (4): ConversionEvent, SheetStatus, ConversionRepository, TestConversionRepositoryMark

### Community 109 - "StorageIndex"
Cohesion: 0.11
Nodes (5): StorageIndex, _to_location(), TestStorageIndexLoad, TestStorageIndexWrite, TestUnitIsolationIndexCreatedInside

### Community 110 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 112 - "isolation.py"
Cohesion: 0.06
Nodes (23): AppSession, fail_next_connect(), fail_next_read(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events() (+15 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (13): SelectSheetAPI, _extract_sheet_id(), SheetsRepository, seed_sheets(), _saved(), TestSheetsRepositoryActiveAtOpening, TestSheetsRepositoryBackendFailure, TestSheetsRepositoryConnect (+5 more)

### Community 117 - "connect"
Cohesion: 0.12
Nodes (4): connect(), CpfValidationController, CpfValidationView, SheetCreateView

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.14
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 121 - "AppCoordinator"
Cohesion: 0.16
Nodes (3): AppCoordinator, MainWindow, BackendServer

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.15
Nodes (4): HTTPResponseError, ErrorMapper, failure(), TestErrorMapperFromResponse

### Community 125 - "SettingsScreen"
Cohesion: 0.05
Nodes (13): link(), TestCertificate, TestSetup, _in_use_bar(), TestSheets, method(), ReportScreen, Screen (+5 more)

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 131 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.17
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 132 - "conversion/test_service.py"
Cohesion: 0.09
Nodes (10): ConversionService, SheetSpy, logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent, TestConversionServiceMetaErrors (+2 more)

### Community 133 - "GoogleSheetsDataSource"
Cohesion: 0.10
Nodes (8): GoogleSheetsDataSource, _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), _SheetsViewModel

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.11
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 135 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.19
Nodes (3): FeatureEvents, DeliverySignals, DeliveryController

### Community 136 - "BackendError"
Cohesion: 0.17
Nodes (8): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, BackendError, generic_mapper(), translate()

### Community 137 - "from_response"
Cohesion: 0.13
Nodes (11): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, OrderDetail (+3 more)

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 139 - "data_source.py"
Cohesion: 0.19
Nodes (3): _parse_release(), parse_version(), UpdateState

### Community 140 - "_sheets.py"
Cohesion: 0.13
Nodes (7): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim()

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.15
Nodes (5): format_int(), ProductsSummaryModel, SummaryStatsModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.08
Nodes (5): AuthUseCase, AuthController, AuthView, view_title(), AuthViewModel

### Community 143 - "SummaryViewModel"
Cohesion: 0.36
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 144 - "PaymentsRepository"
Cohesion: 0.08
Nodes (7): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 145 - "SaveDialog"
Cohesion: 0.10
Nodes (5): save_text_file(), TestDeliveriesReport, SaveDialog, TestSaveTextFile, TestReportControllerMixinSave

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "frozen_datetime"
Cohesion: 0.11
Nodes (5): build_event(), event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.09
Nodes (9): HTTPMethod, CallSpy, DataSourceStub, get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute (+1 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.08
Nodes (9): OrderModel, SummaryUseCase, SpySummaryRepository, _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport (+1 more)

### Community 152 - "DeliveriesScreen"
Cohesion: 0.15
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "orders/route.py"
Cohesion: 0.17
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, put_conversion()

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.06
Nodes (8): OrdersRepository, OrdersService, DateFormat, to_datetime(), normalize_decimal(), TestToDatetime, TestNormalizeDecimal, TestStripAccents

### Community 157 - "sheets/data/test_repository.py"
Cohesion: 0.08
Nodes (9): AppInitUseCase, RemoveSheetAPI, install_backend(), seed_certificate(), backend(), backend(), TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening (+1 more)

### Community 158 - "DSDialog"
Cohesion: 0.21
Nodes (3): DSDialog, DSDialogIcon, DSDialogModel

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.09
Nodes (14): override(), HTTPRequestError, Services, OrdersRepository, SummaryRepository, failing(), json_response(), MockHTTPClient (+6 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (4): screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 165 - "sheet/test_route.py"
Cohesion: 0.21
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 166 - "pytest"
Cohesion: 0.04
Nodes (24): empty_app(), pytest_collection_modifyitems(), find_main_window(), main_window(), open_app_with(), reopen_app(), write_certificate(), write_invalid_certificate() (+16 more)

### Community 167 - "MockDataSource"
Cohesion: 0.09
Nodes (9): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber (+1 more)

### Community 168 - "MetaConversionView"
Cohesion: 0.12
Nodes (4): ConversionNoticeModel, ConversionScreenModel, MetaConversionController, MetaConversionView

### Community 170 - "DeliveriesSummary"
Cohesion: 0.06
Nodes (25): DeliveriesMapper, PaymentsMapper, CarrierRowModel, DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryStatsModel, DeliverySummaryModel (+17 more)

### Community 178 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 179 - "MemoryKeyring"
Cohesion: 0.07
Nodes (7): MemoryKeyring, block_system_keychain(), refuse_system(), SystemKeychainBlocked, _module_storage(), TestUnitIsolationFixture, TestUnitIsolationKeychain

### Community 183 - "_usage.py"
Cohesion: 0.29
Nodes (3): ApiUsage, start_api_usage(), track_api_usage()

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

### Community 190 - "ProductRowModel"
Cohesion: 0.17
Nodes (5): OrdersSummaryMapper, ProductRowModel, _payload(), TestOrdersSummaryMapper, TestProductRowModel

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
Cohesion: 0.09
Nodes (6): SpyReportView, _Controller, setup(), _Setup, TestReportControllerMixinClearAndError, TestReportControllerMixinCopy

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

### Community 203 - "MetaConversionUseCase"
Cohesion: 0.12
Nodes (4): MetaConversionUseCase, MetaConversionViewModel, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 204 - "FileStorage"
Cohesion: 0.05
Nodes (6): FileStorage, KeychainStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve, TestKeychainStorage

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.17
Nodes (3): connect(), disconnect(), AuthService

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 210 - "screens/meta.py"
Cohesion: 0.08
Nodes (10): _EventBus, DeliveriesId, MetaId, ProductsId, SettingsId, SidebarId, StatusBarId, MetaConversionSignals (+2 more)

### Community 212 - "maria_cacau/app/coordinator.py"
Cohesion: 0.08
Nodes (8): AppCoordinator, main(), CallCounter, launched(), run(), TestAppCoordinatorLaunch, TimerSpy, WindowSpy

### Community 222 - "app_info.py"
Cohesion: 0.24
Nodes (4): AppChannel, AppInfo, _read_app_info(), asset()

### Community 229 - "TestSecurityStorageIndexedKeychainUnavailable"
Cohesion: 0.16
Nodes (3): TestSecurityStorageIndexedKeychainUnavailable, TestSecurityStorageWithoutKeychain, fail()

### Community 233 - "AuthUseCase"
Cohesion: 0.10
Nodes (7): AuthUseCase, write_bytes(), backend(), TestAuthUseCaseClear, TestAuthUseCaseConfigure, TestAuthUseCaseConfigureOverExisting, TestAuthUseCaseConfigureRestoresSheet

### Community 281 - "delete_sheet"
Cohesion: 0.12
Nodes (5): current_api_usage(), log_usage(), server(), TestBackendServerUsageLog, UsageService

### Community 282 - "CacheStorage"
Cohesion: 0.09
Nodes (3): DisconnectAuthAPI, TestCacheStorageDelete, TestCacheStorageSaveRetrieve

### Community 285 - "test_google_sheets.py"
Cohesion: 0.13
Nodes (6): SheetIdInvalidError, _create_client(), ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 288 - "ProductsSummaryModel"
Cohesion: 0.28
Nodes (3): _build_report(), _products_lines(), _to_sorted_counts()

### Community 290 - "shared/test_report.py"
Cohesion: 0.08
Nodes (7): FeatureEvents, SummarySignals, SummaryController, SummaryViewModel, ReportControllerMixin, _ReportResult, _ReportView

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1808 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **142 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetaScreen` connect `MetaScreen` to `source/controller.py`, `conversion/test_service.py`, `MetaConversionView`, `screens/meta.py`, `SettingsScreen`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `call` to `AppCoordinator`, `SheetsRepository`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12987012987012986 - nodes in this community are weakly interconnected._