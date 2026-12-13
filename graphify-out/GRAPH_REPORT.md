# Graph Report - Maria-Cacau-App  (2026-12-13)

## Corpus Check
- 219 files · ~25,622 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 7, .icns 1, .ico 1)

## Summary
- 2377 nodes · 4543 edges · 187 communities (94 shown, 93 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 570 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `17d28a25`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py
- maria_cacau/core/observability.py
- payload.py
- Maria-Cacau-Contagem/maria_cacau/core/network/api.py
- SheetsRepository
- StatusBarController
- .log
- DSButton
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py
- DataSourceProtocol
- _SheetsSection
- MetaConversionView
- Enum
- unexpected_error
- DSChart
- maria_cacau/backend/_server.py
- Maria-Cacau-Contagem/maria_cacau/core/error/errors.py
- SecurityStorage
- AppSession
- Maria-Cacau-Contagem/maria_cacau/backend/utils/numbers.py
- maria_cacau/features/home/sub_features/delivery/domain/use_case.py
- SummaryView
- errors/_handler.py
- maria_cacau/backend/data_source/errors/_errors.py
- .pre_login
- _make_day_group
- SettingsController
- AuthUseCase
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
- HTTPRequest
- call
- SummaryView
- GoogleSheetsDataSource
- DataSourceProtocol
- Maria-Cacau-Contagem/maria_cacau/core/network/_config.py
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py
- SummaryViewModel
- pre-merge.yml
- maria_cacau/backend/data_source/_viewmodel.py
- AuthRepository
- DSDateInput
- DSDialog
- _SheetsGuard
- shared/mapper.py
- Summary
- user_data
- ReportControllerMixin
- _SheetsViewModel
- Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py
- attributes
- API
- to_response
- payments/response/schema.json
- conversion/service.py
- StorageIndex
- AuthController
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
- API
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py
- SecurityStorage
- SummaryUseCase
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py
- .get_by_period
- DeliveryView
- CacheStorage
- StorageHandler
- orders/service.py
- GoogleSheetsDataSource
- cpf_validation/presentation/controller.py
- BackendError
- .get_by_date
- meta_conversion/presentation/controller.py
- typing
- _events.py
- maria_cacau/features/home/sub_features/summary/domain/events.py
- KeychainStorage
- Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- ._cast_numeric
- _SheetsViewModel
- policies
- format_int
- Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py
- maria_cacau/core/storage/__init__.py
- pull_request_template.md
- API
- Maria Cacau — App
- deliveries/response/example.json
- CacheStorage
- Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py
- design_system/components/chart/chart_widget.py
- payments/response/example.json
- settings/presentation/controller.py
- maria_cacau/features/home/sub_features/summary/domain/models.py
- HomeFeaturesModel
- maria_cacau/features/home/sub_features/delivery/presentation/controller.py
- maria-cacau
- _SecuritySection
- FileStorage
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

## God Nodes (most connected - your core abstractions)
1. `ErrorModel` - 31 edges
2. `MetaConversionView` - 29 edges
3. `_SheetsViewModel` - 28 edges
4. `DataSourceError` - 28 edges
5. `HTTPResponse` - 28 edges
6. `SettingsController` - 28 edges
7. `_SheetsSection` - 27 edges
8. `API` - 26 edges
9. `SummaryView` - 26 edges
10. `unexpected_error()` - 24 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `AppCoordinator`  [INFERRED]
  maria_cacau/__main__.py → /Users/kings/Documents/GitHub/Maria-Cacau-Contagem/maria_cacau/app/coordinator.py
- `Orders — `/orders`` --references--> `Order`  [INFERRED]
  maria_cacau/backend/README.md → maria_cacau/backend/shared/models.py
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

## Communities (187 total, 93 thin omitted)

### Community 0 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+11 more)

### Community 1 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py"
Cohesion: 0.12
Nodes (7): DeliveriesSummary, DeliveryCount, DeliveryModel, DeliveryViewData, PendentOrder, DeliveryUseCase, DeliveryViewModel

### Community 3 - "payload.py"
Cohesion: 0.22
Nodes (4): build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_decimal()

### Community 4 - "Maria-Cacau-Contagem/maria_cacau/core/network/api.py"
Cohesion: 0.15
Nodes (4): API, entity(), HTTPRequest, HTTPResponse

### Community 5 - "SheetsRepository"
Cohesion: 0.21
Nodes (5): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel

### Community 6 - "StatusBarController"
Cohesion: 0.06
Nodes (12): HomeController, HomeFeaturesModel, HomeView, SidebarItem, SidebarItemModel, SidebarScreen, SidebarController, make_sidebar_items() (+4 more)

### Community 9 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/shared/models.py"
Cohesion: 0.17
Nodes (10): Address, Customer, Customization, Delivery, Event, Financial, Order, PaymentItem (+2 more)

### Community 10 - "DataSourceProtocol"
Cohesion: 0.07
Nodes (5): AuthService, DataSourceProtocol, remove_sheet(), select_sheet(), SheetService

### Community 12 - "MetaConversionView"
Cohesion: 0.06
Nodes (19): format_brl(), ConversionNoticeModel, ConversionOrderModel, ConversionRowModel, ConversionScreenModel, ConversionState, NoticeLevel, _build_screen() (+11 more)

### Community 13 - "Enum"
Cohesion: 0.28
Nodes (3): DSButtonState, Services, FeatureEvents

### Community 16 - "maria_cacau/backend/_server.py"
Cohesion: 0.06
Nodes (18): ApiUsage, current_api_usage(), start_api_usage(), BackendError, generic_mapper(), translate(), connect(), disconnect() (+10 more)

### Community 17 - "Maria-Cacau-Contagem/maria_cacau/core/error/errors.py"
Cohesion: 0.17
Nodes (5): AppError, certificado_limpo(), certificado_ok(), planilha_conectada(), planilha_ok()

### Community 32 - "maria_cacau/features/home/sub_features/delivery/domain/use_case.py"
Cohesion: 0.05
Nodes (26): Services, DeliveriesAPI, PaymentsPendentAPI, DeliveriesMapper, PaymentsMapper, OrdersRepository, CarrierRowModel, DeliveriesSummary (+18 more)

### Community 41 - "SummaryView"
Cohesion: 0.18
Nodes (4): _current_week(), _make_groups_layout(), _make_groups_page(), SummaryView

### Community 55 - "errors/_handler.py"
Cohesion: 0.17
Nodes (6): date_range(), DateFormat, normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 65 - "maria_cacau/backend/data_source/errors/_errors.py"
Cohesion: 0.10
Nodes (18): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFormatError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, NetworkTimeoutError (+10 more)

### Community 67 - "_make_day_group"
Cohesion: 0.23
Nodes (6): DayModel, _make_day_band(), _make_day_group(), _make_group_header(), _make_group_table(), _make_order_group()

### Community 70 - "app-ci.yml"
Cohesion: 0.20
Nodes (9): permissions, uses, jobs, app-ci, name, on, pull_request, permissions (+1 more)

### Community 71 - "maria_cacau/core/network/__init__.py"
Cohesion: 0.12
Nodes (9): clear_override(), configure(), get_client(), override(), ErrorMessages, HTTPRequestError, HTTPResponseError, NetworkError (+1 more)

### Community 72 - "ErrorModel"
Cohesion: 0.11
Nodes (7): AppError, certificado_limpo(), certificado_ok(), http_error(), planilha_conectada(), planilha_ok(), ErrorModel

### Community 73 - "dataclasses"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 74 - "maria_cacau/backend/data_source/_viewmodel.py"
Cohesion: 0.17
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 75 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 77 - "clear-cache"
Cohesion: 0.08
Nodes (23): secrets, uses, with, default, description, required, type, clear-cache (+15 more)

### Community 78 - "validation.py"
Cohesion: 0.17
Nodes (13): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+5 more)

