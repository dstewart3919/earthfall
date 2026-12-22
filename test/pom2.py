await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.6; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.3"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
await steps(170,1/30); await shot('q1'); await steps(360,1/30); await shot('q2'); await steps(700,1/30); await ef("__ef.Destroy.orbit.dist=6371*2.0"); await steps(3,1/30); await shot('q3')
