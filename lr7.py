smezhnost = {            #смежность 
    1: [2,3,4],
    2: [4],
    3: [5,6],
    4: [],
    5: [9,10],
    6: [7,8],
    7: [],
    8: [],
    9: [],
    10: [] ,
    }
def tree_to_path(smezhnost, root=1):  #из смежности в материализованный
    result = {}  
    def go(vertex, path): # vertex - текущая вершина path - путь до неё
        if path == "": 
            result[vertex] = str(vertex)
        else: 
            result[vertex] = f"{path}.{vertex}"
        if vertex in smezhnost:
            for child in  smezhnost[vertex]:
                go(child, result[vertex])
    go(root, "")
    return result
paths = tree_to_path(smezhnost, 1)
print(paths)
materialized={
    1: '1',
    2: '1.2',
    3: '1.3',
    4: '1.4',
    5: '1.3.5',
    6: '1.3.6',
    7: '1.3.6.7',
    8: '2.3.6.8',
    9: '1.3.5.9',
    10: '1.3.5.10',
}
def materialized_to_adjacency(materialized): #из материализованного в смежность 
    smezhnost = {} 
    for vertex, path in materialized.items():
        if vertex not in smezhnost:
            smezhnost[vertex] = []
        if '.' in path:
            parts = path.split('.')
            parent = int(parts[-2])
            if parent not in smezhnost:
                smezhnost[parent] = []
            smezhnost[parent].append(vertex)
    return smezhnost
smezhnost = materialized_to_adjacency(materialized)
for vertex in sorted(smezhnost):
    print(f"{vertex}: {smezhnost[vertex]}")
