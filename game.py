from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController 
import random

app = Ursina() 

shift_click = 0
normal_speed = 5

# создаем объекты модели cube, с текстурой white_cube и заданными координатами
grass_texture = load_texture('assets/cobblestone.png')
# временный костыль пока не появится реализация инвенторя
texture = load_texture('assets/cobblestone.png')

# добавляем персонажа
player = FirstPersonController() 

# активируем невесомость, чтобы персонаж не упал в пустоту
# не ставить на 9 иначе персонаж провалится в блоке, 5 нормально
player.gravity = 5.0 


# создаем новый класс на базе Button и задаем стартовые параметры
# блок
class Voxel(Button):
   def __init__(self, position=(0, 0, 0), texture=grass_texture):
        super().__init__(
            parent=scene, model='assets/block', 
            scale=0.5, texture=texture, position=position,
            origin_y=0.5, color = color.color(0,0,random.uniform(0.9,1)),
            collider='box'
        )
   
   #  добавляем input — встроенную функцию взаимодействия с блоком Voxel:
   #     		если нажали на ПКМ — появится блок
   #     		если нажали на ЛКМ — удалится 
   def input(self, key):
       if self.hovered:
           if key == 'right mouse down':
               Voxel(position=self.position + mouse.normal, texture=texture)
                    
           if key == 'left mouse down':
               destroy(self)

# генерация платформы из блоков Voxel
for x_dynamic in range(16):
   for z_dynamic in range(16):
       Voxel(position=(x_dynamic,0,z_dynamic))


       # Entity(model='assets/block', scale=0.5, texture=grass_texture, position=Vec3(x_dynamic,0,z_dynamic))
       # закомментированная строка Entity нужна на всякий пожарный

sky_texture = load_texture('assets/sky_T.png')

sky = Entity(
           model = 'sphere', texture = sky_texture,
           scale = 1000, double_sided = True
       )

def input(key):

  if key == 'o': # кнопка выхода из игры
    quit()

  if key == 'shift': # кнопка быстрого бега
    global shift_click
    if shift_click % 2 == 0:
      player.speed = normal_speed + 3 # увеличиваем скорость при нажатии
      shift_click += 1
    else:
      player.speed = normal_speed
      shift_click += 1


app.run()