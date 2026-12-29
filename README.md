Last updated: 2026-12-26

# مكتبة evm_py للغة APL

مكتبة evm_py للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `evm_py`.

## التثبيت

```
عمار مكتبة تحميل evm_py
```

أو من داخل مشروعك:

```apl
استورد evm_py
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `evm_py`، فلازم تكون متسطبة:

```
pip install evm-python
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 41، الثوابت: 35).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير` | `evm_py.async_http.AsyncHTTPWithProxyProvider` | دالة |
| `مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_اسينك_ماك_بوست_ريكويست` | `evm_py.async_http.AsyncHTTPWithProxyProvider.async_make_post_request` | دالة |
| `مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_جلب_ريكويست_كوارجس` | `evm_py.async_http.AsyncHTTPWithProxyProvider.get_request_kwargs` | دالة |
| `مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_جلب_ريكويست_هيديرس` | `evm_py.async_http.AsyncHTTPWithProxyProvider.get_request_headers` | دالة |
| `مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_ماك_ريكويست` | `evm_py.async_http.AsyncHTTPWithProxyProvider.make_request` | دالة |
| `مكتبة_بروكسي_جلب_ديناميك_هتب_بروكسي` | `evm_py.proxy.get_dynamic_http_proxy` | دالة |
| `مكتبة_بروكسي_جلب_ستاتيك_هتب_بروكسي` | `evm_py.proxy.get_static_http_proxy` | دالة |
| `مكتبة_بروكسي_جلب_هتب_بروكسي` | `evm_py.proxy.get_http_proxy` | دالة |
| `مكتبة_ملف_اقرأ_ملف` | `evm_py.file.read_file` | دالة |
| `مكتبة_ملف_جلب_بيانات_مسار` | `evm_py.file.get_data_path` | دالة |
| `مكتبة_ملف_جلب_جسون` | `evm_py.file.get_json` | دالة |
| `مكتبة_ملف_جلب_جسون_بيانات` | `evm_py.file.get_json_data` | دالة |
| `مكتبة_ملف_جلب_ملف_بيانات` | `evm_py.file.get_file_data` | دالة |
| `مكتبة_نيتورك_جلب_ربك` | `evm_py.network.get_rpc` | دالة |
| `مكتبة_نيتورك_جلب_سلسلة_يد` | `evm_py.network.get_chain_id` | دالة |
| `مكتبة_نيتورك_جلب_نيتورك` | `evm_py.network.get_network` | دالة |
| `مكتبة_وتيل_ضبط_سجل_ليفيل` | `evm_py.util.set_log_level` | دالة |
| `مكتبة_وتيل_نورماليز_جسون` | `evm_py.util.normalize_json` | دالة |
| `مكتبة_وتيل_ينيت_يفم_ادريس` | `evm_py.util.init_evm_address` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت` | `evm_py.evm_account.EvmAccount` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ترانسفير_توكين` | `evm_py.evm_account.EvmAccount.transfer_token` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_افتراضي_تكس_بارامس` | `evm_py.evm_account.EvmAccount.get_default_tx_params` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_بالانك` | `evm_py.evm_account.EvmAccount.get_balance` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_توكين_بالانك` | `evm_py.evm_account.EvmAccount.get_token_balance` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_جاس_بريك` | `evm_py.evm_account.EvmAccount.get_gas_price` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_نونك` | `evm_py.evm_account.EvmAccount.get_nonce` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_ديبوج` | `evm_py.evm_account.EvmAccount.log_debug` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_فيل` | `evm_py.evm_account.EvmAccount.log_fail` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_معلومات` | `evm_py.evm_account.EvmAccount.log_info` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_وارن` | `evm_py.evm_account.EvmAccount.log_warn` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_ير` | `evm_py.evm_account.EvmAccount.log_err` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سيجن_تكس` | `evm_py.evm_account.EvmAccount.sign_tx` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سيمولات_تكس` | `evm_py.evm_account.EvmAccount.simulate_tx` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_سيند_تكس_اند_انتظار_ريسيبت` | `evm_py.evm_account.EvmAccount.send_tx_and_wait_recipt` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ماك_تكس` | `evm_py.evm_account.EvmAccount.make_tx` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_ادر` | `evm_py.evm_account.EvmAccount.init_addr` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_اكاونت` | `evm_py.evm_account.EvmAccount.init_account` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_اكاونت_فروم_منيمونيك` | `evm_py.evm_account.EvmAccount.init_account_from_mnemonic` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_كونتراكت` | `evm_py.evm_account.EvmAccount.init_contract` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_كونتراكت_ويث_ابي_نص` | `evm_py.evm_account.EvmAccount.init_contract_with_abi_str` | دالة |
| `مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_ويب_3` | `evm_py.evm_account.EvmAccount.init_web3` | دالة |
| `مكتبة_اسينك_هتب_افتراضي_مهلة` | `evm_py.async_http.DEFAULT_TIMEOUT` | ثابت |
| `مكتبة_كونست_AVAX_تيستنيت` | `evm_py.const.AVAX_TESTNET` | ثابت |
| `مكتبة_كونست_BASE` | `evm_py.const.BASE` | ثابت |
| `مكتبة_كونست_BERA_تيستنيت` | `evm_py.const.BERA_TESTNET` | ثابت |
| `مكتبة_كونست_BSC` | `evm_py.const.BSC` | ثابت |
| `مكتبة_كونست_BSC_تيستنيت` | `evm_py.const.BSC_TESTNET` | ثابت |
| `مكتبة_كونست_CHZ_تيستنيت` | `evm_py.const.CHZ_TESTNET` | ثابت |
| `مكتبة_كونست_ETH` | `evm_py.const.ETH` | ثابت |
| `مكتبة_كونست_EVMOS` | `evm_py.const.EVMOS` | ثابت |
| `مكتبة_كونست_EVM_ادريس_طول` | `evm_py.const.EVM_ADDRESS_LENGTH` | ثابت |
| `مكتبة_كونست_LINEA` | `evm_py.const.LINEA` | ثابت |
| `مكتبة_كونست_MATIC` | `evm_py.const.MATIC` | ثابت |
| `مكتبة_كونست_MATIC_تيستنيت` | `evm_py.const.MATIC_TESTNET` | ثابت |
| `مكتبة_كونست_MAX_وينت256` | `evm_py.const.MAX_UINT256` | ثابت |
| `مكتبة_كونست_MODE` | `evm_py.const.MODE` | ثابت |
| `مكتبة_كونست_SONIC` | `evm_py.const.SONIC` | ثابت |
| `مكتبة_كونست_ZERO_G_تيستنيت` | `evm_py.const.ZERO_G_TESTNET` | ثابت |
| `مكتبة_كونست_ZERO_ادريس` | `evm_py.const.ZERO_ADDRESS` | ثابت |
| `مكتبة_كونست_اربيتروم` | `evm_py.const.ARBITRUM` | ثابت |
| `مكتبة_كونست_بوتانيكس_تيستنيت` | `evm_py.const.BOTANIX_TESTNET` | ثابت |
| `مكتبة_كونست_جرافيتي` | `evm_py.const.GRAVITY` | ثابت |
| `مكتبة_كونست_جنوسيس` | `evm_py.const.GNOSIS` | ثابت |
| `مكتبة_كونست_جويرلي` | `evm_py.const.GOERLI` | ثابت |
| `مكتبة_كونست_جينيسيس` | `evm_py.const.GENESIS` | ثابت |
| `مكتبة_كونست_روبستين` | `evm_py.const.ROPSTEN` | ثابت |
| `مكتبة_كونست_رينكيبي` | `evm_py.const.RINKEBY` | ثابت |
| `مكتبة_كونست_زكسينك_ERA` | `evm_py.const.ZKSYNC_ERA` | ثابت |
| `مكتبة_كونست_ساهارا_تيستنيت` | `evm_py.const.SAHARA_TESTNET` | ثابت |
| `مكتبة_كونست_ستاتوس` | `evm_py.const.STATUS` | ثابت |
| `مكتبة_كونست_سكرول` | `evm_py.const.SCROLL` | ثابت |
| `مكتبة_كونست_سيبوليا` | `evm_py.const.SEPOLIA` | ثابت |
| `مكتبة_كونست_فانتوم_تيستنيت` | `evm_py.const.FANTOM_TESTNET` | ثابت |
| `مكتبة_كونست_هومانيتي_تيستنيت` | `evm_py.const.HUMANITY_TESTNET` | ثابت |
| `مكتبة_كونست_وبتيميسم` | `evm_py.const.OPTIMISM` | ثابت |
| `مكتبة_يفم_اكاونت_ستاتوس` | `evm_py.evm_account.STATUS` | ثابت |
