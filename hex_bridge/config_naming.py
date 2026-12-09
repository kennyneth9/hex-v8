"""Rename config labels only; no credentials or connection options are changed."""
import base64,json
SUPPORTED={'vless','trojan','ss','hysteria2','hy2','tuic'}
def hex_name(link):
    if not isinstance(link,str):return link
    scheme=link.split('://',1)[0].lower()
    try:
        if scheme=='vmess':
            data=link[8:].replace('-','+').replace('_','/')
            obj=json.loads(base64.b64decode(data+'='*((-len(data))%4)).decode())
            obj['ps']='HEX'
            return 'vmess://'+base64.b64encode(json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode()).decode()
        if scheme in SUPPORTED:return link.split('#',1)[0]+'#HEX'
    except (ValueError,TypeError,UnicodeError):pass
    return link
