# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 269 files · ~36,134 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2915 nodes · 6295 edges · 212 communities (115 shown, 97 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 976 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4f88a508`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- connect
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- SidebarItem
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- MetaConversionView
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- SummaryView
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/backend/data_source/errors/_errors.py
- HTTPResponse
- _make_day_group
- SettingsController
- unexpected_error
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- meta_conversion/presentation/controller.py
- clear-cache
- validation.py
- settings/domain/use_case.py
- utils/__init__.py
- unexpected_error
- bump
- MetaScreen
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- meta_conversion/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- StatusBarController
- pre-merge.yml
- test_certificate.py
- maria_cacau/features/auth/data/repository.py
- ProductsScreen
- DSDialog
- DeliveriesScreen
- shared/mapper.py
- conftest.py
- user_data
- source/controller.py
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- SecurityStorage
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- SecurityStorage
- bump
- list/schema.json
- AppCoordinator
- _SecuritySection
- CpfValidationView
- from_response
- unexpected_error
- maria_cacau/backend/features/sheet/route.py
- SaveDialog
- code-standardize.yml
- DeliveryView
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- SettingsScreen
- meta.py
- StorageKey
- .get_by_period
- DeliveryView
- products.py
- maria_cacau/backend/features/auth/route.py
- SheetsRepository
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- CredentialsFormatError
- BackendError
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- _SheetsViewModel
- meta.py
- _sheets.py
- format_int
- KeychainStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- _SheetsViewModel
- policies
- Delivery
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- pull_request_template.md
- _SheetsGuard
- maria_cacau/features/auth/domain/events.py
- orders/service.py
- Maria Cacau — App
- deliveries/response/example.json
- .get_by_date
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- payments/response/example.json
- maria_cacau/features/home/sub_features/summary/domain/models.py
- HomeFeaturesModel
- SummaryUseCase
- maria-cacau
- MemoryKeyring
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- maria_cacau/backend/data_source/_google_sheets.py
- item/example.json
- address
- financial
- OrdersRepository
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- customer
- delivery
- receiver
- customization
- item/schema.json
- list/example.json
- storage/handler.py
- meta
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- FileStorage
- app.py
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- AuthUseCase
- Backend
- Summary
- DSDateInput
- FeatureEvents

## God Nodes (most connected - your core abstractions)
1. `SettingsScreen` - 75 edges
2. `ProductsScreen` - 63 edges
3. `MetaScreen` - 60 edges
4. `DeliveriesScreen` - 39 edges
5. `MetaConversionView` - 33 edges
6. `ErrorModel` - 32 edges
7. `_SheetsViewModel` - 28 edges
8. `DataSourceError` - 28 edges
9. `HTTPResponse` - 28 edges
10. `SettingsController` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py
- `TestMetaFailures` --uses--> `ZeroTotalError`  [INFERRED]
  tests/automation/meta/test_failures.py → maria_cacau/backend/features/orders/subfeatures/conversion/errors.py
- `TestMetaFailures` --uses--> `MetaNotConfiguredError`  [INFERRED]
  tests/automation/meta/test_failures.py → maria_cacau/backend/features/orders/subfeatures/conversion/errors.py
