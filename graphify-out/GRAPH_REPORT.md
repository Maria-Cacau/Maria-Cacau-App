# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 271 files · ~36,784 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2941 nodes · 6403 edges · 208 communities (106 shown, 102 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 1008 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `18a4bb70`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- maria_cacau/features/home/sub_features/delivery/domain/events.py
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
- StorageHandler
- shared/mapper.py
- conftest.py
- user_data
- source/controller.py
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- HTTPMethod
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- payments/response/schema.json
- conversion/service.py
- SecurityStorage
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- json
- bump
- list/schema.json
- AppCoordinator
- _SecuritySection
- CpfValidationView
- from_response
- unexpected_error
- StatusBarController
- AppCoordinator
- code-standardize.yml
- DeliveryView
- SummaryUseCase
- SettingsScreen
- settings.py
- app.py
- .get_by_period
- DeliveryView
- products.py
- NetworkError
- storage/handler.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- OrderMapper
- BackendError
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- _SheetsViewModel
- meta.py
- _sheets.py
- format_int
- AuthUseCase
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- policies
- Delivery
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- CacheStorage
- pull_request_template.md
- errors/_handler.py
- maria_cacau/features/auth/domain/events.py
- orders/service.py
- Maria Cacau — App
- deliveries/response/example.json
- to_datetime
- .get_by_date
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- payments/response/example.json
- design_system/components/chart/chart_widget.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- HomeFeaturesModel
- DSTextView
- SummaryUseCase
- FeatureEvents
- maria-cacau
- MemoryKeyring
- maria_cacau/backend/data_source/_google_sheets.py
- item/example.json
- address
- financial
- customer
- delivery
- receiver
- customization
- item/schema.json
- list/example.json
- meta
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- FileStorage
- Backend
- DSDateInput

## God Nodes (most connected - your core abstractions)
1. `SettingsScreen` - 86 edges
2. `ProductsScreen` - 68 edges
3. `MetaScreen` - 61 edges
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
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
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

## Communities (208 total, 102 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.21
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.13
Nodes (4): clear_override(), configure(), override(), HTTPMethod

### Community 5 - "SheetsRepository"
Cohesion: 0.15
Nodes (8): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, call(), entity(), HTTPResponse

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "MetaConversionView"
Cohesion: 0.06
Nodes (21): format_brl(), ConversionNoticeModel, ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, MetaStatus, NoticeLevel (+13 more)

