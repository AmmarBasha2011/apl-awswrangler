Last updated: 2026-12-07

# مكتبة awswrangler للغة APL

مكتبة awswrangler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `awswrangler`.

## التثبيت

```
عمار مكتبة تحميل awswrangler
```

أو من داخل مشروعك:

```apl
استورد awswrangler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `awswrangler`، فلازم تكون متسطبة:

```
pip install awswrangler
```

## الكلمات اللي بتضيفها

**123 عنصراً عربياً** (الدوال: 116، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوسورانجلير_انوتاتيونس_SDK_بانداس_ديبريكاتيد_وارنينج` | `awswrangler.annotations.SDKPandasDeprecatedWarning` | دالة |
| `اوسورانجلير_انوتاتيونس_SDK_بانداس_يكسبيريمينتال_وارنينج` | `awswrangler.annotations.SDKPandasExperimentalWarning` | دالة |
| `اوسورانجلير_انوتاتيونس_وارن_ميساج` | `awswrangler.annotations.warn_message` | دالة |
| `اوسورانجلير_بوستجريسقل_إلى_سقل` | `awswrangler.postgresql.to_sql` | دالة |
| `اوسورانجلير_بوستجريسقل_اقرأ_سقل_تابل` | `awswrangler.postgresql.read_sql_table` | دالة |
| `اوسورانجلير_بوستجريسقل_اقرأ_سقل_كويري` | `awswrangler.postgresql.read_sql_query` | دالة |
| `اوسورانجلير_بوستجريسقل_كونيكت` | `awswrangler.postgresql.connect` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_إلى_سقل` | `awswrangler.data_api.rds.to_sql` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_اقرأ_سقل_كويري` | `awswrangler.data_api.rds.read_sql_query` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي` | `awswrangler.data_api.rds.RdsDataApi` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_أغلق` | `awswrangler.data_api.rds.RdsDataApi.close` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_بداية_ترانساكتيون` | `awswrangler.data_api.rds.RdsDataApi.begin_transaction` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_رولباك_ترانساكتيون` | `awswrangler.data_api.rds.RdsDataApi.rollback_transaction` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_ردس_بيانات_ابي_كوميت_ترانساكتيون` | `awswrangler.data_api.rds.RdsDataApi.commit_transaction` | دالة |
| `اوسورانجلير_بيانات_ابي_ردس_كونيكت` | `awswrangler.data_api.rds.connect` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_اقرأ_سقل_كويري` | `awswrangler.data_api.redshift.read_sql_query` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي` | `awswrangler.data_api.redshift.RedshiftDataApi` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_أغلق` | `awswrangler.data_api.redshift.RedshiftDataApi.close` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_بداية_ترانساكتيون` | `awswrangler.data_api.redshift.RedshiftDataApi.begin_transaction` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_رولباك_ترانساكتيون` | `awswrangler.data_api.redshift.RedshiftDataApi.rollback_transaction` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_فيليد_استثناء` | `awswrangler.data_api.redshift.RedshiftDataApiFailedException` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_كوميت_ترانساكتيون` | `awswrangler.data_api.redshift.RedshiftDataApi.commit_transaction` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_مهلة_استثناء` | `awswrangler.data_api.redshift.RedshiftDataApiTimeoutException` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_ويتير` | `awswrangler.data_api.redshift.RedshiftDataApiWaiter` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_ريدشيفت_بيانات_ابي_ويتير_انتظار` | `awswrangler.data_api.redshift.RedshiftDataApiWaiter.wait` | دالة |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_كونيكت` | `awswrangler.data_api.redshift.connect` | دالة |
| `اوسورانجلير_تشيم_بوست_ميساج` | `awswrangler.chime.post_message` | دالة |
| `اوسورانجلير_تيبينج_اثينا_CTAS_سيتينجس` | `awswrangler.typing.AthenaCTASSettings` | دالة |
| `اوسورانجلير_تيبينج_اثينا_ذاكرة_مؤقتة_سيتينجس` | `awswrangler.typing.AthenaCacheSettings` | دالة |
| `اوسورانجلير_تيبينج_اثينا_قسّم_بروجيكتيون_سيتينجس` | `awswrangler.typing.AthenaPartitionProjectionSettings` | دالة |
| `اوسورانجلير_تيبينج_اثينا_ونلود_سيتينجس` | `awswrangler.typing.AthenaUNLOADSettings` | دالة |
| `اوسورانجلير_تيبينج_ارو_ديكريبتيون_كونفيجوراتيون` | `awswrangler.typing.ArrowDecryptionConfiguration` | دالة |
| `اوسورانجلير_تيبينج_ارو_ينكريبتيون_كونفيجوراتيون` | `awswrangler.typing.ArrowEncryptionConfiguration` | دالة |
| `اوسورانجلير_تيبينج_تيميستريم_باتش_حمّل_ريبورت_S_3_كونفيجوراتيون` | `awswrangler.typing.TimestreamBatchLoadReportS3Configuration` | دالة |
| `اوسورانجلير_تيبينج_جلوي_تابل_سيتينجس` | `awswrangler.typing.GlueTableSettings` | دالة |
| `اوسورانجلير_تيبينج_ري_اقرأ_باركويت_سيتينجس` | `awswrangler.typing.RayReadParquetSettings` | دالة |
| `اوسورانجلير_تيبينج_ري_سيتينجس` | `awswrangler.typing.RaySettings` | دالة |
| `اوسورانجلير_ستس_جلب_اكاونت_يد` | `awswrangler.sts.get_account_id` | دالة |
| `اوسورانجلير_ستس_جلب_كورينت_يدينتيتي_ارن` | `awswrangler.sts.get_current_identity_arn` | دالة |
| `اوسورانجلير_ستس_جلب_كورينت_يدينتيتي_اسم` | `awswrangler.sts.get_current_identity_name` | دالة |
| `اوسورانجلير_سقلسيرفير_إلى_سقل` | `awswrangler.sqlserver.to_sql` | دالة |
| `اوسورانجلير_سقلسيرفير_اقرأ_سقل_تابل` | `awswrangler.sqlserver.read_sql_table` | دالة |
| `اوسورانجلير_سقلسيرفير_اقرأ_سقل_كويري` | `awswrangler.sqlserver.read_sql_query` | دالة |
| `اوسورانجلير_سقلسيرفير_كونيكت` | `awswrangler.sqlserver.connect` | دالة |
| `اوسورانجلير_سيكريتسماناجير_جلب_سيكريت` | `awswrangler.secretsmanager.get_secret` | دالة |
| `اوسورانجلير_سيكريتسماناجير_جلب_سيكريت_جسون` | `awswrangler.secretsmanager.get_secret_json` | دالة |
| `اوسورانجلير_كلاودواتش_اقرأ_لوجس` | `awswrangler.cloudwatch.read_logs` | دالة |
| `اوسورانجلير_كلاودواتش_انتظار_كويري` | `awswrangler.cloudwatch.wait_query` | دالة |
| `اوسورانجلير_كلاودواتش_بدء_كويري` | `awswrangler.cloudwatch.start_query` | دالة |
| `اوسورانجلير_كلاودواتش_ديسكريب_سجل_ستريمس` | `awswrangler.cloudwatch.describe_log_streams` | دالة |
| `اوسورانجلير_كلاودواتش_شغّل_كويري` | `awswrangler.cloudwatch.run_query` | دالة |
| `اوسورانجلير_كلاودواتش_صفّي_سجل_يفينتس` | `awswrangler.cloudwatch.filter_log_events` | دالة |
| `اوسورانجلير_ميسقل_إلى_سقل` | `awswrangler.mysql.to_sql` | دالة |
| `اوسورانجلير_ميسقل_اقرأ_سقل_تابل` | `awswrangler.mysql.read_sql_table` | دالة |
| `اوسورانجلير_ميسقل_اقرأ_سقل_كويري` | `awswrangler.mysql.read_sql_query` | دالة |
| `اوسورانجلير_ميسقل_كونيكت` | `awswrangler.mysql.connect` | دالة |
| `اوسورانجلير_وراكل_إلى_سقل` | `awswrangler.oracle.to_sql` | دالة |
| `اوسورانجلير_وراكل_اقرأ_سقل_تابل` | `awswrangler.oracle.read_sql_table` | دالة |
| `اوسورانجلير_وراكل_اقرأ_سقل_كويري` | `awswrangler.oracle.read_sql_query` | دالة |
| `اوسورانجلير_وراكل_ديتيكت_وراكل_ديسيمال_داتاتيب` | `awswrangler.oracle.detect_oracle_decimal_datatype` | دالة |
| `اوسورانجلير_وراكل_كونيكت` | `awswrangler.oracle.connect` | دالة |
| `اوسورانجلير_وراكل_هاندل_وراكل_وبجيكتس` | `awswrangler.oracle.handle_oracle_objects` | دالة |
| `اوسورانجلير_يكسيبتيونس_EMR_سيرفيرليس_جوب_خطأ` | `awswrangler.exceptions.EMRServerlessJobError` | دالة |
| `اوسورانجلير_يكسيبتيونس_S_3_سيليكت_ريكويست_ينكومبليت` | `awswrangler.exceptions.S3SelectRequestIncomplete` | دالة |
| `اوسورانجلير_يكسيبتيونس_الريدي_يكسيستس` | `awswrangler.exceptions.AlreadyExists` | دالة |
| `اوسورانجلير_يكسيبتيونس_بوليسي_ريساورك_كونفليكت` | `awswrangler.exceptions.PolicyResourceConflict` | دالة |
| `اوسورانجلير_يكسيبتيونس_تيميستريم_حمّل_خطأ` | `awswrangler.exceptions.TimestreamLoadError` | دالة |
| `اوسورانجلير_يكسيبتيونس_جوب_نوت_فينيشيد` | `awswrangler.exceptions.JobNotFinished` | دالة |
| `اوسورانجلير_يكسيبتيونس_ريدشيفت_حمّل_خطأ` | `awswrangler.exceptions.RedshiftLoadError` | دالة |
| `اوسورانجلير_يكسيبتيونس_ريساورك_دويس_نوت_يكسيست` | `awswrangler.exceptions.ResourceDoesNotExist` | دالة |
| `اوسورانجلير_يكسيبتيونس_سيرفيك_ابي_خطأ` | `awswrangler.exceptions.ServiceApiError` | دالة |
| `اوسورانجلير_يكسيبتيونس_سيسيون_فيليد` | `awswrangler.exceptions.SessionFailed` | دالة |
| `اوسورانجلير_يكسيبتيونس_فيليد_كواليتي_تشيك` | `awswrangler.exceptions.FailedQualityCheck` | دالة |
| `اوسورانجلير_يكسيبتيونس_كالكولاتيون_فيليد` | `awswrangler.exceptions.CalculationFailed` | دالة |
| `اوسورانجلير_يكسيبتيونس_كويري_فيليد` | `awswrangler.exceptions.QueryFailed` | دالة |
| `اوسورانجلير_يكسيبتيونس_كويري_كانسيليد` | `awswrangler.exceptions.QueryCancelled` | دالة |
| `اوسورانجلير_يكسيبتيونس_نو_فيليس_فاوند` | `awswrangler.exceptions.NoFilesFound` | دالة |
| `اوسورانجلير_يكسيبتيونس_نوت_سوبورتيد` | `awswrangler.exceptions.NotSupported` | دالة |
| `اوسورانجلير_يكسيبتيونس_نيبتون_حمّل_خطأ` | `awswrangler.exceptions.NeptuneLoadError` | دالة |
| `اوسورانجلير_يكسيبتيونس_ونديتيكتيد_نوع` | `awswrangler.exceptions.UndetectedType` | دالة |
| `اوسورانجلير_يكسيبتيونس_ونسوبورتيد_نوع` | `awswrangler.exceptions.UnsupportedType` | دالة |
| `اوسورانجلير_يكسيبتيونس_يمبتي_بيانات_فرام` | `awswrangler.exceptions.EmptyDataFrame` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت` | `awswrangler.exceptions.InvalidArgument` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت_قيمة` | `awswrangler.exceptions.InvalidArgumentValue` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت_كومبيناتيون` | `awswrangler.exceptions.InvalidArgumentCombination` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ارجومينت_نوع` | `awswrangler.exceptions.InvalidArgumentType` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_بيانات_فرام` | `awswrangler.exceptions.InvalidDataFrame` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_تابل` | `awswrangler.exceptions.InvalidTable` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_داتاباس_نوع` | `awswrangler.exceptions.InvalidDatabaseType` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_روليسيت_ديفينيتيون` | `awswrangler.exceptions.InvalidRulesetDefinition` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_بريماري_مفاتيح` | `awswrangler.exceptions.InvalidRedshiftPrimaryKeys` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_ديستستيل` | `awswrangler.exceptions.InvalidRedshiftDiststyle` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_ديستكي` | `awswrangler.exceptions.InvalidRedshiftDistkey` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_سورتستيل` | `awswrangler.exceptions.InvalidRedshiftSortstyle` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ريدشيفت_سورتكي` | `awswrangler.exceptions.InvalidRedshiftSortkey` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ستشيما_كونفيرجينك` | `awswrangler.exceptions.InvalidSchemaConvergence` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_كتاس_ابروتش_كويري` | `awswrangler.exceptions.InvalidCtasApproachQuery` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_كومبريسيون` | `awswrangler.exceptions.InvalidCompression` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_كونفيجوراتيون` | `awswrangler.exceptions.InvalidConfiguration` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_كونيكتيون` | `awswrangler.exceptions.InvalidConnection` | دالة |
| `اوسورانجلير_يكسيبتيونس_ينفاليد_ملف` | `awswrangler.exceptions.InvalidFile` | دالة |
| `اوسورانجلير_يمر_إنشاء_كلوستير` | `awswrangler.emr.create_cluster` | دالة |
| `اوسورانجلير_يمر_بويلد_سبارك_ستيب` | `awswrangler.emr.build_spark_step` | دالة |
| `اوسورانجلير_يمر_بويلد_ستيب` | `awswrangler.emr.build_step` | دالة |
| `اوسورانجلير_يمر_تيرمينات_كلوستير` | `awswrangler.emr.terminate_cluster` | دالة |
| `اوسورانجلير_يمر_جلب_ستيب_حالة` | `awswrangler.emr.get_step_state` | دالة |
| `اوسورانجلير_يمر_جلب_كلوستير_حالة` | `awswrangler.emr.get_cluster_state` | دالة |
| `اوسورانجلير_يمر_سوبميت_سبارك_ستيب` | `awswrangler.emr.submit_spark_step` | دالة |
| `اوسورانجلير_يمر_سوبميت_ستيب` | `awswrangler.emr.submit_step` | دالة |
| `اوسورانجلير_يمر_سوبميت_ستيبس` | `awswrangler.emr.submit_steps` | دالة |
| `اوسورانجلير_يمر_سوبميت_يكر_كريدينتيالس_ريفريش` | `awswrangler.emr.submit_ecr_credentials_refresh` | دالة |
| `اوسورانجلير_يمر_سيرفيرليس_إنشاء_ابليكاتيون` | `awswrangler.emr_serverless.create_application` | دالة |
| `اوسورانجلير_يمر_سيرفيرليس_انتظار_جوب` | `awswrangler.emr_serverless.wait_job` | دالة |
| `اوسورانجلير_يمر_سيرفيرليس_سبارك_سوبميت_جوب_ارجس` | `awswrangler.emr_serverless.SparkSubmitJobArgs` | دالة |
| `اوسورانجلير_يمر_سيرفيرليس_شغّل_جوب` | `awswrangler.emr_serverless.run_job` | دالة |
| `اوسورانجلير_يمر_سيرفيرليس_هيف_شغّل_جوب_ارجس` | `awswrangler.emr_serverless.HiveRunJobArgs` | دالة |
| `اوسورانجلير_بانداس_TYPE_تشيكينج` | `awswrangler.pandas.TYPE_CHECKING` | ثابت |
| `اوسورانجلير_بوستجريسقل_TYPE_تشيكينج` | `awswrangler.postgresql.TYPE_CHECKING` | ثابت |
| `اوسورانجلير_بيانات_ابي_ردس_TYPE_تشيكينج` | `awswrangler.data_api.rds.TYPE_CHECKING` | ثابت |
| `اوسورانجلير_بيانات_ابي_ريدشيفت_TYPE_تشيكينج` | `awswrangler.data_api.redshift.TYPE_CHECKING` | ثابت |
| `اوسورانجلير_سقلسيرفير_TYPE_تشيكينج` | `awswrangler.sqlserver.TYPE_CHECKING` | ثابت |
| `اوسورانجلير_ميسقل_TYPE_تشيكينج` | `awswrangler.mysql.TYPE_CHECKING` | ثابت |
| `اوسورانجلير_وراكل_TYPE_تشيكينج` | `awswrangler.oracle.TYPE_CHECKING` | ثابت |
