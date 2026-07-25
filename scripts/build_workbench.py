#!/usr/bin/env python3
"""Build deterministic synthetic marketing sources and analytical evidence."""
import csv
import random
import sqlite3
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT, IMG = ROOT / "data", ROOT / "analysis" / "outputs", ROOT / "docs" / "images"

def write(name, rows):
    with (DATA / name).open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def build_sources():
    DATA.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True); IMG.mkdir(parents=True, exist_ok=True)
    segs = ["New Digital", "Local Loyalist", "Family Planner", "Premium Experience", "Lapsed"]
    fans=[]; consent=[]
    for i in range(1,421):
        fan=f"F{i:04d}"; seg=segs[(i-1)%5]
        fans.append({"fan_id":fan,"segment":seg,"home_state":"CA" if i%4 else "NV","recency_days":4+(i*11)%180,"prior_value_usd":20+(i*37)%760,"member_since":f"202{ i%5 }-0{1+i%9}-15"})
        consent.append({"fan_id":fan,"email_opt_in":int(i%11!=0),"sms_opt_in":int(i%7 not in (0,1)),"push_opt_in":int(i%5!=0),"consent_updated_at":f"2026-0{1+i%6}-{1+i%27:02d}","suppression_reason":"" if i%13 else "preference_center"})
    opts=[("email","Ticket interest"),("sms","Seat upgrade"),("push","Event reminder")]; campaigns=[]
    for i in range(1,37):
        ch,offer=opts[(i-1)%3]
        campaigns.append({"campaign_id":f"C{i:03d}","send_date":f"2026-{1+(i-1)//6:02d}-{3+(i*3)%24:02d}","channel":ch,"offer":offer,"target_segment":segs[(i+1)%5],"holdout_pct":10,"planned_audience":50+(i*17)%30})
    events=[]; eid=1
    for c in campaigns:
        eligible=[f for f in fans if f["segment"]==c["target_segment"]]
        for fan in eligible[:int(c["planned_audience"])]:
            fi=int(fan["fan_id"][1:]); ci=int(c["campaign_id"][1:]); delivered=int((fi+ci)%17!=0); clicked=int(delivered and (fi*3+ci)%7<2); converted=int(clicked and (fi+ci)%10 < (6 if fan["segment"] in ("Premium Experience","Local Loyalist") else 3)); revenue=(80+(fi*13+ci*17)%310) if converted else 0
            events.append({"engagement_id":f"E{eid:05d}","campaign_id":c["campaign_id"],"fan_id":fan["fan_id"],"delivered":delivered,"clicked":clicked,"converted":converted,"revenue_usd":revenue,"event_timestamp":c["send_date"]+"T18:00:00"}); eid+=1
    events += [dict(events[29]),dict(events[307]),dict(events[711])]
    attend=[]
    for i in range(1,841):
        attend.append({"attendance_id":f"A{i:05d}","fan_id":fans[(i*7)%420]["fan_id"],"event_type":"game" if i%3 else "stadium_event","event_date":f"2026-{1+i%6:02d}-{1+(i*5)%27:02d}","tickets":1+i%4,"spend_usd":45+(i*19)%380,"check_in_status":"checked_in" if i%19 else "unknown"})
    write("fan_profiles.csv",fans); write("consent_preferences.csv",consent); write("campaign_catalog.csv",campaigns); write("campaign_engagements.csv",events); write("event_attendance.csv",attend)

def analyze():
    db=sqlite3.connect(":memory:")
    for file in DATA.glob("*.csv"):
        with file.open() as f: rows=list(csv.DictReader(f)); cols=list(rows[0])
        db.execute("CREATE TABLE "+file.stem+" ("+",".join(c+" TEXT" for c in cols)+")")
        db.executemany("INSERT INTO "+file.stem+" VALUES ("+",".join("?" for _ in cols)+")",[[r[c] for c in cols] for r in rows])
    q="""SELECT p.segment,c.channel,COUNT(*) audience,SUM(CAST(e.delivered AS INTEGER)) delivered,SUM(CAST(e.clicked AS INTEGER)) clicks,SUM(CAST(e.converted AS INTEGER)) conversions,ROUND(SUM(CAST(e.revenue_usd AS REAL)),2) revenue FROM campaign_engagements e JOIN fan_profiles p USING(fan_id) JOIN campaign_catalog c USING(campaign_id) GROUP BY p.segment,c.channel ORDER BY revenue DESC"""
    rows=db.execute(q).fetchall()
    with (OUT/"segment_channel_performance.csv").open("w",newline="") as f:
        w=csv.writer(f); w.writerow(["segment","channel","audience","delivered","clicks","conversions","revenue_usd","ctr_pct","conversion_pct"]); [w.writerow([*r,round(100*r[4]/r[3],1) if r[3] else 0,round(100*r[5]/r[2],1)]) for r in rows]
    qa=[("duplicate_engagement_ids",db.execute("SELECT COUNT(*) FROM (SELECT engagement_id FROM campaign_engagements GROUP BY 1 HAVING COUNT(*)>1)").fetchone()[0],"Block downstream attribution until de-duplicated."),("suppressed_fans_with_channel_opt_in",db.execute("SELECT COUNT(*) FROM consent_preferences WHERE suppression_reason <> '' AND (email_opt_in='1' OR sms_opt_in='1' OR push_opt_in='1')").fetchone()[0],"Resolve suppression precedence before audience export."),("unknown_event_check_ins",db.execute("SELECT COUNT(*) FROM event_attendance WHERE check_in_status='unknown'").fetchone()[0],"Exclude from value scoring pending reconciliation.")]
    with (OUT/"warehouse_qa_exceptions.csv").open("w",newline="") as f: w=csv.writer(f); w.writerow(["check","exception_count","recommended_control"]); w.writerows(qa)
    plt.style.use("seaborn-v0_8-whitegrid"); fig,ax=plt.subplots(figsize=(12,5)); ax.bar([f"{r[0]}\n{r[1]}" for r in rows],[r[6] for r in rows],color="#B3995D"); ax.set_title("Attributed conversion revenue by audience segment and channel"); ax.set_ylabel("Synthetic revenue (USD)"); ax.tick_params(axis="x",rotation=55); fig.tight_layout(); fig.savefig(IMG/"segment-channel-revenue.png",dpi=180); plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,4.5)); values=[x[1] for x in qa]; ax.barh([x[0].replace("_"," ") for x in qa],values,color=["#AA0000","#D99A00","#4D7C0F"]); ax.set_title("Warehouse QA exceptions requiring an operational decision"); ax.set_xlabel("Exception count"); fig.tight_layout(); fig.savefig(IMG/"warehouse-qa-exceptions.png",dpi=180); plt.close(fig)
    best=rows[0]; (OUT/"executive_summary.txt").write_text(f"Synthetic workbench summary\nTop segment/channel: {best[0]} / {best[1]} (${best[6]:,.0f})\nDuplicate event IDs: {qa[0][1]}\n")

if __name__ == "__main__":
    build_sources(); analyze(); print("Built 5 source tables and reproducible analytical outputs.")
