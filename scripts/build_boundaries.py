import geopandas as gpd, pandas as pd, json, sys
from shapely.ops import unary_union
cur=gpd.read_file('bnd/cur.geojson').to_crs(2913); rs=gpd.read_file('bnd/rs.geojson').to_crs(2913)
rs=rs[rs.scenario.fillna('').str.startswith('Superintend')].copy()
rs['geometry']=rs.buffer(0)
REN={'Lee':'Sunrise','Lane':'Brentwood','MLK Jr':'Dr. MLK Jr.','Cesar Chavez':'César Chávez','César Chávez':'César Chávez','Mt Tabor':'Mt. Tabor','Tubman':'Harriet Tubman','Gray':'Robert Gray','Sunnyside Environmental':'Sunnyside','Bridger Creative Science':'Bridger'}
def nm(s): return REN.get(s,s)
GONE={'Grade_1_Choice1_Name':{'Beach','Peninsula','Sabin','Creston','Buckman','Irvington','Rose City Park','Lewis','Marysville','Woodmere','César Chávez'},
      'Grade_6_Choice1_Name':{'Beverly Cleary','Laurelhurst','Sunnyside','Faubion','Vernon','César Chávez','Bridger','Creston','Marysville'}}
def build(field, grades):
    base=cur[[field,'geometry']].rename(columns={field:'school'}); base['school']=base.school.map(nm)
    base=base.dissolve('school').reset_index(); base['geometry']=base.buffer(0)
    prop=base.copy(); moved={}
    for _,p in rs[rs.Grades.isin(grades)].sort_values('Year').iterrows():
        frm,to=nm(p.School_From),nm(p.School_To); patch=p.geometry
        hit=prop.school==frm
        if not hit.any():
            # From name not in this level's map (e.g. Irvington area's middle school): overwrite the patch area
            prop['geometry']=prop.geometry.difference(patch); inter=patch
        else:
            prop.loc[hit,'geometry']=prop.loc[hit,'geometry'].difference(patch)
            inter=base[base.school==frm].geometry.union_all().intersection(patch)
        if (prop.school==to).any(): prop.loc[prop.school==to,'geometry']=prop.loc[prop.school==to,'geometry'].union(inter)
        else: prop=pd.concat([prop,gpd.GeoDataFrame({'school':[to]},geometry=[inter],crs=prop.crs)])
        moved.setdefault(frm,to)
    # closing / converting schools: fold leftover slivers into their receiving school
    for frm,to in moved.items():
        r=prop.school==frm
        if r.any() and r.sum() and frm in GONE[field]:
            g=prop.loc[r].geometry.union_all(); prop=prop[~r]
            prop.loc[prop.school==to,'geometry']=prop.loc[prop.school==to,'geometry'].union(g)
    if field=='Grade_6_Choice1_Name' and (prop.school=='Laurelhurst').any():
        # memo: Laurelhurst 6-8 -> Mt. Tabor (2027); not drawn in the PPS change layer
        g=prop[prop.school=='Laurelhurst'].geometry.union_all(); prop=prop[prop.school!='Laurelhurst']
        prop.loc[prop.school=='Mt. Tabor','geometry']=prop.loc[prop.school=='Mt. Tabor','geometry'].union(g)
    prop['geometry']=prop.buffer(0); prop=prop[prop.area>2000]
    return base,prop
out={}
for lv,field,grades in (('elem','Grade_1_Choice1_Name',['grK5','grk8']),('middle','Grade_6_Choice1_Name',['gr68','grk8'])):
    b,p=build(field,grades)
    print(lv,'current',len(b),'proposed',len(p))
    print('  proposed schools:',sorted(p.school)) 
    for tag,g in (('current',b),('proposed',p)):
        g=g.to_crs(4326); g['geometry']=g.simplify(0.00004)
        g.to_file(f'bnd/{lv}_{tag}.geojson',driver='GeoJSON')
