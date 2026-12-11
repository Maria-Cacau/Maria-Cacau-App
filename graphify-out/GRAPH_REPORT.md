# Graph Report - Maria-Cacau-App  (2026-12-11)

## Corpus Check
- 216 files · ~22,507 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2224 nodes · 4149 edges · 189 communities (91 shown, 98 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 530 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `64a0b599`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py
- .get_by_date
- AuthController
- Maria-Cacau-Contagem/maria_cacau/core/network/_request.py
- SheetsRepository
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- StatusBarController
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
- maria_cacau/backend/features/auth/route.py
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
- orders/route.py
- user_data
- shared/mapper.py
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- meta_conversion/data/repository.py
- SheetsController
- payments/response/schema.json
- API
- StorageHandler
- DeliveryController
- unexpected_error
- Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py
- API
- list/schema.json
- _security.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- connect
- from_response
- unexpected_error
- OrderMapper
- KeychainStorage
- code-standardize.yml
- sheets/presentation/controller.py
- FileStorage
- SecurityStorage
- MenuHandler
- maria_cacau/features/sheets/presentation/viewmodel.py
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- DeliveryView
- CacheStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- GoogleSheetsDataSource
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- storage/handler.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/auth/route.py
- AuthUseCase
- SheetCreateView
- Backend
- Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py
- CacheStorage
- ErrorModel
- _usage.py
- Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py
- _SheetsViewModel
- policies
- DeliveryViewModel
- NetworkError
- MetaConversionView
- pull_request_template.md
- Delivery
- DSDateInput
- DSTextView
- Maria Cacau — App
- deliveries/response/example.json
- .initialize
- .json
- AppCoordinator
- payments/response/example.json
- maria_cacau/features/auth/presentation/controller.py
- maria_cacau/backend/features/sheet/route.py
- HomeFeaturesModel
- Maria-Cacau-Contagem/maria_cacau/design_system/components/buttons/states.py
- maria-cacau
- BackendError
- item/example.json
- address
- financial
- customer
- delivery
- receiver
- Maria-Cacau-Contagem/maria_cacau/design_system/components/chart/chart_widget.py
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
10. `DataSourceError` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorModel`  [INFERRED]
  maria_cacau/features/home/sub_features/summary/README.md → maria_cacau/core/error/models.py
- `Responsabilidade das classes` --references--> `ErrorMapper`  [INFERRED]
  maria_cacau/features/home/sub_features/delivery/README.md → maria_cacau/features/_shared/error_mapper.py

## Import Cycles
- 2-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/__init__.py`
- 2-file cycle: `maria_cacau/core/network/__init__.py -> maria_cacau/core/network/_client.py -> maria_cacau/core/network/__init__.py`
- 3-file cycle: `/Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_google_sheets.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/_viewmodel.py -> /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/backend/data_source/__init__.py`
- 3-file cycle: `maria_cacau/backend/data_source/__init__.py -> maria_cacau/backend/data_source/_google_sheets.py -> maria_cacau/backend/data_source/_viewmodel.py -> maria_cacau/backend/data_source/__init__.py`

## Communities (189 total, 98 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 2 - ".get_by_date"
Cohesion: 0.14
Nodes (4): get_deliveries(), to_response(), get_payments_pendent(), get_orders()

### Community 3 - "AuthController"
Cohesion: 0.16
Nodes (3): AuthController, AuthView, AuthViewModel

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/_request.py"
Cohesion: 0.25
Nodes (3): API, HTTPMethod, HTTPRequest

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.16
Nodes (4): OrdersSummaryAPI, path(), SummaryRepository, NoCachedCredentialsError

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 11 - "StatusBarController"
Cohesion: 0.09
Nodes (4): MainWindow, StatusBarState, StatusBarController, StatusBarView

### Community 12 - "ConversionOrderModel"
Cohesion: 0.11
Nodes (6): OrderMapper, MetaConversionRepository, ConversionOrderModel, ConversionState, MetaConversionUseCase, MetaConversionViewModel

### Community 13 - "Enum"
Cohesion: 0.27
Nodes (4): DSDialogIcon, DSDialogModel, Services, FeatureEvents

### Community 16 - ".get_by_period"
Cohesion: 0.32
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.06
Nodes (17): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, DeliveriesMapper, DeliveriesService (+9 more)

### Community 32 - "maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 41 - "SummaryController"
Cohesion: 0.06
Nodes (20): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, FeatureEvents, DaySummary, OrderDetail, ProductCount, ProductsSummary (+12 more)

### Community 55 - "SheetsRepository"
Cohesion: 0.24
Nodes (4): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.07
Nodes (24): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+16 more)

### Community 66 - "maria_cacau/features/cpf_validation/presentation/controller.py"
Cohesion: 0.08
Nodes (13): FeatureEvents, CpfValidationResult, CpfValidationSignals, CpfValidationUseCase, _is_valid_cpf(), CpfValidationController, CpfValidationView, CpfValidationViewModel (+5 more)

### Community 67 - "typing"
Cohesion: 0.15
Nodes (3): AuthSignals, DeliverySignals, SummarySignals

### Community 68 - "maria_cacau/backend/features/auth/route.py"
Cohesion: 0.24
Nodes (3): connect(), disconnect(), AuthService

### Community 70 - "maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.09
Nodes (12): Como funciona, BackendServer, HTTPClientContract, LocalClient, clear_override(), configure(), override(), ErrorMessages (+4 more)

### Community 72 - "maria_cacau/core/error/errors.py"
Cohesion: 0.22
Nodes (6): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok()

### Community 73 - "maria_cacau/features/home/sub_features/delivery/data/repository.py"
Cohesion: 0.14
Nodes (8): DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, DeliveriesSummary, DeliveryCount, PendentOrder

