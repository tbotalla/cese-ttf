#!/usr/bin/env python3
"""
Wireframe de la interfaz de usuario de la PWA
Estilo hand-drawn/caricaturesco similar a Balsamiq
"""
from PIL import Image, ImageDraw, ImageFont
import random

# Canvas
W, H = 720, 930  # Aumentar altura para acomodar caja de rumbo más alta
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)

# Colores
gray_light = '#f5f5f5'
gray_border = '#888888'
blue_accent = '#4a90e2'
text_dark = '#333333'
white = '#ffffff'

# Fuentes
try:
    font_title = ImageFont.truetype('/usr/share/fonts/liberation-sans/LiberationSans-Bold.ttf', 24)
    font_normal = ImageFont.truetype('/usr/share/fonts/liberation-sans/LiberationSans-Regular.ttf', 22)
    font_small = ImageFont.truetype('/usr/share/fonts/liberation-sans/LiberationSans-Regular.ttf', 19)
    font_tiny = ImageFont.truetype('/usr/share/fonts/liberation-sans/LiberationSans-Regular.ttf', 16)
except:
    font_title = ImageFont.load_default()
    font_normal = ImageFont.load_default()
    font_small = ImageFont.load_default()
    font_tiny = ImageFont.load_default()

def draw_rounded_rect(draw, xy, radius=12, fill=None, outline=None, width=2):
    """Dibuja rectángulo con esquinas redondeadas"""
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

# ==== HEADER (conexión Bluetooth, paquetes, hora IP) ====
header_h = 70
draw_rounded_rect(d, (20, 20, W-20, 20+header_h), radius=8, fill=gray_light, outline=gray_border, width=2)

# Icono Bluetooth (círculo)
d.ellipse((35, 35, 55, 55), fill=blue_accent, outline=blue_accent)
d.text((40, 38), 'B', fill=white, font=font_small)

# Texto conexión
d.text((70, 28), 'Conectado BT05', fill=text_dark, font=font_small)
d.text((70, 50), 'Paquetes: 1,248', fill=text_dark, font=font_tiny)
d.text((70, 68), 'Hora: 10:32:41', fill=text_dark, font=font_tiny)

# Botón cerrar
d.rectangle((W-50, 30, W-30, 50), outline=gray_border, width=2)
d.line((W-45, 35, W-35, 45), fill=gray_border, width=2)
d.line((W-45, 45, W-35, 35), fill=gray_border, width=2)

# ==== MAPA CON CUADRÍCULA ====
map_y = 110
map_h = 230
draw_rounded_rect(d, (20, map_y, W-20, map_y+map_h), radius=8, fill=white, outline=gray_border, width=2)

# Título "Mapa"
d.text((30, map_y+10), 'Mapa', fill=text_dark, font=font_normal)

# Botón "En vivo"
btn_x = W - 135
d.rectangle((btn_x, map_y+8, btn_x+100, map_y+32), outline=gray_border, width=2, fill=white)
d.ellipse((btn_x+72, map_y+13, btn_x+88, map_y+29), fill='#00cc00', outline='#00cc00')
d.text((btn_x+10, map_y+10), 'En vivo', fill=text_dark, font=font_tiny)

# Área del mapa con cuadrícula ortogonal
map_area_x1, map_area_y1 = 35, map_y + 50
map_area_x2, map_area_y2 = W - 35, map_y + map_h - 15

# Fondo del mapa
d.rectangle((map_area_x1, map_area_y1, map_area_x2, map_area_y2), fill='#fafafa', outline=None)

# Cuadrícula simple
cell_w = (map_area_x2 - map_area_x1) // 6
cell_h = (map_area_y2 - map_area_y1) // 5

# Líneas verticales
for i in range(7):
    x = map_area_x1 + i * cell_w
    d.line((x, map_area_y1, x, map_area_y2), fill='#cccccc', width=1)

# Líneas horizontales
for i in range(6):
    y = map_area_y1 + i * cell_h
    d.line((map_area_x1, y, map_area_x2, y), fill='#cccccc', width=1)

