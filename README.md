Last updated: 2026-12-04

# مكتبة cloudcruise للغة APL

مكتبة cloudcruise للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cloudcruise`.

## التثبيت

```
عمار مكتبة تحميل cloudcruise
```

أو من داخل مشروعك:

```apl
استورد cloudcruise
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cloudcruise`، فلازم تكون متسطبة:

```
pip install cloudcruise
```

## الكلمات اللي بتضيفها

**133 عنصراً عربياً** (الدوال: 133، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاودكرويس_رونس_أنواع_بدء_شغّل_ريسبونس` | `cloudcruise.runs.types.StartRunResponse` | دالة |
| `كلاودكرويس_رونس_أنواع_بدء_شغّل_ريكويست` | `cloudcruise.runs.types.StartRunRequest` | دالة |
| `كلاودكرويس_رونس_أنواع_بينج_ينفيلوب` | `cloudcruise.runs.types.PingEnvelope` | دالة |
| `كلاودكرويس_رونس_أنواع_دري_شغّل` | `cloudcruise.runs.types.DryRun` | دالة |
| `كلاودكرويس_رونس_أنواع_سكرينشوت_ورل` | `cloudcruise.runs.types.ScreenshotUrl` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_تدفق_خيارات` | `cloudcruise.runs.types.RunStreamOptions` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_خطأ` | `cloudcruise.runs.types.RunError` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_سبيسيفيك_ويبهوك` | `cloudcruise.runs.types.RunSpecificWebhook` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_نتيجة` | `cloudcruise.runs.types.RunResult` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_هاندل` | `cloudcruise.runs.types.RunHandle` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_هاندل_أغلق` | `cloudcruise.runs.types.RunHandle.close` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_هاندل_انتظار` | `cloudcruise.runs.types.RunHandle.wait` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_هاندل_عند` | `cloudcruise.runs.types.RunHandle.on` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_يفينت_بيانات` | `cloudcruise.runs.types.RunEventData` | دالة |
| `كلاودكرويس_رونس_أنواع_شغّل_يفينت_ينفيلوب` | `cloudcruise.runs.types.RunEventEnvelope` | دالة |
| `كلاودكرويس_رونس_أنواع_فلاتينيد_شغّل_يفينت` | `cloudcruise.runs.types.FlattenedRunEvent` | دالة |
| `كلاودكرويس_رونس_أنواع_فيديو_ورل` | `cloudcruise.runs.types.VideoUrl` | دالة |
| `كلاودكرويس_رونس_أنواع_ليف_عرض_كونيكتيون` | `cloudcruise.runs.types.LiveViewConnection` | دالة |
| `كلاودكرويس_رونس_أنواع_ملف_ورل` | `cloudcruise.runs.types.FileUrl` | دالة |
| `كلاودكرويس_رونس_أنواع_ميتاداتا` | `cloudcruise.runs.types.Metadata` | دالة |
| `كلاودكرويس_رونس_أنواع_ويبهوك_ريبلي_ريسبونس` | `cloudcruise.runs.types.WebhookReplayResponse` | دالة |
| `كلاودكرويس_رونس_أنواع_ويبهوك_يفينت` | `cloudcruise.runs.types.WebhookEvent` | دالة |
| `كلاودكرويس_رونس_بدء` | `cloudcruise.runs.start` | دالة |
| `كلاودكرويس_رونس_جلب_بيندينج_ديسيسيون` | `cloudcruise.runs.get_pending_decision` | دالة |
| `كلاودكرويس_رونس_جلب_ريسولتس` | `cloudcruise.runs.get_results` | دالة |
| `كلاودكرويس_رونس_ريبلي_ويبهوكس` | `cloudcruise.runs.replay_webhooks` | دالة |
| `كلاودكرويس_رونس_ريسبوند_إلى_ديسيسيون` | `cloudcruise.runs.respond_to_decision` | دالة |
| `كلاودكرويس_رونس_سوبسكريب_إلى_سيسيون` | `cloudcruise.runs.subscribe_to_session` | دالة |
| `كلاودكرويس_رونس_سوبميت_مودال_اكتيون` | `cloudcruise.runs.submit_modal_action` | دالة |
| `كلاودكرويس_رونس_سوبميت_وسير_ينتيراكتيون` | `cloudcruise.runs.submit_user_interaction` | دالة |
| `كلاودكرويس_رونس_سوبميت_ينبوت_فاريابليس` | `cloudcruise.runs.submit_input_variables` | دالة |
| `كلاودكرويس_رونس_عند_بوبوب_ديسيسيون_ريكويريد` | `cloudcruise.runs.on_popup_decision_required` | دالة |
| `كلاودكرويس_رونس_عند_ينبوت_فاريابليس_ريكويريد` | `cloudcruise.runs.on_input_variables_required` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت` | `cloudcruise.runs.client.RunsClient` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_بدء` | `cloudcruise.runs.client.RunsClient.start` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_جلب_بيندينج_ديسيسيون` | `cloudcruise.runs.client.RunsClient.get_pending_decision` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_جلب_ريسولتس` | `cloudcruise.runs.client.RunsClient.get_results` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_جلب_ليف_عرض_كونيكتيون` | `cloudcruise.runs.client.RunsClient.get_live_view_connection` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_ريبلي_ويبهوكس` | `cloudcruise.runs.client.RunsClient.replay_webhooks` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_ريسبوند_إلى_ديسيسيون` | `cloudcruise.runs.client.RunsClient.respond_to_decision` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبسكريب_إلى_سيسيون` | `cloudcruise.runs.client.RunsClient.subscribe_to_session` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبميت_مودال_اكتيون` | `cloudcruise.runs.client.RunsClient.submit_modal_action` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبميت_وسير_ينتيراكتيون` | `cloudcruise.runs.client.RunsClient.submit_user_interaction` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبميت_ينبوت_فاريابليس` | `cloudcruise.runs.client.RunsClient.submit_input_variables` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_عند_بوبوب_ديسيسيون_ريكويريد` | `cloudcruise.runs.client.RunsClient.on_popup_decision_required` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_عند_ينبوت_فاريابليس_ريكويريد` | `cloudcruise.runs.client.RunsClient.on_input_variables_required` | دالة |
| `كلاودكرويس_رونس_كلينت_رونس_كلينت_ينتيروبت` | `cloudcruise.runs.client.RunsClient.interrupt` | دالة |
| `كلاودكرويس_رونس_ينتيروبت` | `cloudcruise.runs.interrupt` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_أنواع_سيكريت_بروفيدير` | `cloudcruise.secret_providers.types.SecretProvider` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_أنواع_سيكريت_بروفيدير_عنصر` | `cloudcruise.secret_providers.types.SecretProviderItem` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_قائمة` | `cloudcruise.secret_providers.list` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_قائمة_عناصر` | `cloudcruise.secret_providers.list_items` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_كلينت_سيكريت_بروفيديرس_كلينت` | `cloudcruise.secret_providers.client.SecretProvidersClient` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_كلينت_سيكريت_بروفيديرس_كلينت_قائمة` | `cloudcruise.secret_providers.client.SecretProvidersClient.list` | دالة |
| `كلاودكرويس_سيكريت_بروفيديرس_كلينت_سيكريت_بروفيديرس_كلينت_قائمة_عناصر` | `cloudcruise.secret_providers.client.SecretProvidersClient.list_items` | دالة |
| `كلاودكرويس_فاولت_أنواع_بروكسي_إعداد` | `cloudcruise.vault.types.ProxyConfig` | دالة |
| `كلاودكرويس_فاولت_أنواع_جلب_فاولت_ينتريس_فيلتيرس` | `cloudcruise.vault.types.GetVaultEntriesFilters` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_ادريس` | `cloudcruise.vault.types.VaultAddress` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_اديتيونال_فيلد` | `cloudcruise.vault.types.VaultAdditionalField` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_اديتيونال_فيلد_وارنينج` | `cloudcruise.vault.types.VaultAdditionalFieldWarning` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_تفا_كود` | `cloudcruise.vault.types.VaultTfaCode` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_سيكوريتي_كويستيون` | `cloudcruise.vault.types.VaultSecurityQuestion` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_سيكوريتي_كويستيون_وارنينج` | `cloudcruise.vault.types.VaultSecurityQuestionWarning` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_ينتري` | `cloudcruise.vault.types.VaultEntry` | دالة |
| `كلاودكرويس_فاولت_أنواع_فاولت_ينتري_ينبوت` | `cloudcruise.vault.types.VaultEntryInput` | دالة |
| `كلاودكرويس_فاولت_إنشاء` | `cloudcruise.vault.create` | دالة |
| `كلاودكرويس_فاولت_احذف` | `cloudcruise.vault.delete` | دالة |
| `كلاودكرويس_فاولت_جلب` | `cloudcruise.vault.get` | دالة |
| `كلاودكرويس_فاولت_جلب_تفا_كود` | `cloudcruise.vault.get_tfa_code` | دالة |
| `كلاودكرويس_فاولت_حدّث` | `cloudcruise.vault.update` | دالة |
| `كلاودكرويس_فاولت_كلينت_فاولت_كلينت` | `cloudcruise.vault.client.VaultClient` | دالة |
| `كلاودكرويس_فاولت_كلينت_فاولت_كلينت_إنشاء` | `cloudcruise.vault.client.VaultClient.create` | دالة |
| `كلاودكرويس_فاولت_كلينت_فاولت_كلينت_احذف` | `cloudcruise.vault.client.VaultClient.delete` | دالة |
| `كلاودكرويس_فاولت_كلينت_فاولت_كلينت_جلب` | `cloudcruise.vault.client.VaultClient.get` | دالة |
| `كلاودكرويس_فاولت_كلينت_فاولت_كلينت_جلب_تفا_كود` | `cloudcruise.vault.client.VaultClient.get_tfa_code` | دالة |
| `كلاودكرويس_فاولت_كلينت_فاولت_كلينت_حدّث` | `cloudcruise.vault.client.VaultClient.update` | دالة |
| `كلاودكرويس_فاولت_وتيلس_ديكريبت_بيانات` | `cloudcruise.vault.utils.decrypt_data` | دالة |
| `كلاودكرويس_فاولت_وتيلس_ديكريبت_سينسيتيف_فيلدس` | `cloudcruise.vault.utils.decrypt_sensitive_fields` | دالة |
| `كلاودكرويس_فاولت_وتيلس_ينكريبت_بيانات` | `cloudcruise.vault.utils.encrypt_data` | دالة |
| `كلاودكرويس_فاولت_وتيلس_ينكريبت_سينسيتيف_فيلدس` | `cloudcruise.vault.utils.encrypt_sensitive_fields` | دالة |
| `كلاودكرويس_كلاودكرويس_كلاود_كرويس` | `cloudcruise.cloudcruise.CloudCruise` | دالة |
| `كلاودكرويس_كلاودكرويس_كلاود_كرويس_بارامس` | `cloudcruise.cloudcruise.CloudCruiseParams` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_ستشيما_خطأ_ديتيل` | `cloudcruise.workflows.types.SchemaErrorDetail` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_وركفلو` | `cloudcruise.workflows.types.Workflow` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_وركفلو_فاولت_ستشيما_ينتري` | `cloudcruise.workflows.types.WorkflowVaultSchemaEntry` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_وركفلو_ميتاداتا` | `cloudcruise.workflows.types.WorkflowMetadata` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_وركفلو_ينبوت_ستشيما` | `cloudcruise.workflows.types.WorkflowInputSchema` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_ينبوت_فاليداتيون_خطأ` | `cloudcruise.workflows.types.InputValidationError` | دالة |
| `كلاودكرويس_وركفلوس_أنواع_ينفاليد_نوع_ديتيل` | `cloudcruise.workflows.types.InvalidTypeDetail` | دالة |
| `كلاودكرويس_وركفلوس_جلب_كل_وركفلوس` | `cloudcruise.workflows.get_all_workflows` | دالة |
| `كلاودكرويس_وركفلوس_جلب_وركفلو_ميتاداتا` | `cloudcruise.workflows.get_workflow_metadata` | دالة |
| `كلاودكرويس_وركفلوس_فاليدات_وركفلو_ينبوت` | `cloudcruise.workflows.validate_workflow_input` | دالة |
| `كلاودكرويس_وركفلوس_فاليداتيون_فاليدات_ينبوت_ستشيما` | `cloudcruise.workflows.validation.validate_input_schema` | دالة |
| `كلاودكرويس_وركفلوس_فاليداتيون_ينبوت_فاليداتيون_خطأ_فروم_ريسبونس` | `cloudcruise.workflows.validation.input_validation_error_from_response` | دالة |
| `كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت` | `cloudcruise.workflows.client.WorkflowsClient` | دالة |
| `كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت_جلب_كل_وركفلوس` | `cloudcruise.workflows.client.WorkflowsClient.get_all_workflows` | دالة |
| `كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت_جلب_وركفلو_ميتاداتا` | `cloudcruise.workflows.client.WorkflowsClient.get_workflow_metadata` | دالة |
| `كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت_فاليدات_وركفلو_ينبوت` | `cloudcruise.workflows.client.WorkflowsClient.validate_workflow_input` | دالة |
| `كلاودكرويس_ويبهوك_أنواع_فيريفيكاتيون_خطأ` | `cloudcruise.webhook.types.VerificationError` | دالة |
| `كلاودكرويس_ويبهوك_أنواع_ويبهوك_بيلود` | `cloudcruise.webhook.types.WebhookPayload` | دالة |
| `كلاودكرويس_ويبهوك_أنواع_ويبهوك_فيريفيكاتيون_خيارات` | `cloudcruise.webhook.types.WebhookVerificationOptions` | دالة |
| `كلاودكرويس_ويبهوك_كلينت_ويبهوك_كلينت` | `cloudcruise.webhook.client.WebhookClient` | دالة |
| `كلاودكرويس_ويبهوك_كلينت_ويبهوك_كلينت_فيريفي_سيجناتور` | `cloudcruise.webhook.client.WebhookClient.verify_signature` | دالة |
| `كلاودكرويس_ويبهوك_وتيلس_فيريفي_ميساج` | `cloudcruise.webhook.utils.verify_message` | دالة |
| `كلاودكرويس_يفينتس_أنواع_اجينت_خطأ_اناليسيس_بيلود` | `cloudcruise.events.types.AgentErrorAnalysisPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_اجينت_ديسيسيون_انسويريد_بيلود` | `cloudcruise.events.types.AgentDecisionAnsweredPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_اجينت_ديسيسيون_ريكويستيد_بيلود` | `cloudcruise.events.types.AgentDecisionRequestedPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_افيلابل_اكتيون` | `cloudcruise.events.types.AvailableAction` | دالة |
| `كلاودكرويس_يفينتس_أنواع_بوبوب_إعادة_محاولة` | `cloudcruise.events.types.PopupRetry` | دالة |
| `كلاودكرويس_يفينتس_أنواع_بوبوب_كونتيكست` | `cloudcruise.events.types.PopupContext` | دالة |
| `كلاودكرويس_يفينتس_أنواع_بيندينج_ديسيسيون` | `cloudcruise.events.types.PendingDecision` | دالة |
| `كلاودكرويس_يفينتس_أنواع_بيندينج_ديسيسيون_ريسبونس` | `cloudcruise.events.types.PendingDecisionResponse` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ديسيسيون_انسويريد_ويبهوك_يفينت_بيلود` | `cloudcruise.events.types.DecisionAnsweredWebhookEventPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ديسيسيون_ريكويستيد_ويبهوك_يفينت_بيلود` | `cloudcruise.events.types.DecisionRequestedWebhookEventPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ديسيسيون_ويبهوك_انسوير` | `cloudcruise.events.types.DecisionWebhookAnswer` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ديسيسيون_ويبهوك_خيار` | `cloudcruise.events.types.DecisionWebhookOption` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ديسيسيون_ويبهوك_فيلد` | `cloudcruise.events.types.DecisionWebhookField` | دالة |
| `كلاودكرويس_يفينتس_أنواع_سكرينشوت_وبلوديد_بيلود` | `cloudcruise.events.types.ScreenshotUploadedPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_شغّل_يفينت_ميساج` | `cloudcruise.events.types.RunEventMessage` | دالة |
| `كلاودكرويس_يفينتس_أنواع_شغّل_يفينت_ميساج_بيانات` | `cloudcruise.events.types.RunEventMessageData` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ملف_وبلوديد_بيلود` | `cloudcruise.events.types.FileUploadedPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_نهاية_شغّل_بيلود` | `cloudcruise.events.types.EndRunPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_نهاية_شغّل_خطأ` | `cloudcruise.events.types.EndRunError` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ويبهوك_ميساج` | `cloudcruise.events.types.WebhookMessage` | دالة |
| `كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_بدء_بيلود` | `cloudcruise.events.types.ExecutionStartPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ريكويويد_بيلود` | `cloudcruise.events.types.ExecutionRequeuedPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ستوبيد_يرلي_بيلود` | `cloudcruise.events.types.ExecutionStoppedEarlyPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ستيب_بيلود` | `cloudcruise.events.types.ExecutionStepPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_كويويد_بيلود` | `cloudcruise.events.types.ExecutionQueuedPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ينبوت_ريكويريد_بيلود` | `cloudcruise.events.types.ExecutionInputRequiredPayload` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ينتيراكتيون_فينيشيد_بيلود_فاريانت_1` | `cloudcruise.events.types.InteractionFinishedPayloadVariant1` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ينتيراكتيون_فينيشيد_بيلود_فاريانت_2` | `cloudcruise.events.types.InteractionFinishedPayloadVariant2` | دالة |
| `كلاودكرويس_يفينتس_أنواع_ينتيراكتيون_ويتينج_بيلود` | `cloudcruise.events.types.InteractionWaitingPayload` | دالة |
