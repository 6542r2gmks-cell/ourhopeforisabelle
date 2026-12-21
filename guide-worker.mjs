const root = "https://ourhopeforisabelle.com";
const api = root + "/ai/guides";
const catalog = root + "/.well-known/api-catalog";
const description = root + "/ai/openapi.json";
const schema = {
  openapi:"3.1.0",info:{title:"Our Hope for Isabelle family guides",version:"1.0.0",
  description:"Read-only Christian family support. Use the original guide URLs when citing. No personal information or clinical advice."},
  servers:[{url:root}],
  paths:{
    "/ai/guides":{get:{operationId:"listGuides",summary:"List public family guides and canonical sources",responses:{200:{description:"Guide directory",content:{"application/json":{schema:{type:"object",properties:{guides:{type:"array",items:{type:"object"}}}}}}}}}},
    "/ai/guides/{id}":{get:{operationId:"readGuide",summary:"Read a public guide, including its sources",parameters:[{name:"id",in:"path",required:true,schema:{type:"string",pattern:"^[a-z0-9-]+$"}}],responses:{200:{description:"Published guide",content:{"text/markdown":{schema:{type:"string"}}}},404:{description:"Unknown guide"}}}}
  }
};
function reply(req,body,status=200,type="application/json",canonical=null){
  const headers = new Headers({"Content-Type":type+"; charset=utf-8","Cache-Control":status===200?"public, max-age=300":"no-store","X-Robots-Tag":"noindex, follow","X-Content-Type-Options":"nosniff","Access-Control-Allow-Origin":"*"});
  if(canonical) headers.set("Link",'<'+canonical+'>; rel="canonical"');
  if(status===405) headers.set("Allow","GET, HEAD");
  return new Response(req.method==="HEAD"?null:body,{status,headers});
}
export default {
  async fetch(request){
    const url=new URL(request.url);
    const error=code=>reply(request,JSON.stringify({status:code}),code);
    if(!["GET","HEAD"].includes(request.method)) return error(405);
    if(url.origin!==root) return error(404);
    if(url.pathname==="/.well-known/api-catalog")
      return reply(request,JSON.stringify({linkset:[{anchor:api,"service-desc":[{href:description,type:"application/vnd.oai.openapi+json"}],"service-doc":[{href:root+"/about.html",type:"text/html"}]}]}),200,"application/linkset+json");
    if(url.pathname==="/ai/openapi.json") return reply(request,JSON.stringify(schema),200,"application/vnd.oai.openapi+json");
    const id=url.pathname.match(/^\/ai\/guides\/([a-z0-9-]{1,64})$/)?.[1];
    if(!id && url.pathname!=="/ai/guides") return error(404);
    // Only fetch generated files. Never forward query strings, cookies, headers or bodies.
    try {
      const res=await fetch(root+"/guide-data/"+(id?id+".txt":"catalog.json"),{redirect:"manual"});
      if(res.status===404) return error(404);
      if(res.status!==200 || (res.headers.get("Content-Type")||"").includes("text/html")) return error(502);
      if(!id){
        const data=await res.json();
        if(!Array.isArray(data.guides)) return error(502);
        return reply(request,JSON.stringify(data),200,"application/json",root+"/resources.html");
      }
      const canonical=root+"/"+(id==="index"?"":id+".html");
      const text=await res.text();
      if(!text.includes("[Original guide]("+canonical+")")) return error(502);
      return reply(request,text,200,"text/markdown",canonical);
    } catch { return error(502); }
  }
};