# Marcador de posición en el mapa (pin rojo)
pin_x = (map_area_x1 + map_area_x2) // 2
pin_y = (map_area_y1 + map_area_y2) // 2
d.ellipse((pin_x-10, pin_y-10, pin_x+10, pin_y+10), fill='#ff4444', outline='#cc0000', width=2)

# Botón "+" para zoom - centrado
plus_btn_r = 20
plus_btn_cx = W - 45
plus_btn_cy = map_y + map_h - 35
d.ellipse((plus_btn_cx-plus_btn_r, plus_btn_cy-plus_btn_r, 
           plus_btn_cx+plus_btn_r, plus_btn_cy+plus_btn_r), 
          fill=white, outline=gray_border, width=2)
d.text((plus_btn_cx-8, plus_btn_cy-14), '+', fill=text_dark, font=font_title)

# ==== VELOCIDAD | INCLINACIÓN | RUMBO ====
info_y = map_y + map_h + 20
info_h = 95  # Aumentar de 85 a 95 para dar más espacio arriba
draw_rounded_rect(d, (20, info_y, W-20, info_y+info_h), radius=8, fill=gray_light, outline=gray_border, width=2)

# IZQUIERDA: Velocidad (bajar un poco)
d.text((40, info_y+20), 'Velocidad', fill=text_dark, font=font_small)
d.text((40, info_y+50), '0.0 km/h', fill=text_dark, font=font_title)

# CENTRO: Inclinación (misma disposición tipográfica que Rumbo: etiqueta + valor grande)
panel_w = W - 40
col_w = panel_w / 3
incl_x = int(20 + col_w + 25)
d.text((incl_x, info_y + 20), 'Inclinación', fill=text_dark, font=font_small)
d.text((incl_x + 15, info_y + 50), '0°', fill=text_dark, font=font_title)

# DERECHA: Rumbo + brújula (bajar un poco)
compass_cx = W - 70
compass_cy = info_y + 55  # Bajar de 50 a 55
compass_r = 28

d.ellipse((compass_cx-compass_r, compass_cy-compass_r, compass_cx+compass_r, compass_cy+compass_r), 
          outline=gray_border, width=2)

# Aguja apuntando al Norte (más corta)
arrow_len = compass_r - 10  # Reducida de -6 a -10
d.line((compass_cx, compass_cy, compass_cx, compass_cy-arrow_len), fill='#cc0000', width=4)
d.polygon([(compass_cx, compass_cy-arrow_len-7), 
           (compass_cx-6, compass_cy-arrow_len), 
           (compass_cx+6, compass_cy-arrow_len)], fill='#cc0000')

# Letra N MUY ARRIBA para no solaparse con nada
d.text((compass_cx-8, compass_cy-compass_r-25), 'N', fill=text_dark, font=font_normal)

# Texto "Rumbo" a la izquierda de la brújula (bajar un poco)
rumbo_x = compass_cx - compass_r - 95
d.text((rumbo_x, info_y+20), 'Rumbo', fill=text_dark, font=font_small)
d.text((rumbo_x+15, info_y+50), '0°', fill=text_dark, font=font_title)

# ==== IMU LSM6DS0 (lado izquierdo) - CAJA MÁS GRANDE ====
imu_y = info_y + info_h + 20
imu_h = 250  # Aumentar de 220 a 250
half_w = W // 2 - 15

draw_rounded_rect(d, (20, imu_y, 20+half_w, imu_y+imu_h), radius=8, fill=white, outline=gray_border, width=2)

# Título con más margen
d.text((35, imu_y+15), 'IMU LSM6DS0', fill=text_dark, font=font_normal)

# Botón OK
ok_x = 20 + half_w - 75
d.rectangle((ok_x, imu_y+12, ok_x+55, imu_y+40), outline=gray_border, width=2, fill=white)
d.text((ok_x+12, imu_y+16), 'OK', fill=text_dark, font=font_small)

# Acelerómetro - más separado
acc_y = imu_y + 65
d.text((35, acc_y), 'Aceleración (m/s²)', fill=text_dark, font=font_small)

col_spacing = (half_w - 50) // 3
col1_x = 45
col2_x = col1_x + col_spacing
col3_x = col2_x + col_spacing

