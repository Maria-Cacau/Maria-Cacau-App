# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 263 files · ~31,746 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2715 nodes · 5428 edges · 222 communities (108 shown, 114 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 751 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e9083ec5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- environment.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- StatusBarController
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- meta_conversion/domain/use_case.py
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- SummaryView
- maria_cacau/backend/data_source/_google_sheets.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/domain/events.py
- _make_day_group
- SettingsController
- settings/presentation/controller.py
- app-ci.yml
- maria_cacau/core/network/__init__.py
- ErrorModel
- dataclasses
- maria_cacau/backend/data_source/_viewmodel.py
- deliveries/response/schema.json
- AppCoordinator
- clear-cache
- validation.py
- settings/domain/use_case.py
- utils/__init__.py
- SheetsRepository
- bump
- HTTPResponse
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- SidebarItem
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SummaryViewModel
- pre-merge.yml
- conftest.py
- AuthRepository
- ProductsScreen
- DSDialog
- DeliveriesScreen
- shared/mapper.py
- products.py
- user_data
- _ReportView
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- to_response
- payments/response/schema.json
- conversion/service.py
- StorageIndex
- payload.py
- MainWindow
- bump
- list/schema.json
- StatusBarController
- NetworkError
- connect
- from_response
- unexpected_error
- storage/handler.py
- settings/presentation/controller.py
- code-standardize.yml
- MetaConversionView
- ReportScreen
- SecurityStorage
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- SaveDialog
- .get_by_period
- DeliveryView
- CacheStorage
- StorageHandler
- orders/service.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- _SecuritySection
- BackendError
- meta_conversion/data/repository.py
- meta_conversion/presentation/controller.py
- typing
- testing/__init__.py
- summary/domain/use_case.py
- KeychainStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- _SheetsViewModel
- policies
- format_int
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- maria_cacau/core/storage/__init__.py
- pull_request_template.md
- maria_cacau/core/network/__init__.py
- orders/service.py
- Maria Cacau — App
- deliveries/response/example.json
- CacheStorage
- .get_by_date
- design_system/components/chart/chart_widget.py
- payments/response/example.json
- maria_cacau/backend/features/auth/route.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- HomeFeaturesModel
- OrderMapper
- SummaryUseCase
- maria-cacau
- AppCoordinator
- FileStorage
- _sheets.py
- MetaConversionController
- item/example.json
- address
- financial
- OrdersRepository
- MetaConversionViewModel
- .day_groups
- customer
- delivery
- receiver
- flask
- customization
- item/schema.json
- list/example.json
- MemoryKeyring
- meta
- _FakeWorksheet
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- unexpected_error
- _storage.py
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- DSDateInput
- Backend
- .json
- AuthUseCase
- clipboard
- DSTextView
- pytest_collection_modifyitems

## God Nodes (most connected - your core abstractions)
1. `ProductsScreen` - 57 edges
2. `DeliveriesScreen` - 39 edges
3. `ErrorModel` - 31 edges
4. `MetaConversionView` - 29 edges
5. `_SheetsViewModel` - 28 edges
6. `DataSourceError` - 28 edges
7. `HTTPResponse` - 28 edges
8. `SettingsController` - 28 edges
9. `_SheetsSection` - 27 edges
10. `SummaryView` - 27 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `find_main_window()` --uses--> `MainWindow`  [INFERRED]
  tests/support/app.py → maria_cacau/app/window.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (222 total, 114 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 2 - "environment.py"
Cohesion: 0.23
Nodes (3): _discard(), _resolve_data_dir(), _resolve_environment()

### Community 3 - "AuthController"
Cohesion: 0.16
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.13
Nodes (4): clear_override(), configure(), override(), HTTPMethod

### Community 5 - "SheetsRepository"
Cohesion: 0.20
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "StatusBarController"
Cohesion: 0.13
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "_SheetsSection"
Cohesion: 0.09
Nodes (3): SheetRowModel, _SheetFormCard, _SheetsSection

### Community 12 - "meta_conversion/domain/use_case.py"
Cohesion: 0.19
Nodes (13): format_brl(), ConversionOrderModel, ConversionRowModel, ConversionState, NoticeLevel, _build_screen(), _data_row(), _data_rows() (+5 more)

### Community 13 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.18
Nodes (9): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), log_usage() (+1 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.05
Nodes (25): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, CarrierRowModel, DeliveriesSummary, DeliveryCount (+17 more)

### Community 41 - "SummaryView"
Cohesion: 0.19
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "maria_cacau/backend/data_source/_google_sheets.py"
Cohesion: 0.10
Nodes (10): _is_valid_date(), _SheetsGuard, _create_client(), track_api_usage(), DateFormat, normalize_date(), normalize_header(), to_datetime() (+2 more)

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.07
Nodes (23): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+15 more)

