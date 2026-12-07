"""مولّد تلقائياً — مكتبة awswrangler لـ APL.

مكتبة awswrangler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية awswrangler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWSWRANGLER_FUNCS = {
    "اوسورانجلير_انوتاتيونس_SDK_بانداس_ديبريكاتيد_وارنينج": "awswrangler.annotations.SDKPandasDeprecatedWarning",
    "اوسورانجلير_انوتاتيونس_SDK_بانداس_يكسبيريمينتال_وارنينج": "awswrangler.annotations.SDKPandasExperimentalWarning",
    "اوسورانجلير_انوتاتيونس_وارن_ميساج": "awswrangler.annotations.warn_message",
    "اوسورانجلير_بوستجريسقل_إلى_سقل": "awswrangler.postgresql.to_sql",
    "اوسورانجلير_بوستجريسقل_اقرأ_سقل_تابل": "awswrangler.postgresql.read_sql_table",
    "اوسورانجلير_بوستجريسقل_اقرأ_سقل_كويري": "awswrangler.postgresql.read_sql_query",
    "اوسورانجلير_بوستجريسقل_كونيكت": "awswrangler.postgresql.connect",
    "اوسورانجلير_بيانات_ابي_ردس_إلى_سقل": "awswrangler.data_api.rds.to_sql",
    "اوسورانجلير_بيانات_ابي_ردس_اقرأ_سقل_كويري": "awswrangler.data_api.rds.read_sql_query",
    "اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي": "awswrangler.data_api.rds.RdsDataApi",
    "اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_أغلق": "awswrangler.data_api.rds.RdsDataApi.close",
    "اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_بداية_ترانساكتيون": "awswrangler.data_api.rds.RdsDataApi.begin_transaction",
    "اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_رولباك_ترانساكتيون": "awswrangler.data_api.rds.RdsDataApi.rollback_transaction",
    "اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_كوميت_ترانساكتيون": "awswrangler.data_api.rds.RdsDataApi.commit_transaction",
    "اوسورانجلير_بيانات_ابي_ردس_كونيكت": "awswrangler.data_api.rds.connect",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_اقرأ_سقل_كويري": "awswrangler.data_api.redshift.read_sql_query",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي": "awswrangler.data_api.redshift.RedshiftDataApi",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_أغلق": "awswrangler.data_api.redshift.RedshiftDataApi.close",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_بداية_ترانساكتيون": "awswrangler.data_api.redshift.RedshiftDataApi.begin_transaction",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_رولباك_ترانساكتيون": "awswrangler.data_api.redshift.RedshiftDataApi.rollback_transaction",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_فيليد_استثناء": "awswrangler.data_api.redshift.RedshiftDataApiFailedException",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_كوميت_ترانساكتيون": "awswrangler.data_api.redshift.RedshiftDataApi.commit_transaction",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_مهلة_استثناء": "awswrangler.data_api.redshift.RedshiftDataApiTimeoutException",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_ويتير": "awswrangler.data_api.redshift.RedshiftDataApiWaiter",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_ويتير_انتظار": "awswrangler.data_api.redshift.RedshiftDataApiWaiter.wait",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_كونيكت": "awswrangler.data_api.redshift.connect",
    "اوسورانجلير_تشيم_بوست_ميساج": "awswrangler.chime.post_message",
    "اوسورانجلير_تيبينج_اثينا_CTAS_سيتينجس": "awswrangler.typing.AthenaCTASSettings",
    "اوسورانجلير_تيبينج_اثينا_ذاكرة_مؤقتة_سيتينجس": "awswrangler.typing.AthenaCacheSettings",
    "اوسورانجلير_تيبينج_اثينا_قسّم_بروجيكتيون_سيتينجس": "awswrangler.typing.AthenaPartitionProjectionSettings",
    "اوسورانجلير_تيبينج_اثينا_ونلود_سيتينجس": "awswrangler.typing.AthenaUNLOADSettings",
    "اوسورانجلير_تيبينج_ارو_ديكريبتيون_كونفيجوراتيون": "awswrangler.typing.ArrowDecryptionConfiguration",
    "اوسورانجلير_تيبينج_ارو_ينكريبتيون_كونفيجوراتيون": "awswrangler.typing.ArrowEncryptionConfiguration",
    "اوسورانجلير_تيبينج_تيميستريم_باتش_حمّل_ريبورت_S_3_كونفيجوراتيون": "awswrangler.typing.TimestreamBatchLoadReportS3Configuration",
    "اوسورانجلير_تيبينج_جلوي_تابل_سيتينجس": "awswrangler.typing.GlueTableSettings",
    "اوسورانجلير_تيبينج_ري_اقرأ_باركويت_سيتينجس": "awswrangler.typing.RayReadParquetSettings",
    "اوسورانجلير_تيبينج_ري_سيتينجس": "awswrangler.typing.RaySettings",
    "اوسورانجلير_ستس_جلب_اكاونت_يد": "awswrangler.sts.get_account_id",
    "اوسورانجلير_ستس_جلب_كورينت_يدينتيتي_ارن": "awswrangler.sts.get_current_identity_arn",
    "اوسورانجلير_ستس_جلب_كورينت_يدينتيتي_اسم": "awswrangler.sts.get_current_identity_name",
    "اوسورانجلير_سقلسيرفير_إلى_سقل": "awswrangler.sqlserver.to_sql",
    "اوسورانجلير_سقلسيرفير_اقرأ_سقل_تابل": "awswrangler.sqlserver.read_sql_table",
    "اوسورانجلير_سقلسيرفير_اقرأ_سقل_كويري": "awswrangler.sqlserver.read_sql_query",
    "اوسورانجلير_سقلسيرفير_كونيكت": "awswrangler.sqlserver.connect",
    "اوسورانجلير_سيكريتسماناجير_جلب_سيكريت": "awswrangler.secretsmanager.get_secret",
    "اوسورانجلير_سيكريتسماناجير_جلب_سيكريت_جسون": "awswrangler.secretsmanager.get_secret_json",
    "اوسورانجلير_كلاودواتش_اقرأ_لوجس": "awswrangler.cloudwatch.read_logs",
    "اوسورانجلير_كلاودواتش_انتظار_كويري": "awswrangler.cloudwatch.wait_query",
    "اوسورانجلير_كلاودواتش_بدء_كويري": "awswrangler.cloudwatch.start_query",
    "اوسورانجلير_كلاودواتش_ديسكريب_سجل_ستريمس": "awswrangler.cloudwatch.describe_log_streams",
    "اوسورانجلير_كلاودواتش_شغّل_كويري": "awswrangler.cloudwatch.run_query",
    "اوسورانجلير_كلاودواتش_صفّي_سجل_يفينتس": "awswrangler.cloudwatch.filter_log_events",
    "اوسورانجلير_ميسقل_إلى_سقل": "awswrangler.mysql.to_sql",
    "اوسورانجلير_ميسقل_اقرأ_سقل_تابل": "awswrangler.mysql.read_sql_table",
    "اوسورانجلير_ميسقل_اقرأ_سقل_كويري": "awswrangler.mysql.read_sql_query",
    "اوسورانجلير_ميسقل_كونيكت": "awswrangler.mysql.connect",
    "اوسورانجلير_وراكل_إلى_سقل": "awswrangler.oracle.to_sql",
    "اوسورانجلير_وراكل_اقرأ_سقل_تابل": "awswrangler.oracle.read_sql_table",
    "اوسورانجلير_وراكل_اقرأ_سقل_كويري": "awswrangler.oracle.read_sql_query",
    "اوسورانجلير_وراكل_ديتيكت_وراكل_ديسيمال_داتاتيب": "awswrangler.oracle.detect_oracle_decimal_datatype",
    "اوسورانجلير_وراكل_كونيكت": "awswrangler.oracle.connect",
    "اوسورانجلير_وراكل_هاندل_وراكل_وبجيكتس": "awswrangler.oracle.handle_oracle_objects",
    "اوسورانجلير_يكسيبتيونس_EMR_سيرفيرليس_جوب_خطأ": "awswrangler.exceptions.EMRServerlessJobError",
    "اوسورانجلير_يكسيبتيونس_S_3_سيليكت_ريكويست_ينكومبليت": "awswrangler.exceptions.S3SelectRequestIncomplete",
    "اوسورانجلير_يكسيبتيونس_الريدي_يكسيستس": "awswrangler.exceptions.AlreadyExists",
    "اوسورانجلير_يكسيبتيونس_بوليسي_ريساورك_كونفليكت": "awswrangler.exceptions.PolicyResourceConflict",
    "اوسورانجلير_يكسيبتيونس_تيميستريم_حمّل_خطأ": "awswrangler.exceptions.TimestreamLoadError",
    "اوسورانجلير_يكسيبتيونس_جوب_نوت_فينيشيد": "awswrangler.exceptions.JobNotFinished",
    "اوسورانجلير_يكسيبتيونس_ريدشيفت_حمّل_خطأ": "awswrangler.exceptions.RedshiftLoadError",
    "اوسورانجلير_يكسيبتيونس_ريساورك_دويس_نوت_يكسيست": "awswrangler.exceptions.ResourceDoesNotExist",
    "اوسورانجلير_يكسيبتيونس_سيرفيك_ابي_خطأ": "awswrangler.exceptions.ServiceApiError",
    "اوسورانجلير_يكسيبتيونس_سيسيون_فيليد": "awswrangler.exceptions.SessionFailed",
    "اوسورانجلير_يكسيبتيونس_فيليد_كواليتي_تشيك": "awswrangler.exceptions.FailedQualityCheck",
    "اوسورانجلير_يكسيبتيونس_كالكولاتيون_فيليد": "awswrangler.exceptions.CalculationFailed",
    "اوسورانجلير_يكسيبتيونس_كويري_فيليد": "awswrangler.exceptions.QueryFailed",
    "اوسورانجلير_يكسيبتيونس_كويري_كانسيليد": "awswrangler.exceptions.QueryCancelled",
    "اوسورانجلير_يكسيبتيونس_نو_فيليس_فاوند": "awswrangler.exceptions.NoFilesFound",
    "اوسورانجلير_يكسيبتيونس_نوت_سوبورتيد": "awswrangler.exceptions.NotSupported",
    "اوسورانجلير_يكسيبتيونس_نيبتون_حمّل_خطأ": "awswrangler.exceptions.NeptuneLoadError",
    "اوسورانجلير_يكسيبتيونس_ونديتيكتيد_نوع": "awswrangler.exceptions.UndetectedType",
    "اوسورانجلير_يكسيبتيونس_ونسوبورتيد_نوع": "awswrangler.exceptions.UnsupportedType",
    "اوسورانجلير_يكسيبتيونس_يمبتي_بيانات_فرام": "awswrangler.exceptions.EmptyDataFrame",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت": "awswrangler.exceptions.InvalidArgument",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت_قيمة": "awswrangler.exceptions.InvalidArgumentValue",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت_كومبيناتيون": "awswrangler.exceptions.InvalidArgumentCombination",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت_نوع": "awswrangler.exceptions.InvalidArgumentType",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_بيانات_فرام": "awswrangler.exceptions.InvalidDataFrame",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_تابل": "awswrangler.exceptions.InvalidTable",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_داتاباس_نوع": "awswrangler.exceptions.InvalidDatabaseType",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_روليسيت_ديفينيتيون": "awswrangler.exceptions.InvalidRulesetDefinition",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_بريماري_مفاتيح": "awswrangler.exceptions.InvalidRedshiftPrimaryKeys",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_ديستستيل": "awswrangler.exceptions.InvalidRedshiftDiststyle",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_ديستكي": "awswrangler.exceptions.InvalidRedshiftDistkey",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_سورتستيل": "awswrangler.exceptions.InvalidRedshiftSortstyle",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_سورتكي": "awswrangler.exceptions.InvalidRedshiftSortkey",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ستشيما_كونفيرجينك": "awswrangler.exceptions.InvalidSchemaConvergence",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_كتاس_ابروتش_كويري": "awswrangler.exceptions.InvalidCtasApproachQuery",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_كومبريسيون": "awswrangler.exceptions.InvalidCompression",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_كونفيجوراتيون": "awswrangler.exceptions.InvalidConfiguration",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_كونيكتيون": "awswrangler.exceptions.InvalidConnection",
    "اوسورانجلير_يكسيبتيونس_ينفاليد_ملف": "awswrangler.exceptions.InvalidFile",
    "اوسورانجلير_يمر_إنشاء_كلوستير": "awswrangler.emr.create_cluster",
    "اوسورانجلير_يمر_بويلد_سبارك_ستيب": "awswrangler.emr.build_spark_step",
    "اوسورانجلير_يمر_بويلد_ستيب": "awswrangler.emr.build_step",
    "اوسورانجلير_يمر_تيرمينات_كلوستير": "awswrangler.emr.terminate_cluster",
    "اوسورانجلير_يمر_جلب_ستيب_حالة": "awswrangler.emr.get_step_state",
    "اوسورانجلير_يمر_جلب_كلوستير_حالة": "awswrangler.emr.get_cluster_state",
    "اوسورانجلير_يمر_سوبميت_سبارك_ستيب": "awswrangler.emr.submit_spark_step",
    "اوسورانجلير_يمر_سوبميت_ستيب": "awswrangler.emr.submit_step",
    "اوسورانجلير_يمر_سوبميت_ستيبس": "awswrangler.emr.submit_steps",
    "اوسورانجلير_يمر_سوبميت_يكر_كريدينتيالس_ريفريش": "awswrangler.emr.submit_ecr_credentials_refresh",
    "اوسورانجلير_يمر_سيرفيرليس_إنشاء_ابليكاتيون": "awswrangler.emr_serverless.create_application",
    "اوسورانجلير_يمر_سيرفيرليس_انتظار_جوب": "awswrangler.emr_serverless.wait_job",
    "اوسورانجلير_يمر_سيرفيرليس_سبارك_سوبميت_جوب_ارجس": "awswrangler.emr_serverless.SparkSubmitJobArgs",
    "اوسورانجلير_يمر_سيرفيرليس_شغّل_جوب": "awswrangler.emr_serverless.run_job",
    "اوسورانجلير_يمر_سيرفيرليس_هيف_شغّل_جوب_ارجس": "awswrangler.emr_serverless.HiveRunJobArgs",
}

AWSWRANGLER_CONSTS = {
    "اوسورانجلير_بانداس_TYPE_تشيكينج": "awswrangler.pandas.TYPE_CHECKING",
    "اوسورانجلير_بوستجريسقل_TYPE_تشيكينج": "awswrangler.postgresql.TYPE_CHECKING",
    "اوسورانجلير_بيانات_ابي_ردس_TYPE_تشيكينج": "awswrangler.data_api.rds.TYPE_CHECKING",
    "اوسورانجلير_بيانات_ابي_ريدشيفت_TYPE_تشيكينج": "awswrangler.data_api.redshift.TYPE_CHECKING",
    "اوسورانجلير_سقلسيرفير_TYPE_تشيكينج": "awswrangler.sqlserver.TYPE_CHECKING",
    "اوسورانجلير_ميسقل_TYPE_تشيكينج": "awswrangler.mysql.TYPE_CHECKING",
    "اوسورانجلير_وراكل_TYPE_تشيكينج": "awswrangler.oracle.TYPE_CHECKING",
}

IMPORT_MODULES = ['awswrangler', 'awswrangler.annotations', 'awswrangler.chime', 'awswrangler.cloudwatch', 'awswrangler.data_api.rds', 'awswrangler.data_api.redshift', 'awswrangler.emr', 'awswrangler.emr_serverless', 'awswrangler.exceptions', 'awswrangler.mysql', 'awswrangler.oracle', 'awswrangler.pandas', 'awswrangler.postgresql', 'awswrangler.secretsmanager', 'awswrangler.sqlserver', 'awswrangler.sts', 'awswrangler.typing']
IMPORT_CHECK = r"(?<![\w.])(?:awswrangler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWSWRANGLER_HELP = [
    "# awswrangler - مكتبة awswrangler للغة APL",
]

_AWSWRANGLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _awswrangler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWSWRANGLER_CONSTS:
        return AWSWRANGLER_CONSTS[word]
    if word in AWSWRANGLER_FUNCS:
        return AWSWRANGLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWSWRANGLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWSWRANGLER_TOKEN.sub(_awswrangler_replace, text)
