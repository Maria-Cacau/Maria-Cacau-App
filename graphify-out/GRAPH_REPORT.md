# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 391 files · ~76,095 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 4864 nodes · 11251 edges · 304 communities (148 shown, 156 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1506 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f6e07ced`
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
- PendentRowModel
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
- conversion/test_service.py
- ProductsScreen
- DSDialog
- _security.py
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
- app.py
- .get_by_period
- DeliveryView
- RecordingClient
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
- AuthUseCase
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- PaymentsRepository
- SaveDialog
- policies
- Delivery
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
- SummaryViewModel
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
- AppInitUseCase
- conversion/route.py
- HTTPResponse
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
- SettingsUseCase
- MetaConversionUseCase
- FileStorage
- UsageService
- orders/test_route.py
- TestOrderMapperProductsNote
- Backend
- _frame
- DSDateInput
- maria_cacau/app/coordinator.py
- .sheets
- SettingsController
- settings/presentation/controller.py
- HTTPRequest
- unexpected_error
- SheetNormalizer
- _service
- maria_cacau/backend/_server.py
- .keychain_unavailable
- .test_brazilian_currency
- .test_number_label
- test_numbers.py
- auth/domain/test_use_case.py
- TestUnitIsolationNetwork
- DSLabel
- _SheetFormCard
- orders/test_service.py
- test_server.py
- .save
- _SecuritySection
- CacheStorage
- test_google_sheets.py
- FakeReply
- _service
- ProductRowModel
- TestFetch
- faults.py
- TestAuthRoute
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- clean_config
- clean_config
- build_user_data
- _meta.py
- TestObservabilityFormat
- meta
- .test_open_with_certificate_and_no_sheet_shows_error_on_query
- signals
- TestTimezone

## God Nodes (most connected - your core abstractions)
1. `BackendSpy` - 94 edges
2. `SettingsScreen` - 86 edges
3. `SecurityStorage` - 70 edges
4. `ProductsScreen` - 68 edges
5. `MetaScreen` - 61 edges
6. `SheetModel` - 57 edges
7. `SheetsRepository` - 54 edges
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

