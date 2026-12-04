"""مولّد تلقائياً — مكتبة cloudcruise لـ APL.

مكتبة cloudcruise للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloudcruise، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUDCRUISE_FUNCS = {
    "كلاودكرويس_رونس_أنواع_بدء_شغّل_ريسبونس": "cloudcruise.runs.types.StartRunResponse",
    "كلاودكرويس_رونس_أنواع_بدء_شغّل_ريكويست": "cloudcruise.runs.types.StartRunRequest",
    "كلاودكرويس_رونس_أنواع_بينج_ينفيلوب": "cloudcruise.runs.types.PingEnvelope",
    "كلاودكرويس_رونس_أنواع_دري_شغّل": "cloudcruise.runs.types.DryRun",
    "كلاودكرويس_رونس_أنواع_سكرينشوت_ورل": "cloudcruise.runs.types.ScreenshotUrl",
    "كلاودكرويس_رونس_أنواع_شغّل_تدفق_خيارات": "cloudcruise.runs.types.RunStreamOptions",
    "كلاودكرويس_رونس_أنواع_شغّل_خطأ": "cloudcruise.runs.types.RunError",
    "كلاودكرويس_رونس_أنواع_شغّل_سبيسيفيك_ويبهوك": "cloudcruise.runs.types.RunSpecificWebhook",
    "كلاودكرويس_رونس_أنواع_شغّل_نتيجة": "cloudcruise.runs.types.RunResult",
    "كلاودكرويس_رونس_أنواع_شغّل_هاندل": "cloudcruise.runs.types.RunHandle",
    "كلاودكرويس_رونس_أنواع_شغّل_هاندل_أغلق": "cloudcruise.runs.types.RunHandle.close",
    "كلاودكرويس_رونس_أنواع_شغّل_هاندل_انتظار": "cloudcruise.runs.types.RunHandle.wait",
    "كلاودكرويس_رونس_أنواع_شغّل_هاندل_عند": "cloudcruise.runs.types.RunHandle.on",
    "كلاودكرويس_رونس_أنواع_شغّل_يفينت_بيانات": "cloudcruise.runs.types.RunEventData",
    "كلاودكرويس_رونس_أنواع_شغّل_يفينت_ينفيلوب": "cloudcruise.runs.types.RunEventEnvelope",
    "كلاودكرويس_رونس_أنواع_فلاتينيد_شغّل_يفينت": "cloudcruise.runs.types.FlattenedRunEvent",
    "كلاودكرويس_رونس_أنواع_فيديو_ورل": "cloudcruise.runs.types.VideoUrl",
    "كلاودكرويس_رونس_أنواع_ليف_عرض_كونيكتيون": "cloudcruise.runs.types.LiveViewConnection",
    "كلاودكرويس_رونس_أنواع_ملف_ورل": "cloudcruise.runs.types.FileUrl",
    "كلاودكرويس_رونس_أنواع_ميتاداتا": "cloudcruise.runs.types.Metadata",
    "كلاودكرويس_رونس_أنواع_ويبهوك_ريبلي_ريسبونس": "cloudcruise.runs.types.WebhookReplayResponse",
    "كلاودكرويس_رونس_أنواع_ويبهوك_يفينت": "cloudcruise.runs.types.WebhookEvent",
    "كلاودكرويس_رونس_بدء": "cloudcruise.runs.start",
    "كلاودكرويس_رونس_جلب_بيندينج_ديسيسيون": "cloudcruise.runs.get_pending_decision",
    "كلاودكرويس_رونس_جلب_ريسولتس": "cloudcruise.runs.get_results",
    "كلاودكرويس_رونس_ريبلي_ويبهوكس": "cloudcruise.runs.replay_webhooks",
    "كلاودكرويس_رونس_ريسبوند_إلى_ديسيسيون": "cloudcruise.runs.respond_to_decision",
    "كلاودكرويس_رونس_سوبسكريب_إلى_سيسيون": "cloudcruise.runs.subscribe_to_session",
    "كلاودكرويس_رونس_سوبميت_مودال_اكتيون": "cloudcruise.runs.submit_modal_action",
    "كلاودكرويس_رونس_سوبميت_وسير_ينتيراكتيون": "cloudcruise.runs.submit_user_interaction",
    "كلاودكرويس_رونس_سوبميت_ينبوت_فاريابليس": "cloudcruise.runs.submit_input_variables",
    "كلاودكرويس_رونس_عند_بوبوب_ديسيسيون_ريكويريد": "cloudcruise.runs.on_popup_decision_required",
    "كلاودكرويس_رونس_عند_ينبوت_فاريابليس_ريكويريد": "cloudcruise.runs.on_input_variables_required",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت": "cloudcruise.runs.client.RunsClient",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_بدء": "cloudcruise.runs.client.RunsClient.start",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_جلب_بيندينج_ديسيسيون": "cloudcruise.runs.client.RunsClient.get_pending_decision",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_جلب_ريسولتس": "cloudcruise.runs.client.RunsClient.get_results",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_جلب_ليف_عرض_كونيكتيون": "cloudcruise.runs.client.RunsClient.get_live_view_connection",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_ريبلي_ويبهوكس": "cloudcruise.runs.client.RunsClient.replay_webhooks",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_ريسبوند_إلى_ديسيسيون": "cloudcruise.runs.client.RunsClient.respond_to_decision",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبسكريب_إلى_سيسيون": "cloudcruise.runs.client.RunsClient.subscribe_to_session",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبميت_مودال_اكتيون": "cloudcruise.runs.client.RunsClient.submit_modal_action",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبميت_وسير_ينتيراكتيون": "cloudcruise.runs.client.RunsClient.submit_user_interaction",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_سوبميت_ينبوت_فاريابليس": "cloudcruise.runs.client.RunsClient.submit_input_variables",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_عند_بوبوب_ديسيسيون_ريكويريد": "cloudcruise.runs.client.RunsClient.on_popup_decision_required",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_عند_ينبوت_فاريابليس_ريكويريد": "cloudcruise.runs.client.RunsClient.on_input_variables_required",
    "كلاودكرويس_رونس_كلينت_رونس_كلينت_ينتيروبت": "cloudcruise.runs.client.RunsClient.interrupt",
    "كلاودكرويس_رونس_ينتيروبت": "cloudcruise.runs.interrupt",
    "كلاودكرويس_سيكريت_بروفيديرس_أنواع_سيكريت_بروفيدير": "cloudcruise.secret_providers.types.SecretProvider",
    "كلاودكرويس_سيكريت_بروفيديرس_أنواع_سيكريت_بروفيدير_عنصر": "cloudcruise.secret_providers.types.SecretProviderItem",
    "كلاودكرويس_سيكريت_بروفيديرس_قائمة": "cloudcruise.secret_providers.list",
    "كلاودكرويس_سيكريت_بروفيديرس_قائمة_عناصر": "cloudcruise.secret_providers.list_items",
    "كلاودكرويس_سيكريت_بروفيديرس_كلينت_سيكريت_بروفيديرس_كلينت": "cloudcruise.secret_providers.client.SecretProvidersClient",
    "كلاودكرويس_سيكريت_بروفيديرس_كلينت_سيكريت_بروفيديرس_كلينت_قائمة": "cloudcruise.secret_providers.client.SecretProvidersClient.list",
    "كلاودكرويس_سيكريت_بروفيديرس_كلينت_سيكريت_بروفيديرس_كلينت_قائمة_عناصر": "cloudcruise.secret_providers.client.SecretProvidersClient.list_items",
    "كلاودكرويس_فاولت_أنواع_بروكسي_إعداد": "cloudcruise.vault.types.ProxyConfig",
    "كلاودكرويس_فاولت_أنواع_جلب_فاولت_ينتريس_فيلتيرس": "cloudcruise.vault.types.GetVaultEntriesFilters",
    "كلاودكرويس_فاولت_أنواع_فاولت_ادريس": "cloudcruise.vault.types.VaultAddress",
    "كلاودكرويس_فاولت_أنواع_فاولت_اديتيونال_فيلد": "cloudcruise.vault.types.VaultAdditionalField",
    "كلاودكرويس_فاولت_أنواع_فاولت_اديتيونال_فيلد_وارنينج": "cloudcruise.vault.types.VaultAdditionalFieldWarning",
    "كلاودكرويس_فاولت_أنواع_فاولت_تفا_كود": "cloudcruise.vault.types.VaultTfaCode",
    "كلاودكرويس_فاولت_أنواع_فاولت_سيكوريتي_كويستيون": "cloudcruise.vault.types.VaultSecurityQuestion",
    "كلاودكرويس_فاولت_أنواع_فاولت_سيكوريتي_كويستيون_وارنينج": "cloudcruise.vault.types.VaultSecurityQuestionWarning",
    "كلاودكرويس_فاولت_أنواع_فاولت_ينتري": "cloudcruise.vault.types.VaultEntry",
    "كلاودكرويس_فاولت_أنواع_فاولت_ينتري_ينبوت": "cloudcruise.vault.types.VaultEntryInput",
    "كلاودكرويس_فاولت_إنشاء": "cloudcruise.vault.create",
    "كلاودكرويس_فاولت_احذف": "cloudcruise.vault.delete",
    "كلاودكرويس_فاولت_جلب": "cloudcruise.vault.get",
    "كلاودكرويس_فاولت_جلب_تفا_كود": "cloudcruise.vault.get_tfa_code",
    "كلاودكرويس_فاولت_حدّث": "cloudcruise.vault.update",
    "كلاودكرويس_فاولت_كلينت_فاولت_كلينت": "cloudcruise.vault.client.VaultClient",
    "كلاودكرويس_فاولت_كلينت_فاولت_كلينت_إنشاء": "cloudcruise.vault.client.VaultClient.create",
    "كلاودكرويس_فاولت_كلينت_فاولت_كلينت_احذف": "cloudcruise.vault.client.VaultClient.delete",
    "كلاودكرويس_فاولت_كلينت_فاولت_كلينت_جلب": "cloudcruise.vault.client.VaultClient.get",
    "كلاودكرويس_فاولت_كلينت_فاولت_كلينت_جلب_تفا_كود": "cloudcruise.vault.client.VaultClient.get_tfa_code",
    "كلاودكرويس_فاولت_كلينت_فاولت_كلينت_حدّث": "cloudcruise.vault.client.VaultClient.update",
    "كلاودكرويس_فاولت_وتيلس_ديكريبت_بيانات": "cloudcruise.vault.utils.decrypt_data",
    "كلاودكرويس_فاولت_وتيلس_ديكريبت_سينسيتيف_فيلدس": "cloudcruise.vault.utils.decrypt_sensitive_fields",
    "كلاودكرويس_فاولت_وتيلس_ينكريبت_بيانات": "cloudcruise.vault.utils.encrypt_data",
    "كلاودكرويس_فاولت_وتيلس_ينكريبت_سينسيتيف_فيلدس": "cloudcruise.vault.utils.encrypt_sensitive_fields",
    "كلاودكرويس_كلاودكرويس_كلاود_كرويس": "cloudcruise.cloudcruise.CloudCruise",
    "كلاودكرويس_كلاودكرويس_كلاود_كرويس_بارامس": "cloudcruise.cloudcruise.CloudCruiseParams",
    "كلاودكرويس_وركفلوس_أنواع_ستشيما_خطأ_ديتيل": "cloudcruise.workflows.types.SchemaErrorDetail",
    "كلاودكرويس_وركفلوس_أنواع_وركفلو": "cloudcruise.workflows.types.Workflow",
    "كلاودكرويس_وركفلوس_أنواع_وركفلو_فاولت_ستشيما_ينتري": "cloudcruise.workflows.types.WorkflowVaultSchemaEntry",
    "كلاودكرويس_وركفلوس_أنواع_وركفلو_ميتاداتا": "cloudcruise.workflows.types.WorkflowMetadata",
    "كلاودكرويس_وركفلوس_أنواع_وركفلو_ينبوت_ستشيما": "cloudcruise.workflows.types.WorkflowInputSchema",
    "كلاودكرويس_وركفلوس_أنواع_ينبوت_فاليداتيون_خطأ": "cloudcruise.workflows.types.InputValidationError",
    "كلاودكرويس_وركفلوس_أنواع_ينفاليد_نوع_ديتيل": "cloudcruise.workflows.types.InvalidTypeDetail",
    "كلاودكرويس_وركفلوس_جلب_كل_وركفلوس": "cloudcruise.workflows.get_all_workflows",
    "كلاودكرويس_وركفلوس_جلب_وركفلو_ميتاداتا": "cloudcruise.workflows.get_workflow_metadata",
    "كلاودكرويس_وركفلوس_فاليدات_وركفلو_ينبوت": "cloudcruise.workflows.validate_workflow_input",
    "كلاودكرويس_وركفلوس_فاليداتيون_فاليدات_ينبوت_ستشيما": "cloudcruise.workflows.validation.validate_input_schema",
    "كلاودكرويس_وركفلوس_فاليداتيون_ينبوت_فاليداتيون_خطأ_فروم_ريسبونس": "cloudcruise.workflows.validation.input_validation_error_from_response",
    "كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت": "cloudcruise.workflows.client.WorkflowsClient",
    "كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت_جلب_كل_وركفلوس": "cloudcruise.workflows.client.WorkflowsClient.get_all_workflows",
    "كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت_جلب_وركفلو_ميتاداتا": "cloudcruise.workflows.client.WorkflowsClient.get_workflow_metadata",
    "كلاودكرويس_وركفلوس_كلينت_وركفلوس_كلينت_فاليدات_وركفلو_ينبوت": "cloudcruise.workflows.client.WorkflowsClient.validate_workflow_input",
    "كلاودكرويس_ويبهوك_أنواع_فيريفيكاتيون_خطأ": "cloudcruise.webhook.types.VerificationError",
    "كلاودكرويس_ويبهوك_أنواع_ويبهوك_بيلود": "cloudcruise.webhook.types.WebhookPayload",
    "كلاودكرويس_ويبهوك_أنواع_ويبهوك_فيريفيكاتيون_خيارات": "cloudcruise.webhook.types.WebhookVerificationOptions",
    "كلاودكرويس_ويبهوك_كلينت_ويبهوك_كلينت": "cloudcruise.webhook.client.WebhookClient",
    "كلاودكرويس_ويبهوك_كلينت_ويبهوك_كلينت_فيريفي_سيجناتور": "cloudcruise.webhook.client.WebhookClient.verify_signature",
    "كلاودكرويس_ويبهوك_وتيلس_فيريفي_ميساج": "cloudcruise.webhook.utils.verify_message",
    "كلاودكرويس_يفينتس_أنواع_اجينت_خطأ_اناليسيس_بيلود": "cloudcruise.events.types.AgentErrorAnalysisPayload",
    "كلاودكرويس_يفينتس_أنواع_اجينت_ديسيسيون_انسويريد_بيلود": "cloudcruise.events.types.AgentDecisionAnsweredPayload",
    "كلاودكرويس_يفينتس_أنواع_اجينت_ديسيسيون_ريكويستيد_بيلود": "cloudcruise.events.types.AgentDecisionRequestedPayload",
    "كلاودكرويس_يفينتس_أنواع_افيلابل_اكتيون": "cloudcruise.events.types.AvailableAction",
    "كلاودكرويس_يفينتس_أنواع_بوبوب_إعادة_محاولة": "cloudcruise.events.types.PopupRetry",
    "كلاودكرويس_يفينتس_أنواع_بوبوب_كونتيكست": "cloudcruise.events.types.PopupContext",
    "كلاودكرويس_يفينتس_أنواع_بيندينج_ديسيسيون": "cloudcruise.events.types.PendingDecision",
    "كلاودكرويس_يفينتس_أنواع_بيندينج_ديسيسيون_ريسبونس": "cloudcruise.events.types.PendingDecisionResponse",
    "كلاودكرويس_يفينتس_أنواع_ديسيسيون_انسويريد_ويبهوك_يفينت_بيلود": "cloudcruise.events.types.DecisionAnsweredWebhookEventPayload",
    "كلاودكرويس_يفينتس_أنواع_ديسيسيون_ريكويستيد_ويبهوك_يفينت_بيلود": "cloudcruise.events.types.DecisionRequestedWebhookEventPayload",
    "كلاودكرويس_يفينتس_أنواع_ديسيسيون_ويبهوك_انسوير": "cloudcruise.events.types.DecisionWebhookAnswer",
    "كلاودكرويس_يفينتس_أنواع_ديسيسيون_ويبهوك_خيار": "cloudcruise.events.types.DecisionWebhookOption",
    "كلاودكرويس_يفينتس_أنواع_ديسيسيون_ويبهوك_فيلد": "cloudcruise.events.types.DecisionWebhookField",
    "كلاودكرويس_يفينتس_أنواع_سكرينشوت_وبلوديد_بيلود": "cloudcruise.events.types.ScreenshotUploadedPayload",
    "كلاودكرويس_يفينتس_أنواع_شغّل_يفينت_ميساج": "cloudcruise.events.types.RunEventMessage",
    "كلاودكرويس_يفينتس_أنواع_شغّل_يفينت_ميساج_بيانات": "cloudcruise.events.types.RunEventMessageData",
    "كلاودكرويس_يفينتس_أنواع_ملف_وبلوديد_بيلود": "cloudcruise.events.types.FileUploadedPayload",
    "كلاودكرويس_يفينتس_أنواع_نهاية_شغّل_بيلود": "cloudcruise.events.types.EndRunPayload",
    "كلاودكرويس_يفينتس_أنواع_نهاية_شغّل_خطأ": "cloudcruise.events.types.EndRunError",
    "كلاودكرويس_يفينتس_أنواع_ويبهوك_ميساج": "cloudcruise.events.types.WebhookMessage",
    "كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_بدء_بيلود": "cloudcruise.events.types.ExecutionStartPayload",
    "كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ريكويويد_بيلود": "cloudcruise.events.types.ExecutionRequeuedPayload",
    "كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ستوبيد_يرلي_بيلود": "cloudcruise.events.types.ExecutionStoppedEarlyPayload",
    "كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ستيب_بيلود": "cloudcruise.events.types.ExecutionStepPayload",
    "كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_كويويد_بيلود": "cloudcruise.events.types.ExecutionQueuedPayload",
    "كلاودكرويس_يفينتس_أنواع_يكسيكوتيون_ينبوت_ريكويريد_بيلود": "cloudcruise.events.types.ExecutionInputRequiredPayload",
    "كلاودكرويس_يفينتس_أنواع_ينتيراكتيون_فينيشيد_بيلود_فاريانت_1": "cloudcruise.events.types.InteractionFinishedPayloadVariant1",
    "كلاودكرويس_يفينتس_أنواع_ينتيراكتيون_فينيشيد_بيلود_فاريانت_2": "cloudcruise.events.types.InteractionFinishedPayloadVariant2",
    "كلاودكرويس_يفينتس_أنواع_ينتيراكتيون_ويتينج_بيلود": "cloudcruise.events.types.InteractionWaitingPayload",
}

CLOUDCRUISE_CONSTS = {
}

IMPORT_MODULES = ['cloudcruise', 'cloudcruise.cloudcruise', 'cloudcruise.events.types', 'cloudcruise.runs', 'cloudcruise.runs.client', 'cloudcruise.runs.types', 'cloudcruise.secret_providers', 'cloudcruise.secret_providers.client', 'cloudcruise.secret_providers.types', 'cloudcruise.vault', 'cloudcruise.vault.client', 'cloudcruise.vault.types', 'cloudcruise.vault.utils', 'cloudcruise.webhook.client', 'cloudcruise.webhook.types', 'cloudcruise.webhook.utils', 'cloudcruise.workflows', 'cloudcruise.workflows.client', 'cloudcruise.workflows.types', 'cloudcruise.workflows.validation']
IMPORT_CHECK = r"(?<![\w.])(?:cloudcruise)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUDCRUISE_HELP = [
    "# cloudcruise - مكتبة cloudcruise للغة APL",
]

_CLOUDCRUISE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloudcruise_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUDCRUISE_CONSTS:
        return CLOUDCRUISE_CONSTS[word]
    if word in CLOUDCRUISE_FUNCS:
        return CLOUDCRUISE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUDCRUISE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUDCRUISE_TOKEN.sub(_cloudcruise_replace, text)
