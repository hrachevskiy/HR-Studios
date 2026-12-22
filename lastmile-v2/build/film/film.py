import asyncio,sys,base64,os,time
from playwright.async_api import async_playwright
# film.py name outdir WxH ss frames|all [extra]
name,out,wh,ss,fr=sys.argv[1:6];extra=sys.argv[6] if len(sys.argv)>6 else None;W,H=map(int,wh.split('x'));os.makedirs(out,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':W,'height':H}); pg.set_default_timeout(0)
        pg.on('pageerror',lambda e:print('ERR',str(e)[:500],flush=True)); pg.on('console',lambda m:print('C',m.text[:1200],flush=True) if m.type=='error' and '404' not in m.text else None)
        await pg.goto('http://localhost:8770/stage.html'); await pg.wait_for_timeout(500)
        n=await pg.evaluate('([a,w,h,s,e])=>FILM.open(a,w,h,s,e)',[name,W,H,float(ss),extra])
        want=set(range(n)) if fr=='all' else {min(n-1,int(float(x)*24)) for x in fr.split(',')}
        if fr=='all': want={i for i in want if not os.path.exists(f'{out}/{i:04d}.jpg')}
        t0=time.time();k=0;last=max(want) if want else -1
        for i in range(last+1):
            d=await pg.evaluate('([i,s])=>FILM.frame(i,s)',[i,i not in want])
            if d: open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]));k+=1
        print(name,n,'frames; rendered',k,'avg s',round((time.time()-t0)/max(k,1),2),flush=True)
        await b.close()
asyncio.run(main())
