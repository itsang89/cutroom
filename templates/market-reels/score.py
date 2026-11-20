"""Make a stereo score and cue effects with local oscillators."""
from array import array
import math
import random
import wave


def synthesize(path, duration, events, lines):
    sr=24000
    events=sorted(events)
    voices=[(line['start'],line['start']+line['dur']) for line in lines]
    out=array('h')
    phase=math.tau
    rng=random.Random(62)
    event_index=0
    speech_index=0
    active=[]
    beat=.466
    for i in range(round(sr*duration)):
        t=i/sr
        while speech_index+1<len(voices) and t>voices[speech_index+1][0]-.12:
            speech_index+=1
        intro,end=voices[speech_index]
        speaking=min(1,max(0,(t-intro+.11)*9),max(0,(end+.24-t)*7))
        duck=1-.57*speaking
        root=[55,65.41,49,58.27][int(t/(beat*8))%4]
        pulse=t%beat
        kick=.12*math.exp(-pulse*15)*math.sin(phase*(48*pulse+1.7*(1-math.exp(-54*pulse))))
        pluck_phase=t%(beat/2)
        arp=[2,3,4,2.5][int(t/(beat/2))%4]
        pluck=.043*min(1,pluck_phase/.019)*math.exp(-pluck_phase*17)*math.sin(phase*root*arp*pluck_phase)
        pad=.017*(math.sin(phase*root*t)+.55*math.sin(phase*(2*root+.09)*t))
        hihat=.020*(rng.random()*2-1)*math.exp(-pluck_phase*52)
        cue=(kick+pad+pluck+hihat)*duck
        stereo=.012*math.sin(phase*(root*3.005)*t)*duck
        while event_index<len(events) and events[event_index][0]<=t:
            active.append(events[event_index]); event_index+=1
        active=[event for event in active if t-event[0]<.70]
        for when,name in active:
            dt=t-when
            amp=min(1,dt/.018)*math.exp(-dt*(9 if name=='hit' else 12))
            if name=='fall':
                wave_form=math.sin(phase*(156*dt-118*dt*dt))
                cue+=.19*amp*wave_form
            elif name=='rise':
                cue+=.16*amp*math.sin(phase*(182*dt+385*dt*dt))
            elif name=='hit':
                cue+=.18*amp*sum(math.sin(phase*f*dt) for f in (247,370,494))/3
                stereo+=.044*amp*math.sin(phase*497*dt)
            elif name in {'impact'}:
                cue+=.19*amp*math.sin(phase*(78*dt+1.3*(1-math.exp(-42*dt))))
            else:
                cue+=.12*amp*math.sin(phase*(614 if name=='tick' else 405)*dt)
        fade=min(1,.22+t*2.5,(duration-t)*1.9)
        out.extend((round((cue+stereo)*fade*32767),round((cue-stereo)*fade*32767)))
    with wave.open(str(path),'wb') as f:
        f.setparams((2,2,sr,0,'NONE','not compressed'))
        f.writeframes(out.tobytes())
