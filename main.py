dic = {}
stations = set()
#　標準入力からデータを読み込む
try:
    while True:
        l = input()
        if not l:
            break
        x_raw, y_raw, z_raw = l.split(',')
        x = int(x_raw)
        y = int(y_raw)
        z = float(z_raw)

# 辞書に往路と復路の両方を追加(key:駅番号, value:隣接駅と距離のリスト)
        if x not in dic:
            dic[x] = []
        dic[x].append((y,z))
        if y not in dic:
            dic[y] = []
        dic[y].append((x, z))
        
        stations.add(x)
        stations.add(y)
except EOFError:
    pass    

max_distance = 0.0
max_distance_path = []

# 深さ優先探索(DFS)を用いて、全ての駅から出発して可能な経路を探索
def dfs(current, current_path, current_distance, visited):
    global max_distance, max_distance_path

# 距離の更新
    if current_distance > max_distance:
        max_distance = current_distance
        max_distance_path = current_path.copy()

# 現在の駅から隣接する駅への探索
    if current in dic:
        for neighbor, distance in dic[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                current_path.append(neighbor)

                dfs(neighbor, current_path, current_distance + distance, visited)
                visited.remove(neighbor)
                current_path.pop()
        
# 問題内に「始点と終点を同じ点にしても構いません」と記載がありました。
# こちらの条件を満たすため、以下の処理では、現在の駅が経路の最初の駅と同じであれば、経路の長さが3以上の場合に限り、最大距離の更新を行うようにします。
# これにより、始点と終点が同じである経路も考慮されますが、単純な往復（例: 1 -> 2 -> 1）は問題の意に則さないと判断し除外しています。

# 以上のように問題文を解釈しましたが、「同じ点を 2 回通ることはできません」という条件もあるため、解釈が分かれると判断しました。
# よって以下の処理は補足という形でコメントアウトしています。

            # elif neighbor == current_path[0]:

            #     if len(current_path) >= 3:
            #         total_distance = current_distance + distance
            #         if total_distance > max_distance:
            #             max_distance = total_distance
            #             max_distance_path = current_path + [neighbor] 
                    
for station in stations:
    visited = set()
    visited.add(station) # 最初の駅を訪問済みとしてマーク
    dfs(station, [station], 0.0, visited)

print('\n'.join(map(str, max_distance_path)))