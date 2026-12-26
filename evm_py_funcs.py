"""مولّد تلقائياً — مكتبة evm_py لـ APL.

مكتبة evm_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية evm_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVM_PY_FUNCS = {
    "مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير": "evm_py.async_http.AsyncHTTPWithProxyProvider",
    "مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_اسينك_ماك_بوست_ريكويست": "evm_py.async_http.AsyncHTTPWithProxyProvider.async_make_post_request",
    "مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_جلب_ريكويست_كوارجس": "evm_py.async_http.AsyncHTTPWithProxyProvider.get_request_kwargs",
    "مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_جلب_ريكويست_هيديرس": "evm_py.async_http.AsyncHTTPWithProxyProvider.get_request_headers",
    "مكتبة_اسينك_هتب_اسينك_HTTP_ويث_بروكسي_بروفيدير_ماك_ريكويست": "evm_py.async_http.AsyncHTTPWithProxyProvider.make_request",
    "مكتبة_بروكسي_جلب_ديناميك_هتب_بروكسي": "evm_py.proxy.get_dynamic_http_proxy",
    "مكتبة_بروكسي_جلب_ستاتيك_هتب_بروكسي": "evm_py.proxy.get_static_http_proxy",
    "مكتبة_بروكسي_جلب_هتب_بروكسي": "evm_py.proxy.get_http_proxy",
    "مكتبة_ملف_اقرأ_ملف": "evm_py.file.read_file",
    "مكتبة_ملف_جلب_بيانات_مسار": "evm_py.file.get_data_path",
    "مكتبة_ملف_جلب_جسون": "evm_py.file.get_json",
    "مكتبة_ملف_جلب_جسون_بيانات": "evm_py.file.get_json_data",
    "مكتبة_ملف_جلب_ملف_بيانات": "evm_py.file.get_file_data",
    "مكتبة_نيتورك_جلب_ربك": "evm_py.network.get_rpc",
    "مكتبة_نيتورك_جلب_سلسلة_يد": "evm_py.network.get_chain_id",
    "مكتبة_نيتورك_جلب_نيتورك": "evm_py.network.get_network",
    "مكتبة_وتيل_ضبط_سجل_ليفيل": "evm_py.util.set_log_level",
    "مكتبة_وتيل_نورماليز_جسون": "evm_py.util.normalize_json",
    "مكتبة_وتيل_ينيت_يفم_ادريس": "evm_py.util.init_evm_address",
    "مكتبة_يفم_اكاونت_يفم_اكاونت": "evm_py.evm_account.EvmAccount",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ترانسفير_توكين": "evm_py.evm_account.EvmAccount.transfer_token",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_افتراضي_تكس_بارامس": "evm_py.evm_account.EvmAccount.get_default_tx_params",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_بالانك": "evm_py.evm_account.EvmAccount.get_balance",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_توكين_بالانك": "evm_py.evm_account.EvmAccount.get_token_balance",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_جاس_بريك": "evm_py.evm_account.EvmAccount.get_gas_price",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_جلب_نونك": "evm_py.evm_account.EvmAccount.get_nonce",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_ديبوج": "evm_py.evm_account.EvmAccount.log_debug",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_فيل": "evm_py.evm_account.EvmAccount.log_fail",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_معلومات": "evm_py.evm_account.EvmAccount.log_info",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_وارن": "evm_py.evm_account.EvmAccount.log_warn",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سجل_ير": "evm_py.evm_account.EvmAccount.log_err",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سيجن_تكس": "evm_py.evm_account.EvmAccount.sign_tx",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سيمولات_تكس": "evm_py.evm_account.EvmAccount.simulate_tx",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_سيند_تكس_اند_انتظار_ريسيبت": "evm_py.evm_account.EvmAccount.send_tx_and_wait_recipt",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ماك_تكس": "evm_py.evm_account.EvmAccount.make_tx",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_ادر": "evm_py.evm_account.EvmAccount.init_addr",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_اكاونت": "evm_py.evm_account.EvmAccount.init_account",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_اكاونت_فروم_منيمونيك": "evm_py.evm_account.EvmAccount.init_account_from_mnemonic",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_كونتراكت": "evm_py.evm_account.EvmAccount.init_contract",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_كونتراكت_ويث_ابي_نص": "evm_py.evm_account.EvmAccount.init_contract_with_abi_str",
    "مكتبة_يفم_اكاونت_يفم_اكاونت_ينيت_ويب_3": "evm_py.evm_account.EvmAccount.init_web3",
}

EVM_PY_CONSTS = {
    "مكتبة_اسينك_هتب_افتراضي_مهلة": "evm_py.async_http.DEFAULT_TIMEOUT",
    "مكتبة_كونست_AVAX_تيستنيت": "evm_py.const.AVAX_TESTNET",
    "مكتبة_كونست_BASE": "evm_py.const.BASE",
    "مكتبة_كونست_BERA_تيستنيت": "evm_py.const.BERA_TESTNET",
    "مكتبة_كونست_BSC": "evm_py.const.BSC",
    "مكتبة_كونست_BSC_تيستنيت": "evm_py.const.BSC_TESTNET",
    "مكتبة_كونست_CHZ_تيستنيت": "evm_py.const.CHZ_TESTNET",
    "مكتبة_كونست_ETH": "evm_py.const.ETH",
    "مكتبة_كونست_EVMOS": "evm_py.const.EVMOS",
    "مكتبة_كونست_EVM_ادريس_طول": "evm_py.const.EVM_ADDRESS_LENGTH",
    "مكتبة_كونست_LINEA": "evm_py.const.LINEA",
    "مكتبة_كونست_MATIC": "evm_py.const.MATIC",
    "مكتبة_كونست_MATIC_تيستنيت": "evm_py.const.MATIC_TESTNET",
    "مكتبة_كونست_MAX_وينت256": "evm_py.const.MAX_UINT256",
    "مكتبة_كونست_MODE": "evm_py.const.MODE",
    "مكتبة_كونست_SONIC": "evm_py.const.SONIC",
    "مكتبة_كونست_ZERO_G_تيستنيت": "evm_py.const.ZERO_G_TESTNET",
    "مكتبة_كونست_ZERO_ادريس": "evm_py.const.ZERO_ADDRESS",
    "مكتبة_كونست_اربيتروم": "evm_py.const.ARBITRUM",
    "مكتبة_كونست_بوتانيكس_تيستنيت": "evm_py.const.BOTANIX_TESTNET",
    "مكتبة_كونست_جرافيتي": "evm_py.const.GRAVITY",
    "مكتبة_كونست_جنوسيس": "evm_py.const.GNOSIS",
    "مكتبة_كونست_جويرلي": "evm_py.const.GOERLI",
    "مكتبة_كونست_جينيسيس": "evm_py.const.GENESIS",
    "مكتبة_كونست_روبستين": "evm_py.const.ROPSTEN",
    "مكتبة_كونست_رينكيبي": "evm_py.const.RINKEBY",
    "مكتبة_كونست_زكسينك_ERA": "evm_py.const.ZKSYNC_ERA",
    "مكتبة_كونست_ساهارا_تيستنيت": "evm_py.const.SAHARA_TESTNET",
    "مكتبة_كونست_ستاتوس": "evm_py.const.STATUS",
    "مكتبة_كونست_سكرول": "evm_py.const.SCROLL",
    "مكتبة_كونست_سيبوليا": "evm_py.const.SEPOLIA",
    "مكتبة_كونست_فانتوم_تيستنيت": "evm_py.const.FANTOM_TESTNET",
    "مكتبة_كونست_هومانيتي_تيستنيت": "evm_py.const.HUMANITY_TESTNET",
    "مكتبة_كونست_وبتيميسم": "evm_py.const.OPTIMISM",
    "مكتبة_يفم_اكاونت_ستاتوس": "evm_py.evm_account.STATUS",
}

IMPORT_MODULES = ['evm_py', 'evm_py.async_http', 'evm_py.const', 'evm_py.evm_account', 'evm_py.file', 'evm_py.network', 'evm_py.proxy', 'evm_py.util']
IMPORT_CHECK = r"(?<![\w.])(?:evm_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVM_PY_HELP = [
    "# evm_py - مكتبة evm_py للغة APL",
]

_EVM_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _evm_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVM_PY_CONSTS:
        return EVM_PY_CONSTS[word]
    if word in EVM_PY_FUNCS:
        return EVM_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVM_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVM_PY_TOKEN.sub(_evm_py_replace, text)
