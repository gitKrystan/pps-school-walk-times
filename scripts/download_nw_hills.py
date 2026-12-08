import osmnx as ox, time
ox.settings.overpass_url='https://maps.mail.ru/osm/tools/overpass/api'
ox.settings.requests_timeout=900
ox.settings.useful_tags_way += ['crossing','cycleway','cycleway:left','cycleway:right','cycleway:both','bicycle','bridge']
ox.settings.useful_tags_node += ['highway','crossing']
bb=(-122.95,45.53,-122.80,45.72)
for nt in ['walk','bike']:
    for a in range(4):
        try: G=ox.graph_from_bbox(bb,network_type=nt,simplify=True); break
        except Exception as e: print('retry',nt,a,str(e)[:200],flush=True); time.sleep(30*(a+1))
    ox.save_graphml(G,f'{nt}_nw2.graphml'); print(nt,len(G),G.number_of_edges(),flush=True)