### Community 79 - "settings/domain/use_case.py"
Cohesion: 0.17
Nodes (6): LinkCheck, LinkCheckModel, SettingsScreenModel, SheetRowModel, SettingsUseCase, SettingsViewModel

### Community 80 - "utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 81 - "SheetsRepository"
Cohesion: 0.18
Nodes (6): RemoveSheetAPI, SelectSheetAPI, _extract_sheet_id(), SheetsRepository, SheetModel, SheetsUseCase

### Community 82 - "bump"
Cohesion: 0.10
Nodes (20): description, options, required, type, bump, jobs, pr-release, name (+12 more)

### Community 83 - "HTTPRequest"
Cohesion: 0.15
Nodes (8): Como funciona, BackendServer, HTTPClientContract, LocalClient, NetworkEvent, track(), HTTPRequest, HTTPResponse

### Community 84 - "call"
Cohesion: 0.14
Nodes (5): ConnectAuthAPI, DisconnectAuthAPI, AuthRepository, AppInitUseCase, call()

### Community 85 - "SummaryView"
Cohesion: 0.14
Nodes (3): DSComboBox, DSLabel, SummaryView

### Community 86 - "GoogleSheetsDataSource"
Cohesion: 0.12
Nodes (3): GoogleSheetsDataSource, SheetNormalizer, track_api_usage()