## Communities (304 total, 156 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.15
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.09
Nodes (6): _discard(), _resolve_data_dir(), _resolve_environment(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 3 - "SecurityStorage"
Cohesion: 0.07
Nodes (13): resolve(), StorageLocation, SecurityStorage, _in_file(), _in_keychain(), _indexed(), TestSecurityStorageCleanAll, TestSecurityStorageDelete (+5 more)

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.09
Nodes (7): BackendServer, API, entity(), HTTPMethod, HTTPRequest, HTTPResponse, StorageHandler

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 7 - ".log"
Cohesion: 0.11
Nodes (4): connect(), DeliveryController, SummaryController, SummaryView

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
Cohesion: 0.09
Nodes (5): SheetBuilder, grid(), TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.19
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.11
Nodes (10): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody (+2 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "PendentRowModel"
Cohesion: 0.19
Nodes (7): DeliveriesMapper, PaymentsMapper, DeliveryCount, PendentRowModel, _order(), TestDeliveriesMapper, TestPaymentsMapper

### Community 41 - "SummaryView"
Cohesion: 0.15
Nodes (5): ProductsSummaryModel, _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "normalize_date"
Cohesion: 0.08
Nodes (10): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_ranges(), TestDateRange (+2 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.07
Nodes (21): ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError (+13 more)

### Community 66 - "CacheStorage"
Cohesion: 0.07
Nodes (12): CacheStorage, StorageKey, clear_meta_credentials(), seed_meta_credentials(), seed_storage(), TestCacheStorageCleanAll, _fresh_security(), TestStorageKeyLegacyCache (+4 more)

### Community 67 - "_make_day_group"
Cohesion: 0.23
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 69 - "BackendSpy"
Cohesion: 0.07
Nodes (15): AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, BackendSpy, service_account(), write_json(), _nothing_saved() (+7 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 72 - "ErrorModel"
Cohesion: 0.05
Nodes (11): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel, FeatureEvents (+3 more)

### Community 73 - "test_server.py"
Cohesion: 0.09
Nodes (10): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesRepository, _service() (+2 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.10
Nodes (13): PaymentCols, ProductCols, SheetCols, SheetTabs, event_id_from_order_number(), normalize_decimal(), _meta_order(), _paid() (+5 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/core/observability.py"
Cohesion: 0.09
Nodes (7): _Observability, FeatureEvents, SummaryController, ReportControllerMixin, _ReportResult, _ReportView, Event

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "MetaRepository"
Cohesion: 0.06
Nodes (14): MetaRepository, graph_error(), GraphResponse, PostSpy, configure(), post(), TestMetaRepositoryCredentials, TestMetaRepositoryErrors (+6 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.12
Nodes (7): CertificateModel, CertificateRowModel, LinkCheck, SettingsUseCase, _save_certificate(), TestSettingsUseCaseCertificate, TestSettingsUseCaseSheets

### Community 80 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.18
Nodes (3): split_city_state(), strip_accents(), TestStripAccents

### Community 81 - "SheetsUseCase"
Cohesion: 0.11
Nodes (7): SheetsUseCase, _in_use(), TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseRemove, TestSheetsUseCaseRename, TestSheetsUseCaseSelect

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.10
Nodes (7): sent_label(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField, MetaScreen

### Community 84 - "call"
Cohesion: 0.16
Nodes (4): ConnectAuthAPI, AuthRepository, AppInitUseCase, call()

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (6): GoogleSheetsDataSource, numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder

### Community 88 - "meta_conversion/data/repository.py"
Cohesion: 0.08
Nodes (5): API, ConnectAuthAPI, ConversionAPI, OrderAPI, SaveAPI

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.10
Nodes (11): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, PaymentCols, ProductCols, SheetCols (+3 more)

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.09
Nodes (6): DeliveriesRepository, _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.12
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - ".test_first_setup_leaves_the_app_ready"
Cohesion: 0.16
Nodes (6): TestCertificate, TestSetup, write_certificate(), write_invalid_certificate(), Certificate, OpenDialog

### Community 94 - "conversion/test_service.py"
Cohesion: 0.14
Nodes (18): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+10 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.09
Nodes (12): ProductsTab, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, DayGroup (+4 more)

### Community 96 - "DSDialog"
Cohesion: 0.10
Nodes (6): DSDialog, DSDialogIcon, DSDialogModel, asset(), AuthController, AuthViewModel

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.16
Nodes (12): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+4 more)

### Community 99 - "test_client.py"
Cohesion: 0.08
Nodes (8): HTTPClientContract, LocalClient, NetworkEvent, track(), FailingClient, ClockStub, TestLocalClient, TestLocalClientLog

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.10
Nodes (8): HomeController, HomeFeaturesModel, HomeView, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items(), SidebarView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (4): SheetColumnNotFoundError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "validate"
Cohesion: 0.08
Nodes (4): validate(), sheet_order(), TestValidateContact, TestValidateTotal

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "json"
Cohesion: 0.08
Nodes (11): OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper, TestMetaConversionRepositoryErrors, TestMetaConversionRepositoryGetOrder (+3 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.11
Nodes (8): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.10
Nodes (7): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 109 - "StorageIndex"
Cohesion: 0.11
Nodes (6): StorageIndex, _to_location(), TestStorageIndexLoad, TestStorageIndexWrite, _module_storage(), TestUnitIsolationIndexCreatedInside

### Community 110 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.14
Nodes (11): format_brl(), CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase (+3 more)

### Community 112 - "isolation.py"
Cohesion: 0.09
Nodes (13): fail_next_read(), reset_faults(), fail_next_meta_post(), reset_meta_post(), _data_files(), _data_source_state(), isolated_state(), _replace_data_files() (+5 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "AppCoordinator"
Cohesion: 0.12
Nodes (5): AppCoordinator, MenuHandler, MainWindow, main(), AuthView

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (16): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, seed_sheets(), _saved(), TestSheetsRepositoryActiveAtOpening (+8 more)

### Community 118 - "from_response"
Cohesion: 0.15
Nodes (11): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, OrderDetail, ProductCount (+3 more)

### Community 119 - "unexpected_error"
Cohesion: 0.13
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.09
Nodes (6): http_error(), DeliveriesAPI, PaymentsPendentAPI, ErrorMapper, failure(), TestErrorMapperFromResponse

### Community 125 - "SettingsScreen"
Cohesion: 0.09
Nodes (4): SettingsId, empty_app(), settings(), SettingsScreen

### Community 126 - "pytest"
Cohesion: 0.08
Nodes (3): payment_label(), today(), isolated_state()

### Community 127 - "app.py"
Cohesion: 0.13
Nodes (7): AppSession, DisconnectAuthAPI, find_main_window(), main_window(), open_app_with(), reopen_app(), restore_standard_state()

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 130 - "RecordingClient"
Cohesion: 0.05
Nodes (18): clear_override(), configure(), get_client(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError (+10 more)

### Community 131 - "NetworkError"
Cohesion: 0.09
Nodes (9): ErrorModel, clear_override(), configure(), get_client(), override(), HTTPRequestError, HTTPResponseError, NetworkError (+1 more)

### Community 132 - "conversion/test_service.py"
Cohesion: 0.08
Nodes (12): put_conversion(), ConversionService, meta_error_response(), SheetSpy, configured(), logged(), order(), sheet() (+4 more)

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.11
Nodes (6): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel

### Community 135 - "screens/settings.py"
Cohesion: 0.08
Nodes (11): DeliveriesId, MetaId, ProductsId, SidebarId, StatusBarId, DeliverySignals, MetaConversionSignals, SettingsSignals (+3 more)

### Community 136 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.10
Nodes (8): DeliveriesAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository, NoCachedCredentialsError

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 139 - ".find"
Cohesion: 0.08
Nodes (3): method(), ReportScreen, Screen

### Community 140 - "_sheets.py"
Cohesion: 0.10
Nodes (8): raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "format_int"
Cohesion: 0.22
Nodes (4): format_int(), SummaryStatsModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.09
Nodes (6): CpfValidationSignals, DeliverySignals, SummarySignals, view_title(), _products_lines(), SummaryViewModel

### Community 144 - "PaymentsRepository"
Cohesion: 0.11
Nodes (5): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, TestPaymentsMapper

### Community 145 - "SaveDialog"
Cohesion: 0.09
Nodes (6): save_text_file(), TestDeliveriesReport, TestProductsReport, SaveDialog, TestSaveTextFile, TestReportControllerMixinSave

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 148 - "frozen_datetime"
Cohesion: 0.07
Nodes (5): build_event(), event_time_from_payment_date(), frozen_datetime(), TestBuildEvent, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.12
Nodes (6): CallSpy, get(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.08
Nodes (9): OrderModel, SummaryUseCase, SpySummaryRepository, _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport (+1 more)

### Community 152 - "DeliveriesScreen"
Cohesion: 0.16
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 153 - "OrderNotFoundError"
Cohesion: 0.17
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, TestOrdersMapper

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
Cohesion: 0.12
Nodes (8): install_backend(), seed_certificate(), write_bytes(), backend(), backend(), backend(), backend(), backend()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.07
Nodes (5): _products(), _row(), TestOrderMapperDelivery, TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.11
Nodes (13): override(), Services, OrdersRepository, SummaryRepository, failing(), json_response(), MockHTTPClient, raw_response() (+5 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (5): NoticeLevel, screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 165 - "KeychainStorage"
Cohesion: 0.10
Nodes (4): KeychainStorage, _set_platform_backend(), TestKeychainStorage, TestKeychainStoragePlatformChoice

### Community 166 - "test_setup.py"
Cohesion: 0.08
Nodes (15): pytest_collection_modifyitems(), dialog_guard(), DialogAnswer, expected_dialog(), declare(), guards(), reject_exec(), network_guard() (+7 more)

### Community 167 - "MockDataSource"
Cohesion: 0.14
Nodes (4): MockDataSource, TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

### Community 170 - "DeliveriesSummary"
Cohesion: 0.13
Nodes (7): DeliveriesSummary, SpyDeliveryRepository, _pendent(), _run(), _summary(), TestDeliveryUseCaseReport, TestDeliveryUseCaseSummary

### Community 178 - "test_address.py"
Cohesion: 0.12
Nodes (4): normalize_zip(), TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 179 - "test_isolation.py"
Cohesion: 0.06
Nodes (10): MemoryKeyring, block_system_keychain(), refuse_system(), SystemKeychainBlocked, TestCacheStorageDelete, TestCacheStorageRoot, BackendDouble, _nested_storage() (+2 more)

### Community 183 - "test_sheet_failures.py"
Cohesion: 0.12
Nodes (6): handle_api(), _create_client(), track_api_usage(), AppEvent, RecordingVM, TestPeriodWithSpaces

### Community 184 - "conversion_order"
Cohesion: 0.10
Nodes (7): ConversionState, days_ago(), conversion_order(), TestValidateAgreesWithFront, TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState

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
Cohesion: 0.13
Nodes (3): AppInitUseCase, TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening

### Community 189 - "conversion/route.py"
Cohesion: 0.18
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 190 - "HTTPResponse"
Cohesion: 0.07
Nodes (10): HTTPResponse, OrdersSummaryAPI, OrdersSummaryMapper, Arquitetura, Fluxo de erro, Fluxo principal, Responsabilidade das classes, Summary (+2 more)

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 194 - "MetaConversionController"
Cohesion: 0.13
Nodes (3): ConversionScreenModel, MetaConversionController, MetaConversionViewModel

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

### Community 203 - "MetaConversionUseCase"
Cohesion: 0.18
Nodes (3): MetaConversionUseCase, TestMetaConversionUseCaseSend, TestMetaConversionUseCaseShopDay

### Community 204 - "FileStorage"
Cohesion: 0.10
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 206 - "orders/test_route.py"
Cohesion: 0.10
Nodes (6): connect(), disconnect(), AuthService, HTTPMethod, DataSourceStub, ready_data_source()

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 212 - "maria_cacau/app/coordinator.py"
Cohesion: 0.11
Nodes (5): CallCounter, launched(), run(), TestAppCoordinatorLaunch, WindowSpy

### Community 213 - ".sheets"
Cohesion: 0.23
Nodes (4): link(), _in_use_bar(), TestSheets, SheetRow

### Community 214 - "SettingsController"
Cohesion: 0.12
Nodes (3): SettingsScreenModel, SettingsController, SettingsViewModel

### Community 222 - "settings/presentation/controller.py"
Cohesion: 0.12
Nodes (5): _EventBus, FeatureEvents, AuthSignals, AuthViewModel, FeatureEvents

### Community 223 - "HTTPRequest"
Cohesion: 0.14
Nodes (7): Como funciona, BackendServer, HTTPRequest, list_orders(), TestSheetRoute, delete_sheet(), TestBackendServerBridge

### Community 228 - "maria_cacau/backend/_server.py"
Cohesion: 0.22
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 233 - "auth/domain/test_use_case.py"
Cohesion: 0.14
Nodes (4): AuthUseCase, TestAuthUseCaseClear, TestAuthUseCaseConfigure, TestAuthUseCaseConfigureOverExisting

### Community 281 - "test_server.py"
Cohesion: 0.13
Nodes (4): ApiQuotaExceededError, SheetNotFoundError, server(), TestBackendServerErrors

### Community 285 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 287 - "_service"
Cohesion: 0.20
Nodes (4): _row(), _service(), TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 288 - "ProductRowModel"
Cohesion: 0.19
Nodes (5): ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts(), TestProductRowModel

### Community 290 - "faults.py"
Cohesion: 0.20
Nodes (5): fail_next_connect(), connect_fault(), meta_events(), meta_fault(), sheet_fault()

### Community 292 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.22
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 295 - "build_user_data"
Cohesion: 0.29
Nodes (3): build_user_data(), _hash(), state_from_zip()

### Community 296 - "_meta.py"
Cohesion: 0.29
Nodes (3): fake_meta_post(), _FakeResponse, received_meta_events()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1767 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **156 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SettingsScreen` connect `SettingsScreen` to `SettingsView`, `screens/settings.py`, `.test_open_with_certificate_and_no_sheet_shows_error_on_query`, `.find`, `.sheets`, `.test_first_setup_leaves_the_app_ready`, `pytest`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 25 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `ProductsScreen` connect `ProductsScreen` to `test_setup.py`, `screens/settings.py`, `.test_open_with_certificate_and_no_sheet_shows_error_on_query`, `.find`, `SaveDialog`, `SettingsScreen`, `DeliveriesScreen`, `.test_first_setup_leaves_the_app_ready`, `pytest`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._