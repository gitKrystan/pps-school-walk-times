# Open PPS schools after the superintendent's rightsizing plan is fully in effect (fall 2028).
# (id, name, lat, lon, default_on, note)
# default_on = 0 for focus-option / lottery schools with no neighborhood attendance area.
ELEM = [
 ("abernethy","Abernethy",45.50583,-122.65171,1,"Receives part of Buckman (2027)"),
 ("ainsworth","Ainsworth",45.50988,-122.69989,1,""),
 ("alameda","Alameda",45.54748,-122.63734,1,""),
 ("arleta","Arleta",45.48606,-122.59667,1,"Receives Marysville (2028)"),
 ("astor","Astor K-8",45.57899,-122.72946,1,"Stays K-8"),
 ("atkinson","Atkinson",45.50490,-122.60451,1,"Receives Creston (2027)"),
 ("cleary","Beverly Cleary (Fernwood)",45.53693,-122.63196,1,"6-8 program closes 2027 → Beaumont. K-5 merged with Irvington; back in this building 2028"),
 ("boise","Boise-Eliot/Humboldt",45.54745,-122.67249,1,""),
 ("bridger","Bridger",45.51026,-122.58307,1,"6-8 program closes 2028 → Harrison Park (neighborhood + Creative Science focus)"),
 ("bridlemile","Bridlemile",45.49156,-122.72435,1,""),
 ("capitolhill","Capitol Hill",45.46419,-122.69625,1,""),
 ("chapman","Chapman",45.53322,-122.70575,1,""),
 ("chiefjoseph","Chief Joseph",45.57308,-122.69140,1,"Receives Beach (2027)"),
 ("clark","Clark",45.51355,-122.57064,1,""),
 ("chavez","César Chávez",45.58504,-122.71961,0,"K-5 Spanish immersion hub from 2027; no neighborhood area (English program → Rosa Parks)"),
 ("duniway","Duniway",45.46833,-122.62826,1,"Receives Lewis (2028)"),
 ("faubion","Faubion",45.57092,-122.63413,1,"6-8 program closes 2027 → Ockley Green"),
 ("forestpark","Forest Park",45.54271,-122.77735,1,""),
 ("glencoe","Glencoe",45.51724,-122.61123,1,""),
 ("grout","Grout",45.49137,-122.63319,1,""),
 ("hayhurst","Hayhurst",45.48073,-122.72962,1,""),
 ("jamesjohn","James John",45.59026,-122.75230,1,""),
 ("kelly","Kelly",45.47242,-122.57176,1,""),
 ("king","Dr. MLK Jr.",45.55763,-122.65951,1,"Receives Sabin (2027)"),
 ("laurelhurst","Laurelhurst",45.52921,-122.61962,1,"6-8 program closes 2027 → Mt. Tabor"),
 ("lent","Lent",45.48610,-122.56452,1,"Spanish immersion hub"),
 ("llewellyn","Llewellyn",45.47673,-122.65236,1,""),
 ("maplewood","Maplewood",45.47140,-122.72987,1,""),
 ("markham","Markham",45.44923,-122.72615,1,""),
 ("rieke","Rieke",45.47711,-122.69528,1,""),
 ("rigler","Rigler",45.55645,-122.60834,1,"Spanish immersion hub"),
 ("rosaparks","Rosa Parks",45.58790,-122.71287,1,"Receives Peninsula (2027)"),
 ("scott","Scott",45.55462,-122.59425,1,"Receives Rose City Park (2028)"),
 ("sitton","Sitton",45.59994,-122.75836,1,""),
 ("skyline","Skyline K-8",45.60760,-122.85690,1,"Stays K-8"),
 ("stephenson","Stephenson",45.44105,-122.70375,1,""),
 ("sunnyside","Sunnyside",45.51477,-122.62891,1,"6-8 program closes 2027 → Hosford; receives part of Buckman"),
 ("sunrise","Sunrise (formerly Jason Lee)",45.53755,-122.56690,1,""),
 ("vernon","Vernon",45.56212,-122.64384,1,"6-8 program closes 2027 → Harriet Tubman"),
 ("vestal","Vestal",45.52473,-122.58010,1,""),
 ("whitman","Whitman",45.46771,-122.58782,1,"Receives Woodmere (2028)"),
 ("woodlawn","Woodlawn",45.57491,-122.65273,1,""),
 ("woodstock","Woodstock",45.48206,-122.61239,1,"Mandarin immersion"),
 ("richmond","Richmond",45.50637,-122.61973,0,"Japanese immersion; lottery"),
 ("winterhaven","Winterhaven K-8",45.49492,-122.65086,0,"Focus option; lottery"),
 ("odyssey","Odyssey K-8 (at Forest Park)",45.54271,-122.77735,0,"Focus option; moves to Forest Park 2028"),
 ("mlc","Metropolitan Learning Center",45.52669,-122.69323,0,"K-8 from 2027; focus option"),
 ("access","ACCESS Academy",45.47834,-122.67538,0,"Talented-and-gifted program; by application"),
]
MIDDLE = [
 ("beaumont","Beaumont",45.54899,-122.62162,1,"Gets Beverly Cleary 6-8 (2027)"),
 ("tubman","Harriet Tubman",45.53896,-122.66964,1,"Gets Vernon 6-8 (2027)"),
 ("ockley","Ockley Green",45.56720,-122.68113,1,"Gets Faubion 6-8 (2027)"),
 ("george","George",45.59599,-122.73622,1,"Gets César Chávez 6-8 (2027)"),
 ("brentwood","Brentwood (Lane building)",45.47132,-122.60091,1,""),
 ("hosford","Hosford",45.50606,-122.63772,1,"Gets Sunnyside 6-8 (2027)"),
 ("mttabor","Mt. Tabor",45.52083,-122.60369,1,"Gets Laurelhurst 6-8 (2027)"),
 ("kellogg","Kellogg",45.49867,-122.59152,1,"Atkinson feeds here"),
 ("roseway","Roseway Heights",45.54364,-122.58776,1,""),
 ("harrison","Harrison Park",45.50737,-122.57502,1,"Gets Bridger 6-8 (2028)"),
 ("jackson","Jackson",45.44921,-122.71540,1,""),
 ("gray","Robert Gray",45.48261,-122.70233,1,""),
 ("westsylvan","West Sylvan",45.50439,-122.76150,1,""),
 ("sellwood","Sellwood",45.46218,-122.65004,1,""),
 ("astor","Astor K-8",45.57899,-122.72946,1,"Stays K-8"),
 ("skyline","Skyline K-8",45.60760,-122.85690,1,"Stays K-8"),
 ("davinci","da Vinci Arts",45.52429,-122.63980,0,"Arts focus option; lottery"),
 ("winterhaven","Winterhaven K-8",45.49492,-122.65086,0,"Focus option; lottery"),
 ("odyssey","Odyssey K-8 (at Forest Park)",45.54271,-122.77735,0,"Focus option"),
 ("mlc","Metropolitan Learning Center",45.52669,-122.69323,0,"K-8 from 2027; focus option"),
 ("access","ACCESS Academy",45.47834,-122.67538,0,"Talented-and-gifted program; by application"),
]