### Community 88 - "Maria-Cacau-Contagem/maria_cacau/core/network/_config.py"
Cohesion: 0.20
Nodes (4): clear_override(), configure(), get_client(), override()

### Community 89 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/sheet_mapper.py"
Cohesion: 0.14
Nodes (6): PaymentCols, ProductCols, SheetCols, SheetTabs, ErrorMessages, HTTPMethod

### Community 90 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/service.py"
Cohesion: 0.18
Nodes (3): get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 91 - "SummaryViewModel"
Cohesion: 0.33
Nodes (3): ProductsViewData, _products_lines(), SummaryViewModel

### Community 92 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 94 - "AuthRepository"
Cohesion: 0.16
Nodes (4): AppSession, AuthRepository, InvalidMetaCredentialsError, NoCachedCredentialsError

### Community 96 - "DSDialog"
Cohesion: 0.17
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 97 - "_SheetsGuard"
Cohesion: 0.11
Nodes (8): CredentialsFileNotFoundError, CredentialsSaveError, InvalidDateFormatError, InvalidDateRangeError, SheetIdInvalidError, _is_valid_date(), _SheetsGuard, normalize_date()

### Community 98 - "shared/mapper.py"
Cohesion: 0.06
Nodes (24): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, OrderMapper, Auth — `/auth` (+16 more)

### Community 99 - "Summary"
Cohesion: 0.40
Nodes (4): Arquitetura, Fluxo de erro, Fluxo principal, Summary

### Community 100 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 101 - "ReportControllerMixin"
Cohesion: 0.14
Nodes (4): save_text_file(), ReportControllerMixin, _ReportResult, _ReportView

### Community 102 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (4): SheetColumnNotFoundError, handle_api(), normalize_order_number(), _SheetsViewModel

### Community 103 - "Maria-Cacau-Contagem/maria_cacau/backend/data_source/_normalizer.py"
Cohesion: 0.21
Nodes (7): _fix_prod4(), normalize(), _rename_at(), _rename_keys(), SheetNormalizer, fetch(), UnexpectedSheetStructureError

### Community 104 - "attributes"
Cohesion: 0.12
Nodes (16): description, label, options, placeholder, value, body, attributes, id (+8 more)

### Community 105 - "API"
Cohesion: 0.12
Nodes (5): ConversionAPI, OrderAPI, OrderMapper, MetaConversionRepository, ErrorMapper

### Community 106 - "to_response"
Cohesion: 0.29
Nodes (3): get_deliveries(), to_response(), get_orders()

### Community 107 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 108 - "conversion/service.py"
Cohesion: 0.15
Nodes (5): ConversionEvent, SheetStatus, ConversionRepository, put_conversion(), ConversionService

### Community 110 - "AuthController"
Cohesion: 0.11
Nodes (4): AuthUseCase, AuthController, AuthView, AuthViewModel

### Community 113 - "bump"
Cohesion: 0.07
Nodes (26): secrets, uses, with, default, description, options, required, type (+18 more)

### Community 114 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 115 - "StatusBarController"
Cohesion: 0.06
Nodes (8): AppCoordinator, MainWindow, BackendServer, StatusBarState, MenuHandler, MainWindow, StatusBarController, StatusBarView

### Community 116 - "NetworkError"
Cohesion: 0.22
Nodes (4): HTTPRequestError, HTTPResponseError, NetworkError, NetworkNotConfiguredError

### Community 117 - "connect"
Cohesion: 0.12
Nodes (4): connect(), CpfValidationController, CpfValidationView, SheetCreateView

### Community 118 - "from_response"
Cohesion: 0.13
Nodes (11): DeliveriesMapper, ErrorMapper, from_response(), OrdersSummaryMapper, PaymentsMapper, NoCachedCredentialsError, DaySummary, OrderDetail (+3 more)

### Community 119 - "unexpected_error"
Cohesion: 0.12
Nodes (3): SheetsUseCase, unexpected_error(), SheetsViewModel