d.text((col1_x+5, acc_y+32), 'ax', fill=text_dark, font=font_tiny)
d.text((col2_x+5, acc_y+32), 'ay', fill=text_dark, font=font_tiny)
d.text((col3_x+5, acc_y+32), 'az', fill=text_dark, font=font_tiny)

d.text((col1_x-5, acc_y+58), '-0.012', fill=text_dark, font=font_small)
d.text((col2_x, acc_y+58), '0.008', fill=text_dark, font=font_small)
d.text((col3_x, acc_y+58), '0.010', fill=text_dark, font=font_small)

# Giroscopio - MÁS ESPACIO para que no se pegue al borde inferior
gyr_y = acc_y + 100
d.text((35, gyr_y), 'Giroscopio (°/s)', fill=text_dark, font=font_small)

d.text((col1_x+5, gyr_y+32), 'gx', fill=text_dark, font=font_tiny)
d.text((col2_x+5, gyr_y+32), 'gy', fill=text_dark, font=font_tiny)
d.text((col3_x+5, gyr_y+32), 'gz', fill=text_dark, font=font_tiny)

d.text((col1_x, gyr_y+58), '0.06', fill=text_dark, font=font_small)
d.text((col2_x-5, gyr_y+58), '-0.12', fill=text_dark, font=font_small)
d.text((col3_x, gyr_y+58), '0.00', fill=text_dark, font=font_small)

# ==== GPS NEO M8N (lado derecho) - CAJA MÁS GRANDE ====
gps_x = W // 2 + 5
draw_rounded_rect(d, (gps_x, imu_y, W-20, imu_y+imu_h), radius=8, fill=gray_light, outline=gray_border, width=2)

d.text((gps_x+15, imu_y+15), 'GPS NEO-M8N', fill=text_dark, font=font_normal)

# Botón Fix
fix_x = W - 90
d.rectangle((fix_x, imu_y+12, fix_x+60, imu_y+40), outline=gray_border, width=2, fill=white)
d.text((fix_x+16, imu_y+16), 'Fix', fill=text_dark, font=font_small)

# Datos GPS - más espaciados
gps_data_y = imu_y + 70
row_data = [
    ('Satélites', '12'),
    ('Tipo de Fix', '3D'),
    ('Latitud', '-34.4489°'),
    ('Longitud', '-70.6653°'),
    ('Altitud', '820.4 m'),
]

for i, (label, value) in enumerate(row_data):
    y_pos = gps_data_y + i * 34  # Más espacio entre filas
    d.text((gps_x+20, y_pos), label, fill=text_dark, font=font_small)
    d.text((W-160, y_pos), value, fill=text_dark, font=font_small)

# ==== TEMPERATURA ====
temp_y = imu_y + imu_h + 20
temp_h = 55
draw_rounded_rect(d, (20, temp_y, W-20, temp_y+temp_h), radius=8, fill=white, outline=gray_border, width=2)

d.text((40, temp_y+15), 'Temperatura (°C)', fill=text_dark, font=font_small)
d.text((W-120, temp_y+15), '24.3', fill=text_dark, font=font_title)

# ==== LOG BLE (footer) ====
log_y = temp_y + temp_h + 20
log_h = 50
draw_rounded_rect(d, (20, log_y, W-20, log_y+log_h), radius=8, fill=gray_light, outline=gray_border, width=2)

d.text((W//2-50, log_y+15), 'Log BLE', fill=text_dark, font=font_normal)

# Dropdown indicator
d.polygon([(W-50, log_y+22), (W-40, log_y+32), (W-30, log_y+22)], fill=text_dark)

# Guardar
img.save('/home/tbotalla/workspace/cese-ttf/Figures/wireframe-app-movil.png')
img.save('/home/tbotalla/workspace/cese-ttf/Figures/wireframe-app-movil.jpg', quality=95)

print('✓ Wireframe ajustado:')
print('  - Panel central: Inclinación 0° entre velocidad y rumbo')
print('  - Letra N del rumbo más arriba (sin solaparse con flecha/círculo/borde)')
print('  - Cajas IMU y GPS más grandes (220→250px alto)')
print('  - Más espacio para valores de giroscopio')
print('  - Altura total:', H, 'px')
print('  - Giroscopio en °/s: 0.06, -0.12, 0.00')
