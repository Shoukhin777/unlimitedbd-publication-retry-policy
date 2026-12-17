"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    from datetime import timedelta
    now=instant(d["now"]); last=instant(d["last_attempt"])
    delay=integer(d["min_delay_seconds"],0,2592000)
    if last>now: raise ValueError("last_attempt in future")
    earliest=last+timedelta(seconds=delay)
    if d.get("provider_not_before") is not None:
        earliest=max(earliest,instant(d["provider_not_before"]))
    if d.get("authorization_valid") is not True: state="blocked_authorization"
    elif d.get("outcome")!="rejected_before_creation": state="blocked_uncertain_outcome"
    elif now<earliest: state="cooldown"
    else: state="eligible_for_new_review"
    return {"state":state,"not_before":earliest.isoformat()}
