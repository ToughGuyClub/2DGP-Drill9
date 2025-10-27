# 게임 내의 객체들의 생성과 소멸을 관리하는 모듈


# world[0] : 0 layer
# world[1] : 1 layer
# world[2] : 2 layer
world=[[],[],[]]

def add_object(o,depth=0):
    global world
    world[depth].append(o)

def add_objects(ol,depth=0):
    world[depth] += ol

# 게임 월드의 모든 객체들을 업데이트
def update():
    for layer in world:
        for o in layer:
            o.update()

# 게임 월드의 모든 객체들을 랜더링
def render():   #드로우
    for layer in world:
        for o in layer:
            o.draw()
def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return
    raise Exception('월드에 존재하지 않는 객체를 삭제하려고 함')