### Community 13 - "Enum"
Cohesion: 0.20
Nodes (5): DSDialogIcon, DSDialogModel, DSButtonState, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.06
Nodes (18): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), connect(), disconnect() (+10 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.12
Nodes (9): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel (+1 more)

### Community 41 - "SummaryView"
Cohesion: 0.18
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.19
Nodes (5): date_range(), DateFormat, normalize_header(), to_datetime(), to_ranges()

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.08
Nodes (21): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError (+13 more)

### Community 66 - "HTTPResponse"
Cohesion: 0.16
Nodes (7): Como funciona, BackendServer, LocalClient, configure(), NetworkEvent, track(), HTTPRequest

### Community 67 - "_make_day_group"
Cohesion: 0.24
Nodes (6): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (10): HTTPClientContract, clear_override(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError (+2 more)

### Community 72 - "ErrorModel"
Cohesion: 0.13
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 73 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.15
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.13
Nodes (10): PaymentCols, ProductCols, SheetCols, SheetTabs, _meta_order(), _paid(), _Item, _money() (+2 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "meta_conversion/presentation/controller.py"
Cohesion: 0.11
Nodes (4): AppEvent, _Observability, DeliverySignals, FeatureEvents

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "validation.py"
Cohesion: 0.14
Nodes (14): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+6 more)

### Community 79 - "settings/domain/use_case.py"
Cohesion: 0.13
Nodes (6): LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel

### Community 80 - "utils/__init__.py"
Cohesion: 0.11
Nodes (11): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+3 more)

### Community 81 - "unexpected_error"
Cohesion: 0.11
Nodes (7): unexpected_error(), SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsViewModel

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "MetaScreen"
Cohesion: 0.07
Nodes (10): payment_label(), sent_label(), today(), TestMetaData, TestMetaFailures, TestMetaQuery, TestMetaSend, DataField (+2 more)

### Community 84 - "call"
Cohesion: 0.14
Nodes (4): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 88 - "meta_conversion/data/repository.py"
Cohesion: 0.10
Nodes (5): API, ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "test_certificate.py"
Cohesion: 0.11
Nodes (6): empty_app(), write_certificate(), write_invalid_certificate(), clipboard(), open_dialog(), save_dialog()

### Community 94 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.10
Nodes (7): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, InvalidCertificateFileError, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 95 - "ProductsScreen"
Cohesion: 0.05
Nodes (21): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesReport, TestDeliveriesSummary, TestOpen, _offline(), TestProductsQuery (+13 more)

### Community 97 - "StorageHandler"
Cohesion: 0.09
Nodes (4): StorageEvent, StorageHandler, KeychainStorage, _set_platform_backend()

### Community 98 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 99 - "conftest.py"
Cohesion: 0.07
Nodes (18): reset_faults(), reset_meta_post(), pytest_collection_modifyitems(), connect_fault(), meta_events(), meta_fault(), sheet_fault(), dialog_guard() (+10 more)

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "source/controller.py"
Cohesion: 0.09
Nodes (9): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+1 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (5): SheetColumnNotFoundError, handle_api(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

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
Cohesion: 0.15
Nodes (4): StorageIndex, resolve(), StorageLocation, SecurityStorage

### Community 110 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.18
Nodes (10): CarrierRowModel, DeliveryModel, DeliveryStatsModel, PendentTableRowModel, _build_report(), _carrier_rows(), DeliveryUseCase, _table_row() (+2 more)

### Community 112 - "json"
Cohesion: 0.13
Nodes (8): fail_next_connect(), fail_next_read(), raise_pending_connect(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, meta_error_response(), received_meta_events()

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "AppCoordinator"
Cohesion: 0.12
Nodes (6): AppCoordinator, MenuHandler, MainWindow, main(), find_main_window(), main_window()

### Community 116 - "_SecuritySection"
Cohesion: 0.19
Nodes (3): CertificateModel, CertificateRowModel, _SecuritySection

### Community 117 - "CpfValidationView"
Cohesion: 0.20
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.15
Nodes (9): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, OrderDetail, PendentOrder (+1 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 121 - "AppCoordinator"
Cohesion: 0.17
Nodes (3): AppCoordinator, MainWindow, BackendServer

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "DeliveryView"
Cohesion: 0.17
Nodes (3): DeliverySummaryModel, DeliveryController, DeliveryView

### Community 124 - "SummaryUseCase"
Cohesion: 0.20
Nodes (7): SummaryUseCase, SummaryViewModel, Arquitetura, Fluxo de erro, Fluxo principal, Responsabilidade das classes, Summary

### Community 125 - "SettingsScreen"
Cohesion: 0.05
Nodes (12): SettingsId, link(), TestCertificate, TestSetup, _in_use_bar(), TestSheets, ReportScreen, Certificate (+4 more)

### Community 126 - "settings.py"
Cohesion: 0.10
Nodes (4): _EventBus, AuthSignals, SettingsSignals, SheetsSignals

### Community 127 - "app.py"
Cohesion: 0.10
Nodes (10): AppSession, CacheStorage, StorageKey, RemoveSheetAPI, clear_meta_credentials(), seed_meta_credentials(), seed_storage(), open_app_with() (+2 more)

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 130 - "products.py"
Cohesion: 0.10
Nodes (5): DeliveriesId, MetaId, ProductsId, ProductsTab, StatusBarId

### Community 131 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 132 - "storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.12
Nodes (7): CpfValidationResult, CpfValidationSignals, DeliverySignals, SummarySignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.12
Nodes (6): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, OrdersRepository, SummaryRepository

### Community 139 - "meta.py"
Cohesion: 0.12
Nodes (4): SidebarId, MetaConversionSignals, SummarySignals, Screen

### Community 140 - "_sheets.py"
Cohesion: 0.14
Nodes (5): raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim()

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.13
Nodes (7): DaySummary, ProductCount, ProductsSummary, ProductsViewData, view_title(), _products_lines(), SummaryViewModel

### Community 144 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 145 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "errors/_handler.py"
Cohesion: 0.12
Nodes (6): CredentialsFileNotFoundError, InvalidDateRangeError, SheetFieldNotWritableError, _is_valid_date(), _SheetsGuard, normalize_date()

### Community 153 - "orders/service.py"
Cohesion: 0.16
Nodes (7): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, Order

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
Cohesion: 0.15
Nodes (4): save_text_file(), ReportControllerMixin, _ReportResult, _ReportView

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 161 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.15
Nodes (9): Services, OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, _build_report(), _products_lines() (+1 more)

### Community 166 - "SummaryUseCase"
Cohesion: 0.17
Nodes (3): FeatureEvents, ProductsSummaryModel, SummaryController

### Community 183 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.25
Nodes (4): _create_client(), track_api_usage(), AppEnvironment, create_sheets_client()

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

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 963 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **102 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSDialog` connect `DSDialog` to `DeliveryView`, `Enum`, `AuthController`, `SummaryView`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `SettingsScreen` (e.g. with `TestOpen` and `TestCertificate`) actually correct?**
  _`SettingsScreen` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `SettingsScreen` connect `SettingsScreen` to `products.py`, `SettingsController`, `source/controller.py`, `meta.py`, `test_certificate.py`, `settings.py`, `ProductsScreen`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ProductsScreen` (e.g. with `TestDeliveriesQuery` and `TestOpen`) actually correct?**
  _`ProductsScreen` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14736842105263157 - nodes in this community are weakly interconnected._