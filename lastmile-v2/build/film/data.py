import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        out={}
        for name in ('map','race'):
            pg=await b.new_page(viewport={'width':320,'height':180}); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(0)
            await pg.goto('http://localhost:8770/stage.html'); n=await pg.evaluate("n=>FILM.open(n,320,180,1,null)",name)
            if name=='map':
                out['map']=await pg.evaluate("""n=>{const t=[],p=[],A=LM3D.look.API,V=A.THREE.Vector3;for(let i=0;i<n;i++){FILM.frame(i,true);if(i%6==0||i==n-1){const c=FILM.sc.W.cam;c.updateMatrixWorld();t.push(+(i/24).toFixed(3));p.push(LM_CITY.d.map(d=>{const q=new V(d[1],A.H(d[1],d[2])+520,d[2]).project(c);return [+((q.x+1)/2).toFixed(4),+((1-q.y)/2).toFixed(4)]}))}}return {t,p}}""",n)
                print(out['map']['p'][-1])
            else:
                await pg.evaluate("()=>{for(let i=0;i<30;i++)FILM.frame(i,true)}"); out['race']=await pg.evaluate("()=>{const r=FILM.sc.raceInfo;return r}"); print(out['race'])
            await pg.close()
        open('/home/claude/hr-studios/lastmile-v2/assets/film/film-data.js','w').write('window.LM_FILM='+json.dumps(out,separators=(',',':'))+';'); await b.close()
asyncio.run(main())
