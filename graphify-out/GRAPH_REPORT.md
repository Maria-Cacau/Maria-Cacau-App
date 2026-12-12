# Graph Report - Maria-Cacau-App  (2026-12-12)

## Corpus Check
- 240 files · ~23,783 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2323 nodes · 4406 edges · 198 communities (94 shown, 104 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 550 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `01f5893d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- .get_by_date
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- StatusBarView
- ConversionOrderModel
- Enum
- SheetCreateView
- DSChart
- .get_by_period
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SummaryController
- SheetsRepository
- maria_cacau/backend/data_source/errors/_errors.py
- maria_cacau/features/cpf_validation/presentation/controller.py
- typing
- design_system_legacy/components/__init__.py
- meta_conversion/presentation/controller.py
- maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- maria_cacau/core/network/__init__.py
- maria_cacau/core/error/errors.py
- maria_cacau/features/home/sub_features/delivery/data/repository.py
- maria_cacau/backend/data_source/__init__.py
- deliveries/response/schema.json
- _utils.py
- clear-cache
- conversion/service.py
- AppCoordinator
- maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py
- maria_cacau/features/auth/data/repository.py
- bump
- conversion/errors.py
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- clear-cache
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- DeliveryView
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py
- pre-merge.yml
- utils/__init__.py
- HomeController
- StatusBarController
- DSDialog
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- ._to_dataframe
- orders/route.py
- user_data
- shared/mapper.py
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- error_mapper.py
- SheetsController
- payments/response/schema.json
- API
- StorageHandler
- DeliveryController
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- API
- list/schema.json
- maria_cacau/core/storage/__init__.py
- DSChart
- connect
- from_response
- unexpected_error
- DSButton
- KeychainStorage
- code-standardize.yml
- sheets/presentation/controller.py
- FileStorage
- SecurityStorage
- _SheetsGuard
- validation.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- DeliveryView
- CacheStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/view.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- storage/handler.py
- BackendError
- AuthUseCase
- SheetCreateView
- Backend
- errors/_handler.py
- CacheStorage
- ErrorModel
- DSGroupBox
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py
- _SheetsViewModel
- policies
- DeliveryViewModel
- maria_cacau/core/network/__init__.py
- MetaConversionView
- pull_request_template.md
- Delivery
- DSDateInput
- DSTextView
- Maria Cacau — App
- deliveries/response/example.json
- meta_conversion/presentation/viewmodel.py
- .get_by_date
- unexpected_error
- payments/response/example.json
- AuthViewModel
- payload.py
- HomeFeaturesModel
- StorageIndex
- StatusBarController
- maria_cacau/core/observability.py
- maria-cacau
- to_datetime
- AuthView
- .get_by_date
- _security.py
- maria_cacau/backend/_server.py
- item/example.json
- address
- financial
- maria_cacau/features/auth/domain/events.py
- FeatureEvents
- customer
- delivery
- receiver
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
8. `SheetsController` - 23 edges
9. `unexpected_error()` - 20 edges
10. `DSChart` - 20 edges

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

## Communities (198 total, 104 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 2 - ".get_by_date"
Cohesion: 0.14
Nodes (4): get_deliveries(), DeliveriesMapper, to_response(), get_payments_pendent()

### Community 3 - "AuthController"
Cohesion: 0.17
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.14
Nodes (5): API, entity(), HTTPMethod, HTTPRequest, HTTPResponse

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.13
Nodes (5): DisconnectAuthAPI, OrdersSummaryAPI, path(), SummaryRepository, NoCachedCredentialsError

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.07
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "ConversionOrderModel"
Cohesion: 0.17
Nodes (4): OrderMapper, MetaConversionRepository, ConversionOrderModel, ConversionState

### Community 13 - "Enum"
Cohesion: 0.19
Nodes (4): DSButtonState, DSChartType, Services, FeatureEvents

### Community 16 - ".get_by_period"
Cohesion: 0.28
Nodes (4): _cast_numeric(), OrdersSummaryRepository, _to_dataframe(), get_orders()

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 41 - "SummaryController"
Cohesion: 0.06
Nodes (22): Services, OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail, ProductCount (+14 more)

### Community 55 - "SheetsRepository"
Cohesion: 0.20
Nodes (4): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (18): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+10 more)

### Community 66 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 67 - "typing"
Cohesion: 0.14
Nodes (5): clear_override(), configure(), get_client(), override(), NetworkNotConfiguredError

### Community 68 - "design_system_legacy/components/__init__.py"
Cohesion: 0.09
Nodes (8): DSDialog, DSDialogIcon, DSDialogModel, DSComboBox, DSDateInput, DSTextInput, DSTextView, asset()

### Community 69 - "meta_conversion/presentation/controller.py"
Cohesion: 0.14
Nodes (3): FeatureEvents, MetaConversionSignals, MetaConversionController

### Community 70 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.14
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.14
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 72 - "maria_cacau/core/error/errors.py"
Cohesion: 0.15
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), unexpected_error()

### Community 73 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.12
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentOrder

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.15
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "_utils.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "conversion/service.py"
Cohesion: 0.15
Nodes (5): ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 79 - "AppCoordinator"
Cohesion: 0.08
Nodes (7): AppCoordinator, MainWindow, BackendServer, AppCoordinator, MenuHandler, MainWindow, main()

### Community 80 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.19
Nodes (6): DeliveryModel, DeliveryViewData, DeliverySignals, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 81 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.11
Nodes (6): AppSession, ConnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "conversion/errors.py"
Cohesion: 0.26
Nodes (7): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, _Credentials, MetaRepository

### Community 84 - "call"
Cohesion: 0.17
Nodes (4): ConnectAuthAPI, AuthRepository, AppInitUseCase, call()

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.12
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "clear-cache"
Cohesion: 0.10
Nodes (19): secrets, uses, with, default, description, required, type, clear-cache (+11 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 91 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.17
Nodes (7): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 94 - "HomeController"
Cohesion: 0.30
Nodes (3): HomeController, HomeFeaturesModel, HomeView

### Community 95 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 96 - "DSDialog"
Cohesion: 0.18
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.19
Nodes (5): DeliveriesSummary, DeliveryCount, DeliveryModel, PendentOrder, DeliveryUseCase

### Community 99 - "orders/route.py"
Cohesion: 0.19
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, Order

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "shared/mapper.py"
Cohesion: 0.16
Nodes (11): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+3 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (4): SheetColumnNotFoundError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "API"
Cohesion: 0.10
Nodes (4): API, DisconnectAuthAPI, ConversionAPI, OrderAPI

### Community 111 - "unexpected_error"
Cohesion: 0.19
Nodes (3): SheetModel, SheetsUseCase, SheetsViewModel

### Community 112 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 113 - "API"
Cohesion: 0.24
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 116 - "DSChart"
Cohesion: 0.16
Nodes (3): DSChartType, DSChart, _short_label()

### Community 117 - "connect"
Cohesion: 0.20
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.24
Nodes (6): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, http_error()

### Community 120 - "DSButton"
Cohesion: 0.14
Nodes (3): DSButton, DSButtonState, DSLoadingHandler

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "sheets/presentation/controller.py"
Cohesion: 0.11
Nodes (4): _EventBus, AuthSignals, AuthController, SheetsSignals

### Community 125 - "SecurityStorage"
Cohesion: 0.32
Nodes (3): resolve(), StorageLocation, SecurityStorage

### Community 126 - "_SheetsGuard"
Cohesion: 0.11
Nodes (8): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard, normalize_date()

### Community 127 - "validation.py"
Cohesion: 0.22
Nodes (7): NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal()

### Community 128 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 132 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (5): _cast_numeric(), PaymentsRepository, _to_dataframe(), PaymentsMapper, PaymentsService

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 139 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py"
Cohesion: 0.33
Nodes (3): CpfValidationSignals, DeliverySignals, SummarySignals

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.14
Nodes (5): ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError, HTTPMethod

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 151 - "Delivery"
Cohesion: 0.40
Nodes (4): Arquitetura, Delivery, Fluxo de erro, Fluxo principal

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 157 - ".get_by_date"
Cohesion: 0.18
Nodes (3): DeliveriesRepository, DeliveriesService, ErrorModel

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 161 - "payload.py"
Cohesion: 0.33
Nodes (3): build_event(), event_id_from_order_number(), event_time_from_payment_date()

### Community 182 - "maria_cacau/backend/_server.py"
Cohesion: 0.06
Nodes (18): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), connect(), disconnect() (+10 more)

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

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 806 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **104 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `main()` connect `AppCoordinator` to `maria_cacau/core/network/__init__.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `DeliveryView`, `AuthController`, `SummaryView`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `.get_by_date` be split into smaller, more focused modules?**
  _Cohesion score 0.14166666666666666 - nodes in this community are weakly interconnected._