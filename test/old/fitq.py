await ef("__ef.warm.then(()=>1)")
print(await ef("JSON.stringify(__ef.WORLDS.map(w=>[w.name,!!__ef.fit(w),!!w.fit,!!w.kitted,!!w.warmed,!!w.awake]))"))
