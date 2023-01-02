import os 
from collections import defaultdict
assets = defaultdict(lambda: defaultdict(lambda: []))

for subdir, dirs, files in os.walk('.'):
    for file in files:
        fpath = os.path.join(subdir, file)
        if fpath[-6:] == 'uasset':
            fname = fpath.split('\\')[-1]
            if len(fname.split('_')[0]) <= 2 and fname.split('_')[0].isupper():
                folder = fpath.split('\\')[-2] # Folder name
                aname = '/Game/' + fpath[10:].replace('\\', '/') # Assetname
                aname = aname[:-6] + aname.split('/')[-1].split('.')[0]
                assets[fname.split('_')[0]][fname.split('_')[1].split('.')[0].lower()].append(aname)

output_str = ""
for key in ['SM', 'MI', 'M']:
    output_str += "\nmeshes_" + key + " = {\n"
    for item in list(assets[key].keys()):
        output_str += f"'{item}': " +  str(assets[key][item][0:1]) + ',\n'
        
    output_str += "}\n"

f = open('mesh_dict.py', 'w')
f.write(output_str)
f.close()