### Community 122 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 123 - "API"
Cohesion: 0.10
Nodes (4): API, HTTPMethod, ConnectAuthAPI, DisconnectAuthAPI

### Community 124 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/payments/repository.py"
Cohesion: 0.28
Nodes (3): _cast_numeric(), PaymentsRepository, _to_dataframe()

### Community 125 - "SecurityStorage"
Cohesion: 0.32
Nodes (3): resolve(), StorageLocation, SecurityStorage

### Community 126 - "SummaryUseCase"
Cohesion: 0.18
Nodes (5): ProductsSummaryModel, SummaryUseCase, SummaryController, SummaryViewModel, Responsabilidade das classes

### Community 127 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py"
Cohesion: 0.21
Nodes (3): OrdersSummaryAPI, path(), SummaryRepository

### Community 128 - ".get_by_period"
Cohesion: 0.24
Nodes (3): _cast_numeric(), OrdersSummaryRepository, _to_dataframe()

### Community 129 - "DeliveryView"
Cohesion: 0.14
Nodes (3): DSGroupBox, DeliveryView, DSTextView

### Community 134 - "cpf_validation/presentation/controller.py"
Cohesion: 0.17
Nodes (4): CpfValidationResult, CpfValidationUseCase, _is_valid_cpf(), CpfValidationViewModel

### Community 136 - "BackendError"
Cohesion: 0.26
Nodes (6): handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), BackendError, generic_mapper(), translate()

### Community 139 - "typing"
Cohesion: 0.17
Nodes (3): SettingsSignals, SummarySignals, SheetsSignals

### Community 143 - "Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/presentation/controller.py"
Cohesion: 0.14
Nodes (4): CpfValidationSignals, DeliverySignals, SummarySignals, view_title()

### Community 144 - "._cast_numeric"
Cohesion: 0.13
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 146 - "policies"
Cohesion: 0.25
Nodes (7): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, unpinned-uses, config

### Community 148 - "Maria-Cacau-Contagem/maria_cacau/core/network/_observability.py"
Cohesion: 0.22
Nodes (4): AppEvent, _Observability, NetworkEvent, track()

### Community 150 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 153 - "API"
Cohesion: 0.27
Nodes (3): DeliveriesAPI, PaymentsPendentAPI, OrdersRepository

### Community 154 - "Maria Cacau — App"
Cohesion: 0.33
Nodes (5): Autor, Como rodar, Gerar executável, Maria Cacau — App, Plataforma e Requisitos

### Community 155 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 157 - "Maria-Cacau-Contagem/maria_cacau/backend/features/orders/subfeatures/deliveries/service.py"
Cohesion: 0.20
Nodes (4): DeliveriesSummary, DeliveryTypeCount, DeliveriesMapper, DeliveriesService

### Community 159 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 160 - "settings/presentation/controller.py"
Cohesion: 0.17
Nodes (4): FeatureEvents, AuthSignals, AuthViewModel, FeatureEvents

### Community 161 - "maria_cacau/features/home/sub_features/summary/domain/models.py"
Cohesion: 0.17
Nodes (8): OrdersSummaryAPI, OrdersSummaryMapper, SummaryRepository, OrderModel, ProductRowModel, _build_report(), _products_lines(), _to_sorted_counts()

### Community 179 - "_SecuritySection"
Cohesion: 0.19
Nodes (3): CertificateModel, CertificateRowModel, _SecuritySection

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 816 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **93 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `call()` connect `call` to `Maria-Cacau-Contagem/maria_cacau/core/network/api.py`, `SheetsRepository`, `StatusBarController`, `NetworkError`, `Maria-Cacau-Contagem/maria_cacau/core/network/_config.py`, `API`, `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/summary/data/repository.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ErrorModel` (e.g. with `Responsabilidade das classes` and `Responsabilidade das classes`) actually correct?**
  _`ErrorModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maria-Cacau-Contagem/maria_cacau/backend/data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `DSDialog` connect `DSDialog` to `DeliveryView`, `SummaryView`, `AuthController`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `MetaConversionView` (e.g. with `MetaConversionController` and `ConversionNoticeModel`) actually correct?**
  _`MetaConversionView` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Maria-Cacau-Contagem/maria_cacau/features/home/sub_features/delivery/domain/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11857707509881422 - nodes in this community are weakly interconnected._