### Community 67 - "_make_day_group"
Cohesion: 0.23
Nodes (6): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 68 - "SettingsController"
Cohesion: 0.10
Nodes (3): SettingsController, SettingsView, SettingsViewModel

### Community 69 - "settings/presentation/controller.py"
Cohesion: 0.10
Nodes (6): _EventBus, FeatureEvents, AuthSignals, AuthUseCase, AuthViewModel, FeatureEvents

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.11
Nodes (7): get_client(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError, HTTPResponse

### Community 72 - "ErrorModel"
Cohesion: 0.11
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 73 - "dataclasses"
Cohesion: 0.07
Nodes (16): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, CpfValidationResult, CpfValidationSignals (+8 more)

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.11
Nodes (11): PaymentCols, ProductCols, SheetCols, SheetTabs, ApiUsage, current_api_usage(), start_api_usage(), _Item (+3 more)

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "AppCoordinator"
Cohesion: 0.16
Nodes (4): AppCoordinator, main(), find_main_window(), main_window()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "validation.py"
Cohesion: 0.16
Nodes (14): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+6 more)

### Community 79 - "settings/domain/use_case.py"
Cohesion: 0.13
Nodes (6): CertificateModel, CertificateRowModel, LinkCheck, LinkCheckModel, SettingsScreenModel, SettingsUseCase

### Community 80 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 81 - "SheetsRepository"
Cohesion: 0.12
Nodes (7): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase, SheetsViewModel

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "HTTPResponse"
Cohesion: 0.19
Nodes (6): Como funciona, BackendServer, LocalClient, NetworkEvent, track(), HTTPRequest

### Community 84 - "call"
Cohesion: 0.11
Nodes (6): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, NoCachedCredentialsError, AppInitUseCase, call()

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.13
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, date_range()

