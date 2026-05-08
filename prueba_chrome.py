# Simulación avanzada de lectura en Chrome con detección de intervención humana
#AUTOR BRAYAN VELANDIA 

import pyautogui as p
import random
import keyboard
import time

stop_key_combination = 'ctrl+q'

# --- NUEVA CONFIGURACIÓN ---
# Tiempo (en segundos) que el PC debe estar sin tocarse para que el script retome el control
REQUIRED_IDLE_TIME = 10.0 

# Variables globales para detectar la intervención humana
script_sleeping = False
user_interacted = False

# Hook que detecta si oprimes cualquier tecla físicamente
def on_any_key(event):
    global user_interacted
    # Solo registramos interacción si el script está "descansando". 
    # Esto evita que las teclas que presiona PyAutoGUI auto-pausen el script.
    if script_sleeping:
        user_interacted = True

# Activamos el sensor de teclado en segundo plano
keyboard.on_press(on_any_key)
# ---------------------------

# Pausa interna de seguridad de PyAutoGUI para evitar bloqueos
p.PAUSE = random.uniform(0.1, 0.3)

# Obtener resolución de la pantalla para movimientos dirigidos
screen_width, screen_height = p.size()

def human_like_mouse_movement():
    x_nudge = random.randint(-250, 250)
    y_nudge = random.randint(-250, 250)
    duration = random.uniform(0.7, 2.5)
    eases = [p.easeInQuad, p.easeOutQuad, p.easeInOutQuad, p.easeOutCubic]
    p.move(x_nudge, y_nudge, duration=duration, tween=random.choice(eases))

def move_mouse_out_of_way():
    x_target = random.choice([50, screen_width - 50])
    y_target = random.randint(100, screen_height - 100)
    duration = random.uniform(1.0, 3.0)
    p.moveTo(x_target, y_target, duration=duration, tween=p.easeInOutQuad)

def mouse_wiggle():
    p.move(15, 0, duration=0.1)
    p.move(-30, 0, duration=0.1)
    p.move(15, 0, duration=0.1)

def random_text_selection():
    p.mouseDown()
    p.move(random.randint(50, 250), random.randint(-10, 20), duration=random.uniform(0.5, 1.5))
    p.mouseUp()
    if random.choice([True, False]):
        time.sleep(random.uniform(0.5, 1.2))
        p.click()

def switch_browser_tab():
    if random.choice([True, False]):
        p.hotkey('ctrl', 'tab')
    else:
        p.hotkey('ctrl', 'shift', 'tab')
    time.sleep(random.uniform(0.5, 1.5))

def random_idle_click():
    if random.random() < 0.2: 
        p.click(button='right')
        time.sleep(random.uniform(0.5, 1.0))
        p.press('esc')
    else:
        p.click()

def open_start_menu_distraction():
    p.press('win')
    time.sleep(random.uniform(0.8, 2.0))
    p.press('esc')

# --- BUCLE PRINCIPAL ---

def simulate_reading_activity():
    global script_sleeping, user_interacted
    print(f"Iniciando MODO LECTURA AVANZADO. Presiona '{stop_key_combination}' para apagar definitivamente.")
    print(f"Nota: Si mueves el ratón o tecleas, el script se pausará y volverá {REQUIRED_IDLE_TIME}s después de que termines.")
    
    while True:
        if keyboard.is_pressed(stop_key_combination):
            break

        # Apagamos sensores mientras el script ejecuta la acción para evitar falsos positivos
        script_sleeping = False

        # Catálogo de acciones
        actions = [
            'move_mouse', 'micro_move', 'scroll_down', 'scroll_up', 
            'key_reading', 'key_modifier', 'mouse_wiggle', 'move_to_corner', 
            'switch_window', 'text_selection', 'switch_tab', 'idle_click', 'start_menu'
        ]
        
        weights = [20, 15, 25, 5, 10, 5, 5, 5, 8, 12, 8, 5, 2]

        action = random.choices(actions, weights=weights, k=1)[0]

        # Ejecutar acción
        if action == 'move_mouse': human_like_mouse_movement()
        elif action == 'micro_move': p.move(random.randint(-15, 15), random.randint(-15, 15), duration=random.uniform(0.3, 0.8))
        elif action == 'scroll_down': p.scroll(random.randint(-400, -100)) 
        elif action == 'scroll_up': p.scroll(random.randint(50, 200)) 
        elif action == 'key_reading': p.press(random.choice(['down', 'down', 'up', 'pagedown'])) 
        elif action == 'key_modifier': p.press(random.choice(['shift', 'ctrl', 'alt', 'esc']))
        elif action == 'mouse_wiggle': mouse_wiggle()
        elif action == 'move_to_corner': move_mouse_out_of_way()
        elif action == 'switch_window':
            p.hotkey('alt', 'tab')
            time.sleep(random.uniform(0.5, 1.5))
        elif action == 'text_selection': random_text_selection()
        elif action == 'switch_tab': switch_browser_tab()
        elif action == 'idle_click': random_idle_click()
        elif action == 'start_menu': open_start_menu_distraction()

        # Generar tiempo de pausa
        rand_pause = random.random()
        if rand_pause < 0.05:
            sleep_time = random.uniform(20, 40)
            print(f"[{action}] Lectura profunda... ({sleep_time:.1f}s)")
        elif rand_pause < 0.35:
            sleep_time = random.uniform(6, 14)
            print(f"[{action}] Pausa media... ({sleep_time:.1f}s)")
        else:
            sleep_time = random.uniform(1.0, 5)
            print(f"[{action}] Interacción rápida... ({sleep_time:.1f}s)")
        
        # --- BUCLE DE ESPERA INTELIGENTE ---
        
        # Activamos los sensores justo antes de entrar a dormir
        script_sleeping = True
        user_interacted = False
        last_mouse_pos = p.position()
        t_end = time.time() + sleep_time
        
        while time.time() < t_end:
            if keyboard.is_pressed(stop_key_combination):
                print("\nSimulación detenida manualmente. Bienvenido de vuelta.")
                return 
            
            # Revisar si moviste el ratón
            current_pos = p.position()
            if current_pos != last_mouse_pos:
                user_interacted = True
            
            # Si tocaste el teclado o el ratón, entra en modo PAUSA
            if user_interacted:
                print("\n[!] Intervención humana detectada. El script te ha cedido el control.")
                tiempo_inactivo = 0.0
                
                # Bucle de vigilancia: Espera hasta que sueltes la PC por REQUIRED_IDLE_TIME segundos
                while tiempo_inactivo < REQUIRED_IDLE_TIME:
                    if keyboard.is_pressed(stop_key_combination):
                        print("\nSimulación detenida manualmente.")
                        return
                    
                    time.sleep(0.2)
                    nueva_pos = p.position()
                    
                    # Si sigues moviendo el ratón o tecleando, el cronómetro vuelve a cero
                    if nueva_pos != current_pos or user_interacted:
                        tiempo_inactivo = 0.0
                        current_pos = nueva_pos
                        user_interacted = False # Consumimos la señal para seguir evaluando
                    else:
                        tiempo_inactivo += 0.2
                        
                print("\n[+] PC inactiva. Retomando la simulación automática...")
                # Al confirmar inactividad, rompemos el bucle para lanzar una acción de inmediato
                break
            
            time.sleep(0.1)

if __name__ == "__main__":
    simulate_reading_activity()