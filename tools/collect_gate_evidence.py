#!/usr/bin/env python3
"""Collect public shipped-gate evidence into gate-evidence.json.

For each shipped package version below (update this table on every
coordinated release): git ls-remote tag/HEAD, the public Actions
workflow page's embedded run data (a successful run on
refs/tags/<tag>), and HTTP status of the release page and of
SHA256SUMS at the tag. Only observed values are written; a package
without a successful tag CI run records ci=null and will not derive
Shipped. Network required; run deliberately, not in CI.
"""
import json,re,html,subprocess,urllib.request,datetime,sys
SHIPPED={"blood-security":"0.4.1","bloodstack-ai":"0.1.1","bloodstack-auth":"0.5.1","bloodstack-authz":"0.2.1","bloodstack-crdt":"0.1.2","bloodstack-dbtools":"0.1.1","bloodstack-deploy":"0.1.2","bloodstack-edge":"0.1.1","bloodstack-genui":"0.1.1","bloodstack-graphql":"0.1.2","bloodstack-grpc":"0.1.2","bloodstack-i18n":"0.3.2","bloodstack-image":"0.1.2","bloodstack-lint":"0.1.1","bloodstack-mail":"0.2.2","bloodstack-orm":"0.3.1","bloodstack-otel":"0.1.1","bloodstack-payments":"0.1.2","bloodstack-pdf":"0.1.1","bloodstack-queue":"0.4.1","bloodstack-realtime":"0.1.1","bloodstack-release":"0.1.2","bloodstack-rpc":"0.2.1","bloodstack-search":"0.1.2","bloodstack-ssh":"0.1.1","bloodstack-sso":"0.1.2","bloodstack-storage":"0.1.1","bloodstack-sync":"0.1.2","bloodstack-template":"0.4.1","bloodstack-test":"0.1.1","bloodstack-wasm":"0.1.1","bloodstack-workflow":"0.1.2","create-bloodstack":"0.1.2","bloodstack-reference-app":"0.1.1"}
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=30) as r: return r.status,r.read().decode('utf-8','replace')
out={}
for pid,ver in SHIPPED.items():
    tag=f"v{ver}"; repo=f"0xLulzSec/{pid}"
    ls=subprocess.run(['git','ls-remote',f'https://github.com/{repo}.git','HEAD',f'refs/tags/{tag}',f'refs/tags/{tag}^{{}}'],capture_output=True,text=True,timeout=60).stdout
    refs={}
    for line in ls.splitlines():
        sha,ref=line.split(); refs[ref]=sha
    tag_commit=refs.get(f'refs/tags/{tag}^{{}}') or refs.get(f'refs/tags/{tag}')
    head=refs.get('HEAD')
    # actions runs
    _,page=get(f'https://github.com/{repo}/actions/workflows/ci.yml')
    m=re.search(r'data-target="react-app\.embeddedData"[^>]*>(.*?)</script>',page,re.S)
    runs=json.loads(html.unescape(m.group(1)))['payload']['workflowRunsRoute']['workflowRuns'] if m else []
    ci=None
    for r in runs:
        if r.get('branch',{}).get('name')==f'refs/tags/{tag}' and r['state'].get('conclusion')=='WORKFLOW_RUN_CONCLUSION_SUCCESS':
            ci={'run_url':r['runUrl'],'run_id':r['id'],'conclusion':'success','ref':f'refs/tags/{tag}','created_at':r['createdAt']['timestamp'],'failed':0}; break
    rel_status,_=get(f'https://github.com/{repo}/releases/tag/{tag}')
    sums_status,_=get(f'https://raw.githubusercontent.com/{repo}/{tag}/SHA256SUMS')
    out[pid]={'version':ver,'tag':tag,'tag_commit':tag_commit,'head':head,'ci':ci,
      'release_url':f'https://github.com/{repo}/releases/tag/{tag}','release_http':rel_status,
      'sha256sums_url':f'https://github.com/{repo}/blob/{tag}/SHA256SUMS','sha256sums_http':sums_status}
    print(pid,ver,tag_commit[:7] if tag_commit else None,'head',head[:7] if head else None,'ci',ci['run_id'] if ci else None,rel_status,sums_status,flush=True)
doc={'collected_at':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).isoformat(timespec='seconds'),
 'toolchain':'0.0.29','toolchain_artifact_sha256':'9b79537d6096747979ea1d63d92a14aacd4a041ab8e1b4c6e8e74329ab421083',
 'method':'git ls-remote tag/HEAD; public Actions workflow page embedded run data (success run on refs/tags/<tag>); release page and raw SHA256SUMS at tag HTTP status',
 'packages':out}
import pathlib; out_path=pathlib.Path(__file__).parent.parent/'gate-evidence.json'; json.dump(doc,open(out_path,'w'),indent=2); print('wrote',out_path)
bad=[k for k,v in out.items() if not(v['tag_commit'] and v['ci'] and v['release_http']==200 and v['sha256sums_http']==200)]
print('BAD',bad)