### Community 88 - "SidebarItem"
Cohesion: 0.10
Nodes (11): SidebarId, HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController (+3 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "conftest.py"
Cohesion: 0.15
Nodes (6): dialog_guard(), expected_dialog(), declare(), guards(), network_guard(), ShownDialog

### Community 94 - "AuthRepository"
Cohesion: 0.11
Nodes (5): AppSession, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 95 - "ProductsScreen"
Cohesion: 0.15
Nodes (7): _offline(), TestProductsQuery, week_result(), TestProductsSum, TestProductsTabs, TestAppStarts, ProductsScreen

### Community 96 - "DSDialog"
Cohesion: 0.17
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "DeliveriesScreen"
Cohesion: 0.14
Nodes (7): _offline(), TestDeliveriesQuery, pendent_day(), TestDeliveriesSummary, deliveries(), DeliveriesScreen, Pendency

### Community 98 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 99 - "products.py"
Cohesion: 0.12
Nodes (4): DeliveriesId, ProductsId, ProductsTab, products()

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (6): SheetColumnNotFoundError, UnexpectedSheetStructureError, handle_api(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.12
Nodes (4): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI

### Community 106 - "to_response"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.14
Nodes (6): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 110 - "payload.py"
Cohesion: 0.22
Nodes (4): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal()

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 116 - "NetworkError"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 117 - "connect"
Cohesion: 0.20
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.08
Nodes (18): DeliveriesAPI, OrdersSummaryAPI, path(), PaymentsPendentAPI, DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper (+10 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "storage/handler.py"
Cohesion: 0.20
Nodes (3): API, HTTPRequest, StorageHandler

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "MetaConversionView"
Cohesion: 0.18
Nodes (3): ConversionNoticeModel, ConversionScreenModel, MetaConversionView

### Community 126 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.11
Nodes (5): FeatureEvents, DeliveryController, FeatureEvents, SummaryController, ReportControllerMixin

### Community 127 - "SaveDialog"
Cohesion: 0.20
Nodes (3): TestDeliveriesReport, TestProductsReport, SaveDialog

### Community 128 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 137 - "meta_conversion/data/repository.py"
Cohesion: 0.15
Nodes (5): Services, ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository

### Community 138 - "meta_conversion/presentation/controller.py"
Cohesion: 0.15
Nodes (4): AppEvent, _Observability, FeatureEvents, MetaConversionSignals

### Community 139 - "typing"
Cohesion: 0.11
Nodes (4): DeliverySignals, SettingsSignals, SummarySignals, SheetsSignals

### Community 140 - "testing/__init__.py"
Cohesion: 0.14
Nodes (5): fail_next_read(), reset_faults(), fake_meta_post(), _FakeResponse, sheet_fault()

### Community 141 - "summary/domain/use_case.py"
Cohesion: 0.18
Nodes (5): ProductRowModel, ProductsSummaryModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 144 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 149 - "maria_cacau/core/storage/__init__.py"
Cohesion: 0.21
Nodes (3): StorageEvent, resolve(), StorageLocation

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 152 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.20
Nodes (4): HTTPClientContract, clear_override(), configure(), override()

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

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.16
Nodes (3): connect(), disconnect(), AuthService

### Community 161 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.22
Nodes (4): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel

### Community 166 - "SummaryUseCase"
Cohesion: 0.14
Nodes (7): SummaryUseCase, SummaryViewModel, Arquitetura, Fluxo de erro, Fluxo principal, Responsabilidade das classes, Summary

### Community 183 - "_sheets.py"
Cohesion: 0.19
Nodes (3): create_sheets_client(), _FakeClient, _FakeSpreadsheet

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 190 - ".day_groups"
Cohesion: 0.25
Nodes (4): DayGroup, _group_quantities(), OrderGroup, _quantity()

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 196 - "flask"
Cohesion: 0.24
Nodes (3): remove_sheet(), select_sheet(), SheetService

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

### Community 202 - "_FakeWorksheet"
Cohesion: 0.31
Nodes (3): raise_pending(), _FakeWorksheet, _trim()

### Community 208 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 209 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 923 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **114 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_SheetsViewModel` connect `_SheetsViewModel` to `maria_cacau/backend/data_source/errors/_errors.py`, `maria_cacau/backend/data_source/_viewmodel.py`, `meta_conversion/presentation/controller.py`, `conversion/service.py`, `GoogleSheetsDataSource`, `maria_cacau/backend/data_source/_google_sheets.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ProductsScreen` (e.g. with `TestDeliveriesQuery` and `TestProductsQuery`) actually correct?**
  _`ProductsScreen` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `ProductsScreen` connect `ProductsScreen` to `DeliveriesScreen`, `products.py`, `SidebarItem`, `settings/presentation/controller.py`, `ReportScreen`, `.day_groups`, `SaveDialog`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `DeliveriesScreen` (e.g. with `TestDeliveriesQuery` and `pendent_day()`) actually correct?**
  _`DeliveriesScreen` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12554112554112554 - nodes in this community are weakly interconnected._