- `TestMetaFailures` --uses--> `MetaUnavailableError`  [INFERRED]
  tests/automation/meta/test_failures.py → maria_cacau/backend/features/orders/subfeatures/conversion/errors.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (212 total, 97 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.16
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.21
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

### Community 3 - "connect"
Cohesion: 0.18
Nodes (3): connect(), AuthController, AuthView

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.15
Nodes (4): API, entity(), HTTPRequest, HTTPResponse

### Community 5 - "SheetsRepository"
Cohesion: 0.20
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call()

### Community 6 - "SidebarItem"
Cohesion: 0.19
Nodes (5): SidebarItem, SidebarItemModel, SidebarController, make_sidebar_items(), SidebarView

### Community 7 - ".log"
Cohesion: 0.12
Nodes (3): DeliveryController, SummaryController, SummaryViewModel

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "_SheetsSection"
Cohesion: 0.09
Nodes (3): SheetRowModel, _SheetFormCard, _SheetsSection

### Community 12 - "MetaConversionView"
Cohesion: 0.07
Nodes (18): ConversionNoticeModel, ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, NoticeLevel, _build_screen(), _data_row() (+10 more)

### Community 13 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 15 - "DSChart"
Cohesion: 0.21
Nodes (3): DSChartType, DSChart, _short_label()

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.18
Nodes (9): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), log_usage() (+1 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (9): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount (+1 more)

### Community 41 - "SummaryView"
Cohesion: 0.18
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.12
Nodes (8): InvalidDateRangeError, _is_valid_date(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.13
Nodes (15): ApiQuotaExceededError, ApiUnexpectedResponseError, DataSourceError, DataSourceNotReadyError, NetworkTimeoutError, NetworkUnavailableError, PrewarmFailedError, SheetAccessDeniedError (+7 more)

### Community 66 - "HTTPResponse"
Cohesion: 0.13
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 67 - "_make_day_group"
Cohesion: 0.21
Nodes (7): ProductsId, DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 68 - "SettingsController"
Cohesion: 0.10
Nodes (4): SettingsScreenModel, SettingsController, SettingsView, SettingsViewModel

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.11
Nodes (8): clear_override(), configure(), get_client(), override(), ErrorMessages, HTTPRequestError, NetworkError, NetworkNotConfiguredError

### Community 72 - "ErrorModel"
Cohesion: 0.13
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 73 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.12
Nodes (10): PaymentCols, ProductCols, SheetCols, SheetTabs, _meta_order(), _paid(), _Item, _money() (+2 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "meta_conversion/presentation/controller.py"
Cohesion: 0.21
Nodes (3): AppEvent, _Observability, FeatureEvents

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "validation.py"
Cohesion: 0.14
Nodes (15): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+7 more)

### Community 79 - "settings/domain/use_case.py"
Cohesion: 0.13
Nodes (5): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsUseCase

### Community 80 - "utils/__init__.py"
Cohesion: 0.09
Nodes (13): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+5 more)

### Community 81 - "unexpected_error"
Cohesion: 0.09
Nodes (6): unexpected_error(), SelectSheetAPI, _extract_sheet_id(), SheetModel, SheetsUseCase, SheetsViewModel

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.06
Nodes (11): meta_error_response(), payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend (+3 more)

### Community 84 - "call"
Cohesion: 0.10
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, CacheStorage

### Community 85 - "SummaryView"
Cohesion: 0.15
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.13
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, date_range()

### Community 88 - "meta_conversion/data/repository.py"
Cohesion: 0.12
Nodes (6): HTTPResponseError, ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, ErrorMapper

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.14
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "test_certificate.py"
Cohesion: 0.14
Nodes (5): write_certificate(), write_invalid_certificate(), clipboard(), open_dialog(), save_dialog()

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.13
Nodes (6): ConnectAuthAPI, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 95 - "ProductsScreen"
Cohesion: 0.12
Nodes (8): ProductsTab, _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, _group_quantities(), ProductsScreen

### Community 96 - "DSDialog"
Cohesion: 0.18
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "DeliveriesScreen"
Cohesion: 0.18
Nodes (6): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, DeliveriesScreen, Pendency

### Community 98 - "shared/mapper.py"
Cohesion: 0.16
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+3 more)

