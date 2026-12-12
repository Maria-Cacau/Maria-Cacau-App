# Graph Report - Maria-Cacau-App  (2026-12-12)

## Corpus Check
- 251 files · ~25,674 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2425 nodes · 4613 edges · 199 communities (101 shown, 98 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 560 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e5b48c38`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/auth/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- DSChart
- ConversionOrderModel
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- shared/mapper.py
- SummaryView
- conversion/service.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- _make_day_group
- design_system_legacy/components/__init__.py
- _SheetsGuard
- app-ci.yml
- maria_cacau/core/network/__init__.py
- maria_cacau/core/error/errors.py
- maria_cacau/backend/features/sheet/route.py
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- _utils.py
- clear-cache
- utils/__init__.py
- AppCoordinator
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/features/auth/data/repository.py
- bump
- meta_conversion/presentation/controller.py
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- StatusBarController
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- pre-merge.yml
- validation.py
- AuthRepository
- maria_cacau/backend/features/auth/route.py
- DSDialog
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- PaymentsRepository
- _usage.py
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- SheetsController
- payments/response/schema.json
- payload.py
- StorageIndex
- normalize_date
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- bump
- list/schema.json
- StatusBarController
- SecurityStorage
- connect
- from_response
- unexpected_error
- API
- pyqt6_qtwidgets
- code-standardize.yml
- DSTextInput
- ErrorModel
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- design_system/components/chart/chart_widget.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- DeliveryView
- maria_cacau/features/auth/data/repository.py
- StorageHandler
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- storage/handler.py
- BackendError
- AuthUseCase
- SheetCreateView
- maria_cacau/core/storage/__init__.py
- SummaryController
- KeychainStorage
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- DSTextView
- _SheetsViewModel
- policies
- summary/domain/use_case.py
- NetworkError
- MetaConversionView
- pull_request_template.md
- DSDateInput
- unexpected_error
- Maria Cacau — App
- deliveries/response/example.json
- format_int
- .get_by_date
- .get_by_period
- payments/response/example.json
- unexpected_error
- maria_cacau/features/home/sub_features/summary/data/repository.py
- HomeFeaturesModel
- .initialize
- DeliveryViewModel
- maria-cacau
- Maria-Cacau-Contagem/maria_cacau/features/status_bar/domain/state.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py
- Summary
- FileStorage
- dataclasses
- CacheStorage
- maria_cacau/features/home/sub_features/summary/domain/events.py
- item/example.json
- address
- financial
- sheets/presentation/controller.py
- to_ranges
- customer
- delivery
- receiver
- customization
- item/schema.json
- list/example.json
- meta

## God Nodes (most connected - your core abstractions)
1. `ErrorModel` - 30 edges
2. `SheetModel` - 29 edges
3. `DataSourceError` - 28 edges
4. `HTTPResponse` - 28 edges
5. `_SheetsViewModel` - 27 edges
6. `API` - 26 edges
7. `MetaConversionView` - 25 edges
8. `SummaryView` - 23 edges
9. `SheetsController` - 23 edges
10. `unexpected_error()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorMapper`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/_shared/error_mapper.py
- `Responsabilidade das classes` --references--> `ErrorMapper`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/features/_shared/error_mapper.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (199 total, 98 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 2 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.10
Nodes (6): DeliveriesRepository, get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent(), get_orders()

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.15
Nodes (4): API, entity(), HTTPRequest, HTTPResponse

### Community 5 - "SheetsRepository"
Cohesion: 0.29
Nodes (3): _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentRowModel

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.10
Nodes (4): DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "DSChart"
Cohesion: 0.13
Nodes (4): normalize_header(), DSChartType, DSChart, _short_label()

### Community 12 - "ConversionOrderModel"
Cohesion: 0.10
Nodes (9): Services, ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, ConversionOrderModel, ConversionState, MetaConversionUseCase (+1 more)

### Community 13 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.24
Nodes (7): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "shared/mapper.py"
Cohesion: 0.06
Nodes (24): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, OrderMapper, Auth — `/auth` (+16 more)

### Community 41 - "SummaryView"
Cohesion: 0.21
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "conversion/service.py"
Cohesion: 0.14
Nodes (6): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.12
Nodes (17): ApiQuotaExceededError, ApiUnexpectedResponseError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError, NetworkUnavailableError, PrewarmFailedError (+9 more)

### Community 66 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 67 - "_make_day_group"
Cohesion: 0.23
Nodes (5): _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 68 - "design_system_legacy/components/__init__.py"
Cohesion: 0.10
Nodes (7): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSGroupBox, DSTextView, asset()

### Community 69 - "_SheetsGuard"
Cohesion: 0.11
Nodes (7): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, SheetFieldNotWritableError, SheetIdInvalidError, _SheetsGuard

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (12): Como funciona, BackendServer, HTTPClientContract, LocalClient, clear_override(), configure(), override(), ErrorMessages (+4 more)

### Community 72 - "maria_cacau/core/error/errors.py"
Cohesion: 0.20
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 73 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.18
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.11
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "_utils.py"
Cohesion: 0.31
Nodes (3): date_range(), DateFormat, to_datetime()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "utils/__init__.py"
Cohesion: 0.16
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 79 - "AppCoordinator"
Cohesion: 0.08
Nodes (7): AppCoordinator, MainWindow, BackendServer, AppCoordinator, MenuHandler, MainWindow, main()

### Community 80 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.08
Nodes (16): format_brl(), DeliveryModel, DeliveryStatsModel, DeliverySummaryModel, PendentTableRowModel, _build_report(), DeliveryUseCase, _table_row() (+8 more)

### Community 81 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.26
Nodes (3): AppSession, AppInitUseCase, SheetsRepository

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "meta_conversion/presentation/controller.py"
Cohesion: 0.12
Nodes (4): FeatureEvents, MetaConversionSignals, MetaConversionController, MetaConversionViewModel

### Community 84 - "call"
Cohesion: 0.16
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, NoCachedCredentialsError, call()

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.12
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "StatusBarController"
Cohesion: 0.06
Nodes (11): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+3 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.15
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.18
Nodes (6): DaySummary, ProductCount, ProductsSummary, ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "validation.py"
Cohesion: 0.16
Nodes (14): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+6 more)

### Community 94 - "AuthRepository"
Cohesion: 0.19
Nodes (3): AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError

### Community 95 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 96 - "DSDialog"
Cohesion: 0.18
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.21
Nodes (3): DeliveriesSummary, DeliveryModel, DeliveryUseCase

### Community 98 - "PaymentsRepository"
Cohesion: 0.12
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 99 - "_usage.py"
Cohesion: 0.24
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.13
Nodes (5): save_text_file(), ReportControllerMixin, _ReportPopup, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (4): SheetColumnNotFoundError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.12
Nodes (6): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "payload.py"
Cohesion: 0.18
Nodes (5): build_event(), event_id_from_order_number(), event_time_from_payment_date(), DateFormat, to_datetime()

### Community 110 - "normalize_date"
Cohesion: 0.22
Nodes (4): InvalidDateFormatError, InvalidDateRangeError, _is_valid_date(), normalize_date()

### Community 111 - "unexpected_error"
Cohesion: 0.15
Nodes (4): _extract_sheet_id(), SheetModel, SheetsUseCase, SheetsViewModel

### Community 112 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 117 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.18
Nodes (9): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, DeliveryCount, OrderDetail, PendentOrder (+1 more)

### Community 120 - "API"
Cohesion: 0.20
Nodes (5): OrdersSummaryAPI, path(), RemoveSheetAPI, SelectSheetAPI, SummaryRepository

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 125 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.25
Nodes (3): clear_override(), configure(), override()

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.23
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 132 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 140 - "maria_cacau/core/storage/__init__.py"
Cohesion: 0.22
Nodes (3): StorageEvent, resolve(), StorageLocation

### Community 141 - "SummaryController"
Cohesion: 0.23
Nodes (4): ProductsSummaryModel, SummaryController, SummaryViewModel, Responsabilidade das classes

### Community 143 - "maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.13
Nodes (3): FeatureEvents, DeliverySignals, SummarySignals

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "summary/domain/use_case.py"
Cohesion: 0.23
Nodes (5): DayModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 148 - "NetworkError"
Cohesion: 0.12
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 149 - "MetaConversionView"
Cohesion: 0.07
Nodes (5): DSButton, DSButtonState, DSLabel, DSLoadingHandler, MetaConversionView

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 157 - ".get_by_date"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesService, ErrorModel

### Community 158 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "unexpected_error"
Cohesion: 0.08
Nodes (7): unexpected_error(), FeatureEvents, AuthSignals, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 161 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.21
Nodes (5): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel, SummaryUseCase

### Community 179 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py"
Cohesion: 0.33
Nodes (3): CpfValidationSignals, DeliverySignals, SummarySignals

### Community 180 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 182 - "dataclasses"
Cohesion: 0.14
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 185 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 186 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 187 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 189 - "sheets/presentation/controller.py"
Cohesion: 0.14
Nodes (5): _EventBus, AppEvent, _Observability, FeatureEvents, SheetsSignals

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

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 840 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **98 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DataSourceProtocol` connect `DataSourceProtocol` to `Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py`, `Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `ErrorModel` connect `ErrorModel` to `unexpected_error`, `design_system_legacy/components/__init__.py`, `maria_cacau/features/home/sub_features/delivery/data/repository.py`, `maria_cacau/core/error/errors.py`, `SummaryController`, `maria_cacau/features/home/sub_features/delivery/presentation/controller.py`, `maria_cacau/features/home/sub_features/delivery/data/repository.py`, `meta_conversion/presentation/controller.py`, `pyqt6_qtwidgets`, `sheets/presentation/controller.py`, `AuthRepository`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09666666666666666 - nodes in this community are weakly interconnected._