### Community 74 - "maria_cacau/backend/data_source/__init__.py"
Cohesion: 0.14
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 76 - "_utils.py"
Cohesion: 0.11
Nodes (8): InvalidDateRangeError, _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_ranges()

### Community 77 - "clear-cache"
Cohesion: 0.09
Nodes (21): uses, with, default, description, required, type, clear-cache, jobs (+13 more)

### Community 78 - "conversion/service.py"
Cohesion: 0.14
Nodes (6): OrderNotFoundError, ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 79 - "AppCoordinator"
Cohesion: 0.14
Nodes (4): AppCoordinator, AppEvent, _Observability, main()

### Community 80 - "maria_cacau/features/home/sub_features/delivery/presentation/viewmodel.py"
Cohesion: 0.22
Nodes (5): DeliveryModel, DeliveryViewData, DeliveryUseCase, DeliveryViewModel, Responsabilidade das classes

### Community 81 - "maria_cacau/features/auth/data/repository.py"
Cohesion: 0.14
Nodes (5): ConnectAuthAPI, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError, AppInitUseCase

### Community 82 - "bump"
Cohesion: 0.11
Nodes (18): description, options, required, type, bump, jobs, pr-release, name (+10 more)

### Community 83 - "conversion/errors.py"
Cohesion: 0.17
Nodes (13): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+5 more)

### Community 84 - "call"
Cohesion: 0.19
Nodes (4): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, call()

### Community 85 - "SummaryView"
Cohesion: 0.16
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.12
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "clear-cache"
Cohesion: 0.11
Nodes (17): uses, with, default, description, required, type, clear-cache, jobs (+9 more)

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.15
Nodes (5): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages

### Community 91 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.20
Nodes (7): DaySummary, OrderDetail, ProductCount, ProductsSummary, ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 93 - "utils/__init__.py"
Cohesion: 0.09
Nodes (13): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+5 more)

### Community 94 - "HomeController"
Cohesion: 0.18
Nodes (4): HomeController, HomeFeaturesModel, HomeView, asset()

### Community 95 - "StatusBarController"
Cohesion: 0.16
Nodes (3): StatusBarState, StatusBarController, StatusBarView

### Community 97 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.15
Nodes (5): DeliveriesSummary, DeliveryCount, DeliveryModel, PendentOrder, DeliveryUseCase

### Community 99 - "orders/route.py"
Cohesion: 0.16
Nodes (7): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, Order

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "shared/mapper.py"
Cohesion: 0.31
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Meta, PaymentItem (+2 more)

### Community 102 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (5): SheetColumnNotFoundError, handle_api(), normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "meta_conversion/data/repository.py"
Cohesion: 0.20
Nodes (3): HTTPResponseError, Services, ErrorMapper

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "API"
Cohesion: 0.09
Nodes (5): API, HTTPMethod, DisconnectAuthAPI, ConversionAPI, OrderAPI

### Community 111 - "unexpected_error"
Cohesion: 0.16
Nodes (4): unexpected_error(), SheetModel, SheetsUseCase, SheetsViewModel

### Community 112 - "Maria-Cacau-Contagem/maria_cacau/core/network/_errors.py"
Cohesion: 0.18
Nodes (5): get_client(), HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 113 - "API"
Cohesion: 0.29
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "_security.py"
Cohesion: 0.15
Nodes (4): StorageEvent, StorageKey, resolve(), StorageLocation

### Community 117 - "connect"
Cohesion: 0.20
Nodes (3): connect(), CpfValidationController, CpfValidationView

### Community 118 - "from_response"
Cohesion: 0.24
Nodes (6): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, http_error()

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 122 - "code-standardize.yml"
Cohesion: 0.14
Nodes (13): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+5 more)

### Community 128 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.17
Nodes (3): clear_override(), configure(), override()

### Community 132 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 134 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 139 - "Backend"
Cohesion: 0.29
Nodes (6): Auth — `/auth`, Backend, Erros, Orders — `/orders`, Rotas disponíveis, Sheet — `/sheet`

### Community 140 - "Maria-Cacau-Contagem/maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.28
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 143 - "_usage.py"
Cohesion: 0.24
Nodes (5): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking()

### Community 144 - "Maria-Cacau-Contagem/maria_cacau/features/cpf_validation/domain/signals.py"
Cohesion: 0.32
Nodes (3): CpfValidationSignals, DeliverySignals, SummarySignals

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "NetworkError"
Cohesion: 0.20
Nodes (4): get_client(), HTTPRequestError, NetworkError, NetworkNotConfiguredError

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

### Community 157 - ".json"
Cohesion: 0.33
Nodes (3): BackendServer, entity(), HTTPResponse

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "maria_cacau/features/auth/presentation/controller.py"
Cohesion: 0.08
Nodes (6): _EventBus, FeatureEvents, AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 161 - "maria_cacau/backend/features/sheet/route.py"
Cohesion: 0.18
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 182 - "BackendError"
Cohesion: 0.24
Nodes (7): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 771 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **98 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `main()` connect `AppCoordinator` to `AuthController`, `AppCoordinator`, `maria_cacau/core/network/__init__.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DataSourceError` connect `maria_cacau/backend/data_source/errors/_errors.py` to `_SheetsViewModel`, `maria_cacau/backend/data_source/__init__.py`, `_utils.py`, `conversion/service.py`, `BackendError`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SheetModel` (e.g. with `SheetsRepository` and `SheetsUseCase`) actually correct?**
  _`SheetModel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `.get_by_date` be split into smaller, more focused modules?**
  _Cohesion score 0.13970588235294118 - nodes in this community are weakly interconnected._