### Community 99 - "conftest.py"
Cohesion: 0.10
Nodes (10): pytest_collection_modifyitems(), dialog_guard(), expected_dialog(), declare(), guards(), reject_exec(), network_guard(), _press() (+2 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.17
Nodes (4): HomeController, HomeFeaturesModel, HomeView, SidebarScreen

### Community 102 - "_SheetsViewModel"
Cohesion: 0.14
Nodes (4): SheetColumnNotFoundError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.12
Nodes (3): API, HTTPMethod, DisconnectAuthAPI

### Community 106 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.14
Nodes (6): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 109 - "SecurityStorage"
Cohesion: 0.10
Nodes (6): StorageEvent, StorageHandler, StorageIndex, resolve(), StorageLocation, SecurityStorage

### Community 110 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.16
Nodes (11): format_brl(), CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase (+3 more)

### Community 112 - "SecurityStorage"
Cohesion: 0.10
Nodes (12): fail_next_read(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events(), reset_meta_post(), clear_meta_credentials() (+4 more)

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "AppCoordinator"
Cohesion: 0.07
Nodes (7): AppCoordinator, MainWindow, BackendServer, AppCoordinator, MenuHandler, MainWindow, main()

### Community 118 - "from_response"
Cohesion: 0.14
Nodes (12): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DaySummary, OrderDetail, PendentOrder (+4 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.18
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 121 - "SaveDialog"
Cohesion: 0.19
Nodes (3): TestDeliveriesReport, TestProductsReport, SaveDialog

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 125 - "SettingsScreen"
Cohesion: 0.05
Nodes (13): link(), TestCertificate, empty_app(), TestSetup, _in_use_bar(), TestSheets, DialogAnswer, ReportScreen (+5 more)

### Community 126 - "meta.py"
Cohesion: 0.12
Nodes (4): _EventBus, AuthSignals, SettingsSignals, SheetsSignals

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 130 - "products.py"
Cohesion: 0.11
Nodes (5): TestAppStarts, DayGroup, OrderGroup, products(), _quantity()

### Community 131 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.16
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 135 - "CredentialsFormatError"
Cohesion: 0.25
Nodes (3): CredentialsFileCorruptedError, CredentialsFormatError, InvalidCredentialsError

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.11
Nodes (7): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository, NoCachedCredentialsError

### Community 139 - "meta.py"
Cohesion: 0.10
Nodes (8): DeliveriesId, MetaId, SettingsId, SidebarId, StatusBarId, DeliverySignals, MetaConversionSignals, Screen

### Community 140 - "_sheets.py"
Cohesion: 0.14
Nodes (5): raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim()

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.13
Nodes (5): CpfValidationSignals, DeliverySignals, SummarySignals, view_title(), _products_lines()

### Community 144 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 149 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "_SheetsGuard"
Cohesion: 0.12
Nodes (6): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, SheetFieldNotWritableError, SheetIdInvalidError, _SheetsGuard

### Community 153 - "orders/service.py"
Cohesion: 0.18
Nodes (6): check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, Order

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 157 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 158 - "maria_cacau/features/home/sub_features/summary/presentation/controller.py"
Cohesion: 0.09
Nodes (6): save_text_file(), FeatureEvents, SummarySignals, ReportControllerMixin, _ReportResult, _ReportView

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 161 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.17
Nodes (9): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts() (+1 more)

### Community 166 - "SummaryUseCase"
Cohesion: 0.16
Nodes (4): ProductsSummaryModel, SummaryUseCase, SummaryController, SummaryViewModel

### Community 181 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 183 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.21
Nodes (6): _create_client(), ApiUsage, current_api_usage(), start_api_usage(), track_api_usage(), create_sheets_client()

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 189 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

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

### Community 205 - "app.py"
Cohesion: 0.12
Nodes (7): AppSession, CacheStorage, seed_storage(), find_main_window(), main_window(), reopen_app(), restore_standard_state()

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 958 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `SheetsRepository` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py`, `AppCoordinator`, `call`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `SettingsScreen` (e.g. with `TestCertificate` and `empty_app()`) actually correct?**
  _`SettingsScreen` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `AppCoordinator` to `HTTPResponse`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `ProductsScreen` (e.g. with `TestDeliveriesQuery` and `TestProductsQuery`) actually correct?**
  _`ProductsScreen` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `.log` be split into smaller, more focused modules?**
  _Cohesion score 0.12307692307692308 - nodes in this community are weakly interconnected._