# Closing (off by default). Category: 'closing'.
CLOSING_ELEM = [
 ("beach","Beach",45.55782,-122.68614,0,"Closes 2027 → Chief Joseph"),
 ("peninsula","Peninsula",45.58172,-122.70111,0,"Closes 2027 → Rosa Parks"),
 ("sabin","Sabin",45.55193,-122.64776,0,"Closes 2027 → Dr. MLK Jr."),
 ("creston","Creston",45.49579,-122.61412,0,"Closes 2027 → Atkinson"),
 ("buckman","Buckman",45.52004,-122.64856,0,"Closes 2027 → Abernethy or Sunnyside"),
 ("irvington","Irvington",45.53978,-122.65231,0,"Hosts merged Cleary-Irvington 2027-28; closes 2028"),
 ("rosecitypark","Rose City Park",45.53937,-122.60361,0,"Closes 2028 → Scott"),
 ("lewis","Lewis",45.47397,-122.61723,0,"Closes 2028 → Duniway"),
 ("marysville","Marysville",45.48753,-122.58347,0,"Closes 2028 → Arleta"),
 ("woodmere","Woodmere",45.47470,-122.58234,0,"Closes 2028 → Whitman"),
]
# Schools that stop serving grades 6-8 (off by default on the middle-school map).
LOSING_68 = [
 ("cleary","Beverly Cleary",45.53693,-122.63196,0,"6-8 program closes 2027 → Beaumont"),
 ("laurelhurst","Laurelhurst",45.52921,-122.61962,0,"6-8 program closes 2027 → Mt. Tabor"),
 ("sunnyside","Sunnyside",45.51477,-122.62891,0,"6-8 program closes 2027 → Hosford"),
 ("faubion","Faubion",45.57092,-122.63413,0,"6-8 program closes 2027 → Ockley Green"),
 ("vernon","Vernon",45.56212,-122.64384,0,"6-8 program closes 2027 → Harriet Tubman"),
 ("chavez","César Chávez",45.58504,-122.71961,0,"6-8 program closes 2027 → George"),
 ("bridger","Bridger",45.51026,-122.58307,0,"6-8 program closes 2028 → Harrison Park"),
 ("creston","Creston",45.49579,-122.61412,0,"K-5 only; not a 6-8 school"),
 ("marysville","Marysville",45.48753,-122.58347,0,"K-5 only; not a 6-8 school"),
]
# Creston and Marysville are K-5 schools (no grades 6-8 attendance area). Their grades 6-8 rows stay above only so the
# school order and the link codes do not change; the travel-time files and the map leave them out at this level.
NOT_68 = {"creston","marysville"}
LOTTERY = {"chavez","richmond","winterhaven","odyssey","mlc","access","davinci"}
def levels():
    def tag(rows, cat):
        return [dict(id=r[0],name=r[1],lat=r[2],lon=r[3],on=r[4],note=r[5],
                     cat=cat if cat else ("lottery" if r[0] in LOTTERY else "open")) for r in rows]
    return {"elem": tag(ELEM,None)+tag(CLOSING_ELEM,"closing"),
            "middle": tag(MIDDLE,None)+tag(LOSING_68,"closing")}
