# Graph Report - Maria-Cacau-App  (2026-12-12)

## Corpus Check
- 249 files · ~25,130 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2387 nodes · 4521 edges · 201 communities (105 shown, 96 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 555 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d6ee1d59`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- .get_by_date
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- StatusBarView
- ConversionOrderModel
- Enum
- SheetCreateView
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SummaryView
- conversion/service.py
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- OrderMapper
- design_system_legacy/components/__init__.py
- typing
- app-ci.yml
- maria_cacau/core/network/__init__.py
- maria_cacau/core/error/errors.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- _utils.py
- clear-cache
- utils/__init__.py
- MenuHandler
- DeliveryController
- maria_cacau/features/auth/data/repository.py
- bump
- meta_conversion/presentation/controller.py
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- sidebar/domain/models.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SummaryViewModel
- pre-merge.yml
- validation.py
- maria_cacau/assets/__init__.py
- _SheetsGuard
- DSDialog
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- orders/service.py
- orders/service.py
- user_data
- shared/mapper.py
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- meta_conversion/data/repository.py
- SheetsController
- payments/response/schema.json
- API
- SecurityStorage
- errors/_handler.py
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- bump
- list/schema.json
- unexpected_error
- DSChart
- connect
- from_response
- unexpected_error
- DSButton
- pyqt6_qtgui
- code-standardize.yml
- DSLabel
- .get_by_period
- to_datetime
- design_system/components/chart/chart_widget.py
- pyqt6_qtwidgets
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- DeliveryView
- CacheStorage
- StorageHandler
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- storage/handler.py
- BackendError
- AuthUseCase
- SheetCreateView
- Backend
- maria_cacau/core/storage/__init__.py
- unexpected_error
- KeychainStorage
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- ErrorModel
- _SheetsViewModel
- policies
- summary/domain/use_case.py
- maria_cacau/core/network/__init__.py
- MetaConversionView
- pull_request_template.md
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- DSDateInput
- maria_cacau/features/home/sub_features/delivery/domain/models.py
- Maria Cacau — App
- deliveries/response/example.json
- HomeController
- .get_by_date
- DeliveryUseCase
- payments/response/example.json
- AuthViewModel
- maria_cacau/features/home/sub_features/summary/data/repository.py
- HomeFeaturesModel
- API
- SheetsMenuView
- maria_cacau/features/home/sub_features/summary/presentation/controller.py
- maria-cacau
- AppCoordinator
- maria_cacau/core/observability.py
- .get_by_date
- FileStorage
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- CacheStorage
- SummaryController
- item/example.json
- address
- financial
- maria_cacau/__init__.py
- sheets/presentation/controller.py
- DSTextView
- customer
- delivery
- receiver
- Delivery
- Summary
- customization
- item/schema.json
- list/example.json
- meta

## God Nodes (most connected - your core abstractions)
1. `ErrorModel` - 32 edges
2. `SheetModel` - 29 edges
3. `DataSourceError` - 28 edges
4. `HTTPResponse` - 28 edges
5. `_SheetsViewModel` - 27 edges
6. `API` - 26 edges
7. `MetaConversionView` - 25 edges
8. `unexpected_error()` - 24 edges
9. `SheetsController` - 23 edges
10. `DataSourceError` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `Como funciona` --references--> `BackendServer`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/_server.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (201 total, 96 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.10
Nodes (7): DeliveriesSummary, DeliveryCount, PendentOrder, CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 2 - ".get_by_date"
Cohesion: 0.14
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent()

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.15
Nodes (4): API, entity(), HTTPRequest, HTTPResponse

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.21
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.07
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 11 - "StatusBarView"
Cohesion: 0.10
Nodes (4): MainWindow, StatusBarState, StatusBarController, StatusBarView

### Community 12 - "ConversionOrderModel"
Cohesion: 0.23
Nodes (3): OrderMapper, ConversionOrderModel, ConversionState

### Community 13 - "Enum"
Cohesion: 0.20
Nodes (5): DSDialogIcon, DSDialogModel, DSButtonState, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.18
Nodes (9): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), log_usage() (+1 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.12
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 41 - "SummaryView"
Cohesion: 0.16
Nodes (4): ProductsSummaryModel, _current_week(), _number(), SummaryView

### Community 55 - "conversion/service.py"
Cohesion: 0.18
Nodes (5): SheetCols, ConversionEvent, SheetStatus, ConversionRepository, ConversionService

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (17): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+9 more)

### Community 66 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 68 - "design_system_legacy/components/__init__.py"
Cohesion: 0.18
Nodes (5): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, asset()

### Community 69 - "typing"
Cohesion: 0.16
Nodes (3): MetaConversionSignals, MetaConversionUseCase, MetaConversionViewModel

### Community 70 - "app-ci.yml"
Cohesion: 0.17
Nodes (11): permissions, uses, with, jobs, app-ci, name, on, pull_request (+3 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.14
Nodes (7): Como funciona, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 72 - "maria_cacau/core/error/errors.py"
Cohesion: 0.22
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 73 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.13
Nodes (5): Services, DeliveriesAPI, PaymentsPendentAPI, OrdersRepository, ErrorMapper

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetTabs, ApiUsage, current_api_usage(), start_api_usage()

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "_utils.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "utils/__init__.py"
Cohesion: 0.12
Nodes (10): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+2 more)

### Community 80 - "DeliveryController"
Cohesion: 0.14
Nodes (3): DeliverySummaryModel, DeliveryController, DeliveryView

### Community 81 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.16
Nodes (4): ConnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 84 - "call"
Cohesion: 0.14
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call()

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.12
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "sidebar/domain/models.py"
Cohesion: 0.16
Nodes (6): SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items(), SidebarView

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 91 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "validation.py"
Cohesion: 0.15
Nodes (14): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+6 more)

### Community 94 - "maria_cacau/assets/__init__.py"
Cohesion: 0.12
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 95 - "_SheetsGuard"
Cohesion: 0.11
Nodes (7): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetFieldNotWritableError, SheetIdInvalidError, _SheetsGuard

### Community 97 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.19
Nodes (4): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel

### Community 98 - "orders/service.py"
Cohesion: 0.16
Nodes (3): OrderNotFoundError, OrdersRepository, OrdersService

### Community 99 - "orders/service.py"
Cohesion: 0.22
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, Order

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (4): SheetColumnNotFoundError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "meta_conversion/data/repository.py"
Cohesion: 0.16
Nodes (3): ConversionAPI, OrderAPI, MetaConversionRepository

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "API"
Cohesion: 0.11
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, RemoveSheetAPI, SelectSheetAPI

### Community 109 - "SecurityStorage"
Cohesion: 0.18
Nodes (4): StorageIndex, resolve(), StorageLocation, SecurityStorage

### Community 110 - "errors/_handler.py"
Cohesion: 0.16
Nodes (3): UnexpectedSheetStructureError, _is_valid_date(), normalize_date()

### Community 111 - "unexpected_error"
Cohesion: 0.19
Nodes (4): _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 112 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 116 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 117 - "connect"
Cohesion: 0.22
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.13
Nodes (11): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, OrderDetail (+3 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 120 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 124 - ".get_by_period"
Cohesion: 0.28
Nodes (4): _cast_numeric(), OrdersSummaryRepository, _to_dataframe(), get_orders()

### Community 127 - "pyqt6_qtwidgets"
Cohesion: 0.15
Nodes (5): AppCoordinator, BackendServer, configure(), AppInitUseCase, main()

### Community 128 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 132 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 139 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 141 - "unexpected_error"
Cohesion: 0.17
Nodes (4): unexpected_error(), SummaryUseCase, SummaryViewModel, Responsabilidade das classes

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 147 - "summary/domain/use_case.py"
Cohesion: 0.29
Nodes (6): DaySummary, ProductRowModel, SummaryStatsModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 148 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.13
Nodes (8): clear_override(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.21
Nodes (4): format_brl(), format_int(), PendentTableRowModel, _table_row()

### Community 153 - "maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.28
Nodes (5): DeliveriesMapper, PaymentsMapper, DeliveriesSummary, DeliveryCount, PendentRowModel

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 156 - "HomeController"
Cohesion: 0.27
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 157 - ".get_by_date"
Cohesion: 0.18
Nodes (3): DeliveriesRepository, DeliveriesService, ErrorModel

### Community 158 - "DeliveryUseCase"
Cohesion: 0.27
Nodes (6): DeliveryModel, DeliveryStatsModel, _build_report(), DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "AuthViewModel"
Cohesion: 0.07
Nodes (6): FeatureEvents, AuthSignals, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 161 - "maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.29
Nodes (4): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderDetail

### Community 163 - "API"
Cohesion: 0.27
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 182 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.05
Nodes (13): connect(), disconnect(), AuthService, put_conversion(), DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries() (+5 more)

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
Cohesion: 0.16
Nodes (4): _EventBus, AppSession, FeatureEvents, SheetsSignals

### Community 191 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 192 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 193 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 194 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 195 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 828 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **96 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `main()` connect `pyqt6_qtwidgets` to `AppCoordinator`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `DeliveryView`, `Enum`, `AuthController`, `SummaryView`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09852216748768473 - nodes in this community are weakly interconnected._