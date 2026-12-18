# Deploy — All courses as one app (AI Math, ML, JS+TS, MCP)

Static Next.js export (course လေးခုလုံး) served by nginx (`web/Dockerfile`), deployed with Helm.

| | |
|---|---|
| Namespace / release | `aimath` |
| Host | `aimath.drlinuxer.com` |
| Image | `harbor.drlinuxer.com/aimath/aimath-foundations:<tag>` (Harbor project `aimath`, public) |
| TLS | secret `drlinuxer-tls` (wildcard `*.drlinuxer.com`, copied from namespace `videograb`) |
| Chart | `deploy/helm/aimath-foundations` |

Current deployed tag: **1.2.3** (Helm revision 15) — multi-course app: `/python/`, `/math/`, `/ml/`, `/js/`, `/mcp/`။
ယခင် single-course releases `js` (ns `js`) နှင့် `mcp` (ns `mcp`) တို့သည် ဤ app တွင် ပေါင်းစည်းပြီးဖြစ်၍
retire/redirect ဆုံးဖြတ်ချက် လိုအပ်သည် (public DNS မရှိသေးသဖြင့် ယခုအထိ cluster အတွင်းသာ live)။

## Build & push

```bash
cd ~/Documents/AI-Math-Foundations-course
TAG=1.1.0
docker build -f web/Dockerfile -t harbor.drlinuxer.com/aimath/aimath-foundations:$TAG .
docker push harbor.drlinuxer.com/aimath/aimath-foundations:$TAG
```

## Deploy

```bash
kubectl create namespace aimath --dry-run=client -o yaml | kubectl apply -f -
# copy the wildcard TLS secret field-for-field (never printed)
kubectl -n videograb get secret drlinuxer-tls -o json | python3 -c '
import json,sys
s=json.load(sys.stdin)
s["metadata"].pop("resourceVersion",None); s["metadata"].pop("uid",None); s["metadata"].pop("creationTimestamp",None)
s["metadata"].pop("managedFields",None)
s["metadata"]["namespace"]="aimath"
print(json.dumps(s))' | kubectl apply -f -
helm upgrade --install aimath deploy/helm/aimath-foundations -n aimath --reset-values
kubectl -n aimath rollout status deploy/aimath-aimath-foundations
```

Chart ၏ `values.yaml` တွင် tag ပါပြီးဖြစ်၍ `--set image.tag` မလိုပါ။ ယခင် `--set` ဖြင့် သိမ်းထားသော
stored values ရှိပါက `--reset-values` ဖြင့် ဖယ်ရမည် (မဖယ်လျှင် ဟောင်း tag က override လုပ်နေမည်)။

## Verify

```bash
curl -sk --resolve aimath.drlinuxer.com:443:10.10.10.200 https://aimath.drlinuxer.com/ -o /dev/null -w '%{http_code}\n'
curl -skI --resolve aimath.drlinuxer.com:443:10.10.10.200 https://aimath.drlinuxer.com/pyodide/pyodide.asm.wasm | grep -i content-type
```

## Public access (outside the cluster)

DNS `aimath.drlinuxer.com` must exist and the reverse proxy on `10.10.10.16`
(Nginx Proxy Manager) needs a proxy host entry:

- `aimath.drlinuxer.com` → `https://10.10.10.200` (or `http://10.10.10.200`), websockets not required
- body size 16 MB, TLS via the existing wildcard cert

Until then, the ingress already answers correctly with `--resolve`.
