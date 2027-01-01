// Album fiction. These are companion scenes, never campaign records.
const lore=[
 [56,'a scene painter','My aunt folded lunch boats on Pepper Key. At the palace she found the players throwing away whole speeches after one night. She showed them how to pleat a page for the water. Open it halfway and you have a scale.'],
 [7,'a stable hand','A pass cook once laid our mule’s nose on paper to see how broad to cut the bag. He kept the tracing with his travelers’ footprints. Twenty foaling seasons later we still order the width of old Bean.'],
 [3,'a kiln hand','When the pumps were new my mother carried a row of wet clay dumplings down from Red Loam. The cooks tried pleats on them until they could seal supper in the dark. I fired the best one.'],
 [20,'a button cutter','I went up to Grey Hoof for glue and came down with a bride and a sack of horn offcuts. Her family count our years together by the sacks they’ve sent since.'],
 [33,'a salt raker','The orchard boats used to take our salt home in their empty orange crates. Then one crew brought back the peel, cured in the seams. Grandmother was on that boat. She still gets the first ring.'],
 [47,'a seamstress','My people at Silt Tongue showed a child’s growth with a red peg in the bank. Up here the earth was too hard. Mother started adding a hand’s breadth of red to my sleeve each winter.'],
 [35,'a tenant','Before the ford had a dry room to rent, a basket maker came down from Rainstairs and wove a little seat between two rafters. Our first landlord charged by the swing.'],
 [14,'a wedding guest','They laughed at the grooves my father filed into the sticks. He showed them the calluses on a tow hand’s paw. By my wedding every place in the kitchen was laid that way.'],
 [37,'a soup runner','When I came from Rime Hall I cut a notch in each pail for a tall guest who needed seconds. The crews began to cut their own marks. After a winter I could read every name.'],
 [27,'a dyer’s apprentice','In my grandmother’s day the shell buyers at Blue Basket paid in pale thread. The first dyer to leave a buttonhole white married a buyer. For years we called that stitch her dowry.'],
 [44,'a caulker','We once laid a thumb in the pitch to say who had worked on a hull. My brother left for the islands and took the custom with him. His first reels stick to your paws to this day.'],
 [54,'a night baker','My mother knew the Twin Creeks boats by ear. When she went deaf the rowers brought their names on paper. For years she kept the slips in the flour jar. Even now I dust each one.']
];
function oral(i){
 const [p,voice,quote]=lore[i];
 return '<div class="oral"><span class="small red">Oral history · Album fiction</span><p>“'+esc(quote)+'”</p><div>— '+esc(voice)+' in '+esc(D.names[i])+'</div><div class="pair">'+command('Visit '+esc(D.voices[p][1])+' '+icon('forward'),'visit','subtle','data-district="'+p+'"')+'</div></div>';
}
