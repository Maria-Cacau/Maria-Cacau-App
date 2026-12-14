# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 414 files · ~81,236 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 5108 nodes · 11928 edges · 306 communities (148 shown, 158 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 1610 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `84c5c76c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- SecurityStorage
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- BackgroundTasks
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
- StorageHandler
- SummaryView
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/backend/data_source/errors/_errors.py
- test_keys.py
- DayModel
- SettingsController
- BackendSpy
- app-ci.yml
- test_response.py
- ErrorModel
- pytest
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- maria_cacau/core/observability.py
- clear-cache
- TestMetaRepositoryErrors
- settings/domain/test_use_case.py
- maria_cacau/backend/utils/__init__.py
- SheetsUseCase
- bump
- MetaScreen
- call
- .test_number_label
- GoogleSheetsDataSource
- DataSourceProtocol
- AppEnvironment
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- ReleaseModel
- http_response
- ProductsScreen
- .day_groups
- StorageLocation
- shared/test_mapper.py
- HTTPResponse
- user_data
- source/controller.py
- updates/presentation/viewmodel.py
- validate
- attributes
- UpdatesViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/events.py
- StorageIndex
- Delivery
- reset_meta_post
- bump
- list/schema.json
- _SheetsViewModel
- SheetsRepository
- SheetCreateView
- .find
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SettingsScreen
- to_datetime
- settings
- .get_by_period
- DeliveryView
- UpdateStatusModel
- settings/presentation/controller.py
- conversion/test_service.py
- GoogleSheetsDataSource
- CpfValidationView
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- BackendError
- from_response
- parametrize
- updates/presentation/viewmodel.py
- _sheets.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- AuthController
- .sheets
- PaymentsRepository
- SaveDialog
- policies
- products.py
- frozen_datetime
- CallSpy
- pull_request_template.md
- OrderModel
- DeliveriesScreen
- OrdersMapper
- Maria Cacau — App
- deliveries/response/example.json
- OrdersRepository
- AppInitUseCase
- meta/test_repository.py
- payments/response/example.json
- _row
- reports.py
- HomeFeaturesModel
- screen_of
- TestBuildUserData
- sheet/test_route.py
- pathlib
- MockDataSource
- MetaConversionView
- reports.py
- maria-cacau
- test_address.py
- MemoryKeyring
- PostSpy
- conversion_order
- item/example.json
- address
- financial
- orders/test_repository.py
- shared/test_mapper.py
- ProductRowModel
- customer
- delivery
- receiver
- .test_first_setup_leaves_the_app_ready
- _product
- shared/test_report.py
- customization
- item/schema.json
- list/example.json
- normalize_phone
- meta
- _frame
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- FileStorage
- OrderMapper
- maria_cacau/backend/features/auth/route.py
- TestOrderMapperProductsNote
- Backend
- tests/conftest.py
- screens/settings.py
- maria_cacau/app/coordinator.py
- .test_brazilian_currency
- TestUnitIsolationNetwork
- dataclasses
- updates/data/repository.py
- MainWindow
- UpdatesController
- delivery/data/test_mapper.py
- .keychain_unavailable
- UpdatesFooterView
- TestOrderMapperDelivery
- testing/__init__.py
- backend
- MetaRepository
- PaymentsRepository
- isolation.py
- delete_sheet
- CacheStorage
- _snapshot
- .test_state_is_restored_on_exit
- test_google_sheets.py
- FakeReply
- ConnectAuthAPI
- ProductsSummaryModel
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- _SheetFormCard
- SheetNormalizer
- _SecuritySection
- _meta.py
- TestProductsReport
- system.py
- maria_cacau/features/home/sub_features/summary/data/repository.py
- _ReportView
- .test_error_shows_the_popup_and_reactivates_the_button
- RecordingVM
- signals
- clean_config
- clean_config
- backend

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
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (306 total, 158 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (20): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+12 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.06
Nodes (13): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, CpfValidationSignals, DeliverySignals, SummarySignals (+5 more)

### Community 2 - "environment.py"
Cohesion: 0.10
Nodes (6): _discard(), _resolve_data_dir(), _resolve_environment(), TestEnvironmentDataDir, TestEnvironmentDiscard, TestEnvironmentResolve

### Community 3 - "SecurityStorage"
Cohesion: 0.07
Nodes (8): SecurityStorage, _in_file(), _indexed(), TestSecurityStorageDelete, TestSecurityStorageIndexedKeychainUnavailable, TestSecurityStorageRetrieve, TestSecurityStorageSave, _where()

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.05
Nodes (15): BackendServer, API, entity(), clear_override(), configure(), get_client(), override(), HTTPRequestError (+7 more)

### Community 5 - "BackgroundTasks"
Cohesion: 0.08
Nodes (4): BackgroundTasks, AuthViewModel, DeliveryViewModel, SheetsViewModel

### Community 6 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.04
Nodes (21): API, clear_override(), configure(), get_client(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError (+13 more)

### Community 7 - ".log"
Cohesion: 0.08
Nodes (6): connect(), DSComboBox, DSLabel, DeliveryController, SummaryController, SummaryView

### Community 8 - "conversion/test_service.py"
Cohesion: 0.14
Nodes (21): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+13 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.09
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.09
Nodes (18): format_brl(), ConversionOrderModel, ConversionRowModel, ConversionState, MetaStatus, NoticeLevel, _build_screen(), _data_row() (+10 more)

### Community 13 - "Enum"
Cohesion: 0.13
Nodes (7): DSButtonState, AppEvent, _Observability, Services, FeatureEvents, NetworkEvent, track()

### Community 14 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): SheetBuilder, grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model()

### Community 15 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.11
Nodes (9): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody, TestGenericMapper (+1 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 41 - "SummaryView"
Cohesion: 0.15
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.07
Nodes (12): _is_valid_date(), _create_client(), track_api_usage(), date_range(), DateFormat, normalize_date(), to_datetime(), to_ranges() (+4 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.05
Nodes (28): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+20 more)

### Community 66 - "test_keys.py"
Cohesion: 0.17
Nodes (4): _fresh_security(), TestStorageKeyLegacySecurity, TestStorageKeyNames, _write_credential_file()

### Community 67 - "DayModel"
Cohesion: 0.22
Nodes (7): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group(), TestDayModel

### Community 68 - "SettingsController"
Cohesion: 0.09
Nodes (4): SettingsScreenModel, SettingsController, SettingsView, SettingsViewModel

### Community 69 - "BackendSpy"
Cohesion: 0.05
Nodes (21): AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, AuthUseCase, BackendSpy, service_account(), write_bytes() (+13 more)

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 72 - "ErrorModel"
Cohesion: 0.06
Nodes (11): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error(), ErrorModel (+3 more)

### Community 73 - "pytest"
Cohesion: 0.05
Nodes (13): check_connection(), DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, get_payments_pendent() (+5 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.07
Nodes (14): PaymentCols, ProductCols, SheetCols, SheetTabs, SheetStatus, ConversionRepository, _meta_order(), _paid() (+6 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "maria_cacau/core/observability.py"
Cohesion: 0.13
Nodes (3): _Observability, Event, TestObservabilityFormat

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 79 - "settings/domain/test_use_case.py"
Cohesion: 0.09
Nodes (10): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SheetRowModel, SettingsUseCase, _save_certificate(), TestSettingsUseCaseCertificate (+2 more)

### Community 80 - "maria_cacau/backend/utils/__init__.py"
Cohesion: 0.18
Nodes (3): split_city_state(), strip_accents(), TestStripAccents

### Community 81 - "SheetsUseCase"
Cohesion: 0.09
Nodes (11): _extract_sheet_id(), SheetModel, SheetsUseCase, backend(), _in_use(), TestSheetsUseCaseBackendFailure, TestSheetsUseCaseConnect, TestSheetsUseCaseQueries (+3 more)

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.08
Nodes (10): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+2 more)

### Community 84 - "call"
Cohesion: 0.06
Nodes (16): ConnectAuthAPI, DeliveriesAPI, DisconnectAuthAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, RemoveSheetAPI, SelectSheetAPI (+8 more)

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.11
Nodes (6): GoogleSheetsDataSource, numbers(), source(), TestFetch, TestIsReady, TestPeriodWithSpaces

### Community 88 - "AppEnvironment"
Cohesion: 0.08
Nodes (6): AppEnvironment, KeychainStorage, _set_platform_backend(), BackendDouble, TestKeychainStorage, TestKeychainStoragePlatformChoice

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.10
Nodes (11): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, PaymentCols, ProductCols, SheetCols (+3 more)

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.08
Nodes (8): get_deliveries(), to_response(), _cast_numeric(), PaymentsRepository, _to_dataframe(), get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "ReleaseModel"
Cohesion: 0.12
Nodes (4): UpdatesDataSource, UpdateCancelledError, UpdateVerificationError, ReleaseModel

### Community 94 - "http_response"
Cohesion: 0.06
Nodes (13): ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, ClientStub, http_response(), body(), TestOrderMapper (+5 more)

### Community 95 - "ProductsScreen"
Cohesion: 0.13
Nodes (8): _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, OrderGroup, ProductsScreen

### Community 96 - ".day_groups"
Cohesion: 0.28
Nodes (3): DayGroup, _group_quantities(), _quantity()

### Community 97 - "StorageLocation"
Cohesion: 0.14
Nodes (5): StorageEvent, _to_location(), resolve(), StorageLocation, _in_keychain()

### Community 98 - "shared/test_mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+2 more)

### Community 99 - "HTTPResponse"
Cohesion: 0.06
Nodes (13): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse, FailingClient (+5 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.10
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+1 more)

### Community 103 - "validate"
Cohesion: 0.06
Nodes (4): validate(), normalize_decimal(), sheet_order(), TestNormalizeDecimal

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.12
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService, ErrorModel

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 109 - "StorageIndex"
Cohesion: 0.11
Nodes (5): StorageIndex, TestStorageIndexLoad, TestStorageIndexWrite, TestSecurityStorageCleanAll, TestUnitIsolationIndexCreatedInside

### Community 110 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 112 - "reset_meta_post"
Cohesion: 0.24
Nodes (5): reset_meta_post(), connect_fault(), meta_events(), meta_fault(), sheet_fault()

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (6): SheetColumnNotFoundError, handle_api(), normalize_header(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 116 - "SheetsRepository"
Cohesion: 0.05
Nodes (16): StorageKey, SelectSheetAPI, SheetsRepository, install_backend(), seed_sheets(), backend(), backend(), _saved() (+8 more)

### Community 118 - ".find"
Cohesion: 0.09
Nodes (3): method(), ReportScreen, Screen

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
Cohesion: 0.17
Nodes (3): DeliverySummaryModel, DeliveryController, DeliveryView

### Community 126 - "to_datetime"
Cohesion: 0.14
Nodes (4): DateFormat, to_datetime(), TestTimezone, TestToDatetime

### Community 128 - ".get_by_period"
Cohesion: 0.22
Nodes (4): _cast_numeric(), OrdersSummaryRepository, _to_dataframe(), get_orders()

### Community 129 - "DeliveryView"
Cohesion: 0.07
Nodes (5): DSButton, DSGroupBox, DSLoadingHandler, DeliveryView, DSTextView

### Community 130 - "UpdateStatusModel"
Cohesion: 0.15
Nodes (3): UpdateStatusModel, UpdatesSectionController, UpdatesSectionView

### Community 131 - "settings/presentation/controller.py"
Cohesion: 0.10
Nodes (5): _EventBus, FeatureEvents, FeatureEvents, SheetsSignals, UpdatesHandler

### Community 132 - "conversion/test_service.py"
Cohesion: 0.07
Nodes (11): put_conversion(), ConversionService, meta_error_response(), SheetSpy, logged(), order(), sheet(), shop_clock() (+3 more)

### Community 134 - "CpfValidationView"
Cohesion: 0.08
Nodes (8): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), DSDateInput, DSTextInput, CpfValidationController, CpfValidationView, CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.29
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "from_response"
Cohesion: 0.09
Nodes (13): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, SummaryRepository, NoCachedCredentialsError, DaySummary (+5 more)

### Community 138 - "parametrize"
Cohesion: 0.05
Nodes (7): api_error(), FakeResponse, Reader, TestGuardContexts, TestGuardValidations, TestHandleApi, read()

### Community 139 - "updates/presentation/viewmodel.py"
Cohesion: 0.14
Nodes (3): FeatureEvents, UpdateState, UpdatesUseCase

### Community 140 - "_sheets.py"
Cohesion: 0.13
Nodes (6): raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), FailingWriteWorksheet

### Community 141 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.20
Nodes (4): format_int(), SummaryStatsModel, TestProductsSummaryModel, TestSummaryStatsModel

### Community 142 - "AuthController"
Cohesion: 0.08
Nodes (6): DSDialog, DSDialogIcon, DSDialogModel, AuthUseCase, AuthController, AuthViewModel

### Community 143 - ".sheets"
Cohesion: 0.26
Nodes (3): link(), _in_use_bar(), TestSheets

### Community 144 - "PaymentsRepository"
Cohesion: 0.15
Nodes (4): PaymentsMapper, _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 145 - "SaveDialog"
Cohesion: 0.09
Nodes (6): save_text_file(), TestDeliveriesReport, SaveDialog, TestSaveTextFile, _Setup, TestReportControllerMixinSave

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "products.py"
Cohesion: 0.18
Nodes (6): DeliveriesId, MetaId, ProductsId, ProductsTab, SidebarId, StatusBarId

### Community 148 - "frozen_datetime"
Cohesion: 0.06
Nodes (7): build_event(), event_id_from_order_number(), event_time_from_payment_date(), frozen_datetime(), TestBuildEvent, TestEventId, TestEventTime

### Community 149 - "CallSpy"
Cohesion: 0.05
Nodes (15): get_orders(), BackendServer, CallSpy, DataSourceStub, post_auth(), TestAuthRoute, get(), ready_data_source() (+7 more)

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "OrderModel"
Cohesion: 0.09
Nodes (8): OrderModel, SpySummaryRepository, _order(), _summarize(), TestSummaryUseCaseDays, TestSummaryUseCaseProducts, TestSummaryUseCaseReport, TestSummaryUseCaseStats

### Community 152 - "DeliveriesScreen"
Cohesion: 0.16
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 157 - "AppInitUseCase"
Cohesion: 0.12
Nodes (4): AppInitUseCase, seed_certificate(), TestAppInitUseCaseConnectionFailure, TestAppInitUseCaseOpening

### Community 158 - "meta/test_repository.py"
Cohesion: 0.13
Nodes (5): GraphResponse, post(), TestMetaRepositoryPostChoice, fake_post(), real_post()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 161 - "reports.py"
Cohesion: 0.10
Nodes (12): override(), Services, SummaryRepository, failing(), json_response(), MockHTTPClient, raw_response(), RequestSignals (+4 more)

### Community 163 - "screen_of"
Cohesion: 0.13
Nodes (4): screen_of(), TestMetaConversionUseCaseNote, TestMetaConversionUseCaseNotice, TestMetaConversionUseCaseRows

### Community 164 - "TestBuildUserData"
Cohesion: 0.12
Nodes (5): build_user_data(), _hash(), sha(), TestBuildUserData, user_order()

### Community 165 - "sheet/test_route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 166 - "pathlib"
Cohesion: 0.10
Nodes (12): TestCertificate, empty_app(), TestSetup, write_certificate(), write_invalid_certificate(), DialogAnswer, reject_exec(), _press() (+4 more)

### Community 167 - "MockDataSource"
Cohesion: 0.16
Nodes (5): MockDataSource, _row(), _service(), TestOrdersMapper, TestOrdersServiceByPeriod

### Community 168 - "MetaConversionView"
Cohesion: 0.09
Nodes (6): FeatureEvents, ConversionNoticeModel, ConversionScreenModel, MetaConversionController, MetaConversionView, MetaConversionViewModel

### Community 170 - "reports.py"
Cohesion: 0.09
Nodes (11): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository, DeliveriesSummary, PendentRowModel, SpyDeliveryRepository, _pendent(), _run() (+3 more)

### Community 178 - "test_address.py"
Cohesion: 0.12
Nodes (5): normalize_zip(), state_from_zip(), TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 179 - "MemoryKeyring"
Cohesion: 0.09
Nodes (6): MemoryKeyring, block_system_keychain(), refuse_system(), SystemKeychainBlocked, _nested_storage(), TestUnitIsolationKeychain

### Community 183 - "PostSpy"
Cohesion: 0.16
Nodes (4): PostSpy, configure(), TestMetaRepositoryCredentials, TestMetaRepositorySendEvent

### Community 184 - "conversion_order"
Cohesion: 0.12
Nodes (5): days_ago(), conversion_order(), TestConversionOrderModelLastName, TestConversionOrderModelPaymentDay, TestConversionOrderModelState

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 188 - "orders/test_repository.py"
Cohesion: 0.16
Nodes (3): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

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
Cohesion: 0.08
Nodes (6): ReportControllerMixin, SpyReportView, _Controller, _Event, setup(), TestReportControllerMixinCopy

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

### Community 203 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.22
Nodes (9): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row() (+1 more)

### Community 204 - "FileStorage"
Cohesion: 0.10
Nodes (4): FileStorage, TestFileStorageCleanAll, TestFileStorageDelete, TestFileStorageSaveRetrieve

### Community 206 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.27
Nodes (3): connect(), disconnect(), AuthService

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "tests/conftest.py"
Cohesion: 0.13
Nodes (8): dialog_guard(), expected_dialog(), declare(), guards(), network_guard(), ShownDialog, deliveries(), products()

### Community 210 - "screens/settings.py"
Cohesion: 0.06
Nodes (10): _decimal(), format_size_progress(), UpdatesId, AuthSignals, MetaConversionSignals, SettingsSignals, UpdatesSignals, fitted_width() (+2 more)

### Community 212 - "maria_cacau/app/coordinator.py"
Cohesion: 0.06
Nodes (11): AppCoordinator, main(), seed_storage(), find_main_window(), main_window(), CallCounter, launched(), run() (+3 more)

### Community 222 - "dataclasses"
Cohesion: 0.11
Nodes (6): AppChannel, AppInfo, _read_app_info(), format_datetime(), format_relative_datetime(), asset()

### Community 223 - "updates/data/repository.py"
Cohesion: 0.13
Nodes (3): _parse_release(), UpdatesRepository, parse_version()

### Community 224 - "MainWindow"
Cohesion: 0.23
Nodes (3): MenuHandler, MainWindow, AuthView

### Community 228 - "delivery/data/test_mapper.py"
Cohesion: 0.19
Nodes (6): DeliveriesMapper, PaymentsMapper, DeliveryCount, _order(), TestDeliveriesMapper, TestPaymentsMapper

### Community 232 - "testing/__init__.py"
Cohesion: 0.17
Nodes (3): fail_next_connect(), raise_pending_connect(), reset_faults()

### Community 234 - "MetaRepository"
Cohesion: 0.22
Nodes (5): _Credentials, MetaRepository, TestMetaRepositoryTestMode, TestStorageKeyLegacyConsumer, _write_index()

### Community 237 - "isolation.py"
Cohesion: 0.23
Nodes (6): AppSession, _data_files(), _data_source_state(), isolated_state(), _replace_data_files(), _tracked_init()

### Community 281 - "delete_sheet"
Cohesion: 0.09
Nodes (8): ApiUsage, current_api_usage(), start_api_usage(), BackendEvent, log_usage(), start_usage_tracking(), TestBackendServerUsageLog, UsageService

### Community 282 - "CacheStorage"
Cohesion: 0.07
Nodes (10): CacheStorage, clear_meta_credentials(), open_app_with(), reopen_app(), restore_standard_state(), TestCacheStorageCleanAll, TestCacheStorageDelete, TestCacheStorageRoot (+2 more)

### Community 283 - "_snapshot"
Cohesion: 0.18
Nodes (4): _module_storage(), _snapshot(), TestUnitIsolationFixture, TestUnitIsolationStorage

### Community 284 - ".test_state_is_restored_on_exit"
Cohesion: 0.24
Nodes (4): fail_next_read(), fail_next_meta_post(), _dirty(), TestUnitIsolationFaults

### Community 285 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 286 - "FakeReply"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 288 - "ProductsSummaryModel"
Cohesion: 0.28
Nodes (3): _build_report(), _products_lines(), _to_sorted_counts()

### Community 290 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.08
Nodes (12): OrdersSummaryAPI, FeatureEvents, ProductsSummaryModel, SummarySignals, SummaryUseCase, SummaryController, SummaryViewModel, Arquitetura (+4 more)

### Community 294 - "_meta.py"
Cohesion: 0.29
Nodes (3): fake_meta_post(), _FakeResponse, received_meta_events()

### Community 296 - "system.py"
Cohesion: 0.31
Nodes (3): clipboard(), open_dialog(), save_dialog()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1846 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **158 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CacheStorage` connect `CacheStorage` to `StorageHandler`, `StorageLocation`, `conversion/test_service.py`, `BackendSpy`, `conversion/test_service.py`, `MetaRepository`, `settings/domain/test_use_case.py`, `MemoryKeyring`, `maria_cacau/app/coordinator.py`, `SheetsRepository`, `PostSpy`, `_snapshot`, `.test_state_is_restored_on_exit`, `meta/test_repository.py`, `updates/data/repository.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `BackendSpy` (e.g. with `backend()` and `TestAuthRepositoryClear`) actually correct?**
  _`BackendSpy` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09615384615384616 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `maria_cacau/app/coordinator.py` to `AppCoordinator`, `AuthController`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0647342995169082 - nodes in this community are weakly interconnected._