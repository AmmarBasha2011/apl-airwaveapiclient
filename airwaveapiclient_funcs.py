"""مولّد تلقائياً — مكتبة airwaveapiclient لـ APL.

مكتبة airwaveapiclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية airwaveapiclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIRWAVEAPICLIENT_FUNCS = {
    "يروافيبيكلينت_اب_جراف_AP_جراف": "airwaveapiclient.ap_graph.APGraph",
    "يروافيبيكلينت_اب_جراف_AP_جراف_باندويدث_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.bandwidth_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_باندويدث_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.bandwidth_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_باندويدث_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.bandwidth_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_تشانيل_وتيليزاتيون_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.channel_utilization_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_تشانيل_وتيليزاتيون_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.channel_utilization_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_تشانيل_وتيليزاتيون_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.channel_utilization_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_جراف_وقت_فورمات": "airwaveapiclient.ap_graph.APGraph.graph_time_format",
    "يروافيبيكلينت_اب_جراف_AP_جراف_دوت_11_كاونتيرس_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.dot11_counters_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_دوت_11_كاونتيرس_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.dot11_counters_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_دوت_11_كاونتيرس_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.dot11_counters_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_بوير_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.radio_power_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_بوير_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.radio_power_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_بوير_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.radio_power_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_تشانيل_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.radio_channel_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_تشانيل_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.radio_channel_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_تشانيل_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.radio_channel_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_جودبوت_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.radio_goodput_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_جودبوت_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.radio_goodput_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_جودبوت_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.radio_goodput_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_نويس_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.radio_noise_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_نويس_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.radio_noise_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_نويس_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.radio_noise_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_يرورس_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.radio_errors_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_يرورس_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.radio_errors_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_راديو_يرورس_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.radio_errors_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_كلينت_عدد_802_دوت_11_اك": "airwaveapiclient.ap_graph.APGraph.client_count_802dot11ac",
    "يروافيبيكلينت_اب_جراف_AP_جراف_كلينت_عدد_802_دوت_11_ان": "airwaveapiclient.ap_graph.APGraph.client_count_802dot11an",
    "يروافيبيكلينت_اب_جراف_AP_جراف_كلينت_عدد_802_دوت_11_بجن": "airwaveapiclient.ap_graph.APGraph.client_count_802dot11bgn",
    "يروافيبيكلينت_اب_جراف_AP_جراف_ورلينكود": "airwaveapiclient.ap_graph.APGraph.urlencode",
    "يروافيبيكلينت_يروافيبيكلينت_AP_ديتيل": "airwaveapiclient.airwaveapiclient.APDetail",
    "يروافيبيكلينت_يروافيبيكلينت_AP_قائمة": "airwaveapiclient.airwaveapiclient.APList",
    "يروافيبيكلينت_يروافيبيكلينت_AP_قائمة_سيرتش": "airwaveapiclient.airwaveapiclient.APList.search",
    "يروافيبيكلينت_يروافيبيكلينت_ريبورت": "airwaveapiclient.airwaveapiclient.Report",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_اب_ديتيل": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.ap_detail",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_اب_سيرتش": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.ap_search",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_اب_قائمة": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.ap_list",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_ابي_مسار": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.api_path",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_امب_إحصاءات": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.amp_stats",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_روجوي_ديتيل": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.rogue_detail",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_فولدير_قائمة": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.folder_list",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_كلينت_ديتيل": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.client_detail",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_كلينت_سيرتش": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.client_search",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_كلينت_لوكاتيون": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.client_location",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_لاتيست_ريبورت": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.latest_report",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_لوجاوت": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.logout",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_لوجين": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.login",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_ورلينكود": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.urlencode",
    "يروافيبيكلينت_يروافيبيكلينت_ير_واف_API_كلينت_يد_بارامس": "airwaveapiclient.airwaveapiclient.AirWaveAPIClient.id_params",
}

AIRWAVEAPICLIENT_CONSTS = {
}

IMPORT_MODULES = ['airwaveapiclient', 'airwaveapiclient.airwaveapiclient', 'airwaveapiclient.ap_graph']
IMPORT_CHECK = r"(?<![\w.])(?:airwaveapiclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIRWAVEAPICLIENT_HELP = [
    "# airwaveapiclient - مكتبة airwaveapiclient للغة APL",
]

_AIRWAVEAPICLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _airwaveapiclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIRWAVEAPICLIENT_CONSTS:
        return AIRWAVEAPICLIENT_CONSTS[word]
    if word in AIRWAVEAPICLIENT_FUNCS:
        return AIRWAVEAPICLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIRWAVEAPICLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIRWAVEAPICLIENT_TOKEN.sub(_airwaveapiclient_replace, text)
