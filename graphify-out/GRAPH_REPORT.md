# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 391 files · ~76,563 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 4877 nodes · 11307 edges · 285 communities (142 shown, 143 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1518 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ac8fca7a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- Reader
- maria_cacau/core/network/__init__.py
- .log
- .sheets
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
- maria_cacau/backend/utils/__init__.py
- SheetsUseCase
- bump
- MetaScreen
- call
- ProductRowModel
- GoogleSheetsDataSource
- DataSourceProtocol
- API
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- .test_first_setup_leaves_the_app_ready
- http_response
- ProductsScreen
- .test_by_day_groups_products_by_delivery_date
- _security.py
- shared/test_mapper.py
- test_client.py
- user_data
- source/controller.py
- _SheetsViewModel
- validate
- attributes
- AppEnvironment
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- StorageIndex
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- isolation.py
- bump
- list/schema.json
- AppCoordinator
- SheetsRepository
- SheetCreateView
- TestFetch
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SettingsScreen
- pytest
- settings
- .get_by_period
- connect
- TestNetworkErrors
- SheetFieldNotWritableError
- conversion/test_service.py
- GoogleSheetsDataSource
- CpfValidationView
- screens/settings.py
- BackendError
- from_response
- parametrize
- .find
- _sheets.py
- format_int
- AuthController
- SummaryViewModel
- PaymentsRepository
- SaveDialog
- policies
- .remove
- frozen_datetime
- CallSpy
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- OrderNotFoundError
- Maria Cacau — App
- deliveries/response/example.json
- maria_cacau/backend/utils/__init__.py
- BackendSpy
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
- MemoryKeyring
- maria_cacau/backend/data_source/_viewmodel.py
- conversion_order
- item/example.json
- address
- financial
- DeliveriesRepository
- shared/test_mapper.py
- OrderModel
- customer
- delivery
- receiver
- MetaConversionController
- _product
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- normalize_phone
- meta
- MetaConversionUseCase
- FileStorage
- OrderMapper
- maria_cacau/backend/features/auth/route.py
- TestOrderMapperProductsNote
- Backend
- RecordingVM
- settings/presentation/controller.py
- maria_cacau/app/coordinator.py
- .test_brazilian_currency
- TestUnitIsolationNetwork
- MainWindow
- SheetNormalizer
- _service
- TestSecurityStorageIndexedKeychainUnavailable
- TestOrderMapperDelivery
- AuthUseCase
- orders/test_service.py
- delete_sheet
- CacheStorage
- test_google_sheets.py
- FakeReply
- _service
- ProductsSummaryModel
- shared/test_report.py
- build_user_data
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
- `TestAppCoordinatorLaunch` --uses--> `AppCoordinator`  [INFERRED]
  tests/unit/app/test_coordinator.py → maria_cacau/app/coordinator.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (285 total, 143 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.07
Nodes (9): DeliveriesSummary, DeliveryModel, DeliveryViewData, CpfValidationSignals, DeliverySignals, SummarySignals, DeliveryUseCase, view_title() (+1 more)

### Community 2 - "environment.py"
Cohesion: 0.16
Nodes (4): _discard(), _resolve_data_dir(), TestEnvironmentDataDir, TestEnvironmentDiscard

### Community 3 - "SecurityStorage"
Cohesion: 0.08
Nodes (11): StorageLocation, SecurityStorage, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll, TestSecurityStorageDelete, TestSecurityStorageRetrieve (+3 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.06
Nodes (13): API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError (+5 more)

### Community 5 - "Reader"
Cohesion: 0.11
Nodes (5): api_error(), FakeResponse, Reader, TestHandleApi, read()

### Community 6 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.05
Nodes (18): clear_override(), configure(), get_client(), ErrorMessages, NetworkError, NetworkNotConfiguredError, json_response(), RecordingClient (+10 more)

### Community 7 - ".log"
Cohesion: 0.06
Nodes (9): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSLabel, asset(), DeliveryController, SummaryController (+1 more)

### Community 8 - ".sheets"
Cohesion: 0.25
Nodes (5): link(), _in_use_bar(), TestSheets, DialogAnswer, SheetRow

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "_SheetsSection"
Cohesion: 0.07
Nodes (4): SheetRowModel, _SecuritySection, _SheetFormCard, _SheetsSection

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.18
Nodes (13): format_brl(), ConversionOrderModel, ConversionRowModel, MetaStatus, _build_screen(), _data_row(), _data_rows(), _handled_text() (+5 more)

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
Cohesion: 0.08
Nodes (15): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error() (+7 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (10): DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel, SpyDeliveryRepository, _order() (+2 more)

### Community 41 - "SummaryView"
Cohesion: 0.15
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "normalize_date"
Cohesion: 0.08
Nodes (11): _is_valid_date(), _SheetsGuard, date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_ranges() (+3 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.05
Nodes (25): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+17 more)

### Community 66 - "test_keys.py"
Cohesion: 0.13
Nodes (6): _fresh_security(), TestStorageKeyLegacyCache, TestStorageKeyLegacySecurity, TestStorageKeyNames, _write_credential_file(), _write_index()

### Community 67 - "DayModel"
Cohesion: 0.19
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 68 - "SettingsController"
Cohesion: 0.08
Nodes (4): AuthViewModel, SettingsScreenModel, SettingsController, SettingsView

### Community 69 - "BackendSpy"
Cohesion: 0.07
Nodes (14): AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, service_account(), write_bytes(), write_json(), _nothing_saved() (+6 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 72 - "ErrorModel"
Cohesion: 0.05
Nodes (12): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+4 more)

### Community 73 - "test_server.py"
Cohesion: 0.13
Nodes (9): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper, TestDeliveriesService (+1 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.10
Nodes (11): PaymentCols, ProductCols, SheetCols, SheetTabs, PaymentsMapper, _meta_order(), _paid(), _Item (+3 more)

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
Nodes (14): MetaRepository, graph_error(), GraphResponse, PostSpy, configure(), post(), TestMetaRepositoryCredentials, TestMetaRepositoryErrors (+6 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.08
Nodes (11): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsUseCase, SettingsViewModel, seed_certificate(), _save_certificate() (+3 more)

### Community 80 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.19
Nodes (3): split_city_state(), strip_accents(), TestStripAccents

### Community 81 - "SheetsUseCase"
Cohesion: 0.10
Nodes (5): SheetsUseCase, SheetsViewModel, TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseQueries

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.08
Nodes (10): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+2 more)

### Community 84 - "call"
Cohesion: 0.07
Nodes (14): ConnectAuthAPI, DeliveriesAPI, DisconnectAuthAPI, PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI, AuthRepository, _extract_sheet_id() (+6 more)

### Community 85 - "ProductRowModel"
Cohesion: 0.16
Nodes (4): ProductRowModel, TestOrderModel, TestProductRowModel, TestProductsSummaryModel

### Community 88 - "API"
Cohesion: 0.06
Nodes (15): API, HTTPMethod, AppSession, ConnectAuthAPI, DisconnectAuthAPI, ConversionAPI, OrderAPI, RemoveSheetAPI (+7 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.10
Nodes (12): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, PaymentCols, ProductCols, SheetCols (+4 more)

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.10
Nodes (6): _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - ".test_first_setup_leaves_the_app_ready"
Cohesion: 0.15
Nodes (6): TestCertificate, TestSetup, write_certificate(), write_invalid_certificate(), Certificate, OpenDialog

### Community 94 - "http_response"
Cohesion: 0.07
Nodes (11): OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder (+3 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.17
Nodes (6): _offline(), TestProductsQuery, week_result(), TestProductsSum, TestAppStarts, ProductsScreen

### Community 96 - ".test_by_day_groups_products_by_delivery_date"
Cohesion: 0.18
Nodes (5): TestProductsTabs, DayGroup, _group_quantities(), OrderGroup, _quantity()

### Community 97 - "_security.py"
Cohesion: 0.11
Nodes (4): StorageEvent, StorageHandler, _to_location(), resolve()

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+2 more)

### Community 99 - "test_client.py"
Cohesion: 0.06
Nodes (12): Como funciona, HTTPClientContract, LocalClient, HTTPResponseError, NetworkEvent, track(), HTTPRequest, HTTPResponse (+4 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.10
Nodes (10): SidebarId, HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController (+2 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (6): SheetColumnNotFoundError, SheetWriteError, UnexpectedSheetStructureError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "validate"
Cohesion: 0.05
Nodes (22): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+14 more)

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "AppEnvironment"
Cohesion: 0.19
Nodes (3): AppEnvironment, _resolve_environment(), TestEnvironmentResolve

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.08
Nodes (9): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), ErrorModel (+1 more)

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.10
Nodes (7): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 109 - "StorageIndex"
Cohesion: 0.11
Nodes (5): StorageIndex, TestCacheStorageCleanAll, TestStorageIndexLoad, TestStorageIndexWrite, TestUnitIsolationIndexCreatedInside

### Community 110 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.13
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, Arquitetura, Delivery, Fluxo de erro, Fluxo principal, Responsabilidade das classes, ErrorMapper

### Community 112 - "isolation.py"
Cohesion: 0.05
Nodes (25): fail_next_connect(), fail_next_read(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events(), reset_meta_post() (+17 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (14): HTTPRequestError, StorageKey, _extract_sheet_id(), SheetsRepository, SheetModel, install_backend(), backend(), backend() (+6 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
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
Cohesion: 0.11
Nodes (5): FeatureEvents, DeliverySummaryModel, DeliveryController, DeliveryView, DeliveryViewModel

### Community 125 - "SettingsScreen"
Cohesion: 0.12
Nodes (3): SettingsId, method(), SettingsScreen

### Community 126 - "pytest"
Cohesion: 0.07
Nodes (8): DeliveriesId, MetaId, ProductsId, ProductsTab, StatusBarId, TestTimezone, isolated_state(), pytest_collection_modifyitems()

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "connect"
Cohesion: 0.07
Nodes (6): connect(), DSButton, DSGroupBox, DSLoadingHandler, DeliveryView, DSTextView

### Community 132 - "conversion/test_service.py"
Cohesion: 0.08
Nodes (14): put_conversion(), ConversionService, meta_error_response(), seed_meta_credentials(), SheetSpy, configured(), logged(), order() (+6 more)

### Community 134 - "CpfValidationView"
Cohesion: 0.08
Nodes (8): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), DSDateInput, DSTextInput, CpfValidationController, CpfValidationView, CpfValidationViewModel

### Community 135 - "screens/settings.py"
Cohesion: 0.08
Nodes (6): AuthSignals, DeliverySignals, MetaConversionSignals, SettingsSignals, SummarySignals, SheetsSignals

### Community 136 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "from_response"
Cohesion: 0.08
Nodes (16): OrdersSummaryAPI, path(), DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, SummaryRepository (+8 more)

### Community 140 - "_sheets.py"
Cohesion: 0.11
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "format_int"
Cohesion: 0.33
Nodes (3): format_int(), SummaryStatsModel, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 143 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 144 - "PaymentsRepository"
Cohesion: 0.11
Nodes (5): PaymentsRepository, get_payments_pendent(), PaymentsService, _frame(), TestPaymentsRepository

### Community 145 - "SaveDialog"
Cohesion: 0.11
Nodes (5): TestDeliveriesReport, TestProductsReport, SaveDialog, TestSaveTextFile, TestReportControllerMixinSave

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "frozen_datetime"
Cohesion: 0.06
Nodes (7): build_event(), event_id_from_order_number(), event_time_from_payment_date(), frozen_datetime(), TestBuildEvent, TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.06
Nodes (12): BackendServer, CallSpy, DataSourceStub, list_orders(), post_auth(), TestAuthRoute, get(), ready_data_source() (+4 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.09
Nodes (4): _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts

### Community 152 - "DeliveriesScreen"
Cohesion: 0.17
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "OrderNotFoundError"
Cohesion: 0.22
Nodes (3): get_order(), get_orders(), OrdersMapper

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.11
Nodes (5): DateFormat, to_datetime(), normalize_decimal(), TestToDatetime, TestNormalizeDecimal

### Community 157 - "BackendSpy"
Cohesion: 0.05
Nodes (16): AppInitUseCase, BackendSpy, seed_sheets(), backend(), TestAuthRepositoryClear, TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening, backend() (+8 more)

### Community 158 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.13
Nodes (10): OrdersSummaryAPI, ProductsSummaryModel, SummaryUseCase, SummaryController, SummaryViewModel, Arquitetura, Fluxo de erro, Fluxo principal (+2 more)

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.10
Nodes (11): override(), Services, failing(), json_response(), MockHTTPClient, raw_response(), RequestSignals, signals() (+3 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (5): NoticeLevel, screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 165 - "KeychainStorage"
Cohesion: 0.08
Nodes (5): KeychainStorage, _set_platform_backend(), BackendDouble, TestKeychainStorage, TestKeychainStoragePlatformChoice

### Community 166 - "test_setup.py"
Cohesion: 0.08
Nodes (14): pytest_collection_modifyitems(), dialog_guard(), expected_dialog(), declare(), guards(), reject_exec(), network_guard(), _press() (+6 more)

### Community 167 - "MockDataSource"
Cohesion: 0.15
Nodes (4): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

### Community 168 - "MetaConversionView"
Cohesion: 0.18
Nodes (3): ConversionNoticeModel, ConversionScreenModel, MetaConversionView

### Community 170 - "DeliveriesSummary"
Cohesion: 0.11
Nodes (13): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row() (+5 more)

### Community 178 - "test_address.py"
Cohesion: 0.12
Nodes (4): normalize_zip(), TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 179 - "MemoryKeyring"
Cohesion: 0.11
Nodes (4): MemoryKeyring, block_system_keychain(), refuse_system(), SystemKeychainBlocked

### Community 183 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.20
Nodes (3): handle_api(), _create_client(), track_api_usage()

### Community 184 - "conversion_order"
Cohesion: 0.11
Nodes (5): ConversionState, conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 190 - "OrderModel"
Cohesion: 0.15
Nodes (8): OrdersSummaryMapper, SummaryRepository, OrderModel, SpySummaryRepository, _payload(), TestOrdersSummaryMapper, TestSummaryUseCaseReport, TestSummaryUseCaseStats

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
Cohesion: 0.16
Nodes (3): MetaConversionUseCase, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 204 - "FileStorage"
Cohesion: 0.10
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.14
Nodes (3): connect(), disconnect(), AuthService

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 210 - "settings/presentation/controller.py"
Cohesion: 0.09
Nodes (4): _EventBus, FeatureEvents, FeatureEvents, StatusBarState

### Community 212 - "maria_cacau/app/coordinator.py"
Cohesion: 0.11
Nodes (6): CallCounter, launched(), run(), TestAppCoordinatorLaunch, TimerSpy, WindowSpy

### Community 227 - "_service"
Cohesion: 0.19
Nodes (3): _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 233 - "AuthUseCase"
Cohesion: 0.11
Nodes (5): AuthUseCase, TestAuthUseCaseClear, TestAuthUseCaseConfigure, TestAuthUseCaseConfigureOverExisting, TestAuthUseCaseConfigureRestoresSheet

### Community 281 - "delete_sheet"
Cohesion: 0.13
Nodes (3): delete_sheet(), TestBackendServerUsageLog, UsageService

### Community 282 - "CacheStorage"
Cohesion: 0.09
Nodes (5): CacheStorage, clear_meta_credentials(), TestCacheStorageDelete, TestCacheStorageRoot, TestCacheStorageSaveRetrieve

### Community 285 - "test_google_sheets.py"
Cohesion: 0.14
Nodes (6): SheetIdInvalidError, ClientFactorySpies, no_prewarm(), source(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 287 - "_service"
Cohesion: 0.18
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 288 - "ProductsSummaryModel"
Cohesion: 0.28
Nodes (3): _build_report(), _products_lines(), _to_sorted_counts()

### Community 290 - "shared/test_report.py"
Cohesion: 0.09
Nodes (6): save_text_file(), FeatureEvents, ReportControllerMixin, _ReportResult, _ReportView, _Event

### Community 295 - "build_user_data"
Cohesion: 0.36
Nodes (3): build_user_data(), _hash(), state_from_zip()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1770 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **143 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ProductsScreen` connect `ProductsScreen` to `.test_by_day_groups_products_by_delivery_date`, `source/controller.py`, `test_setup.py`, `.find`, `SaveDialog`, `DeliveriesScreen`, `.test_first_setup_leaves_the_app_ready`, `pytest`, `settings`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `call` to `AppCoordinator`, `from_response`, `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07195121951219512 - nodes in this community are weakly interconnected._