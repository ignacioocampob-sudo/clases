import requests
from datetime import datetime
import json

# ==============================================
# CONFIGURACIÓN - Pega tu API key aquí
# ==============================================
API_KEY = "2b4591bb017e438f9fd6af65f09a1085"  # Obtén tu key gratis en: https://www.football-data.org/client/register

# ==============================================
# CÓDIGO PRINCIPAL
# ==============================================

def obtener_partidos_real_madrid():
    """
    Obtiene los próximos partidos del Real Madrid
    """
    
    print("🔍 Buscando partidos del Real Madrid...")
    print("-" * 60)
    
    # Headers para la API
    headers = {
        'X-Auth-Token': API_KEY
    }
    
    try:
        # Paso 1: Obtener equipos de La Liga para encontrar el ID del Real Madrid
        print("📡 Conectando con Football-Data.org...")
        url_teams = 'https://api.football-data.org/v4/competitions/PD/teams'
        response_teams = requests.get(url_teams, headers=headers)
        
        if response_teams.status_code == 403:
            print("❌ ERROR: API Key inválida")
            print("👉 Regístrate gratis en: https://www.football-data.org/client/register")
            return
        
        if response_teams.status_code != 200:
            print(f"❌ Error HTTP: {response_teams.status_code}")
            return
        
        teams_data = response_teams.json()
        
        # Buscar Real Madrid
        real_madrid = None
        for team in teams_data['teams']:
            if 'Real Madrid' in team['name']:
                real_madrid = team
                break
        
        if not real_madrid:
            print("❌ No se encontró al Real Madrid")
            return
        
        print(f"✅ Equipo encontrado: {real_madrid['name']}")
        print(f"🏟️  Estadio: {real_madrid['venue']}")
        print()
        
        # Paso 2: Obtener partidos programados
        url_matches = f"https://api.football-data.org/v4/teams/{real_madrid['id']}/matches?status=SCHEDULED"
        response_matches = requests.get(url_matches, headers=headers)
        
        if response_matches.status_code != 200:
            print(f"❌ Error al obtener partidos: {response_matches.status_code}")
            return
        
        matches_data = response_matches.json()
        matches = matches_data.get('matches', [])
        
        if not matches:
            print("📅 No hay partidos programados próximamente")
            return
        
        # Ordenar por fecha
        matches.sort(key=lambda x: x['utcDate'])
        
        # Mostrar partidos
        print(f"🎯 PRÓXIMOS {len(matches)} PARTIDOS DEL REAL MADRID")
        print("=" * 60)
        print()
        
        for i, match in enumerate(matches[:10], 1):  # Mostrar máximo 10
            # Formatear fecha
            fecha_utc = datetime.strptime(match['utcDate'], '%Y-%m-%dT%H:%M:%SZ')
            fecha_local = fecha_utc.strftime('%A, %d de %B de %Y')
            hora_local = fecha_utc.strftime('%H:%M')
            
            # Información del partido
            competicion = match['competition']['name']
            local = match['homeTeam']['shortName'] or match['homeTeam']['name']
            visitante = match['awayTeam']['shortName'] or match['awayTeam']['name']
            
            print(f"🏆 PARTIDO #{i}")
            print(f"   📋 Competición: {competicion}")
            if match.get('matchday'):
                print(f"   📊 Jornada: {match['matchday']}")
            print(f"   🏠 Local:      {local}")
            print(f"   ✈️  Visitante:  {visitante}")
            print(f"   📅 Fecha:      {fecha_local}")
            print(f"   🕐 Hora:       {hora_local} UTC")
            if match.get('venue'):
                print(f"   🏟️  Estadio:    {match['venue']}")
            print()
        
        # Guardar en archivo JSON (opcional)
        with open('partidos_real_madrid.json', 'w', encoding='utf-8') as f:
            json.dump(matches[:10], f, indent=2, ensure_ascii=False)
        
        print("💾 Datos guardados en: partidos_real_madrid.json")
        print("✅ ¡Proceso completado!")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        print("👉 Verifica tu conexión a internet")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")


def mostrar_instrucciones():
    """
    Muestra las instrucciones para obtener la API key
    """
    print()
    print("=" * 60)
    print("📖 INSTRUCCIONES PARA OBTENER TU API KEY")
    print("=" * 60)
    print()
    print("1. Ve a: https://www.football-data.org/client/register")
    print("2. Regístrate con tu email (GRATIS, sin tarjeta)")
    print("3. Confirma tu email")
    print("4. Recibirás un email con tu API Token")
    print("5. Copia el token y pégalo en la línea 8 de este script")
    print("6. Ejecuta el script de nuevo: python script.py")
    print()
    print("=" * 60)
    print()


# ==============================================
# EJECUTAR SCRIPT
# ==============================================

if __name__ == "__main__":
    print()
    print("⚽ PARTIDOS DEL REAL MADRID - FOOTBALL DATA API")
    print("=" * 60)
    print()
    
    # Verificar si hay API key configurada
    if API_KEY == "TU_API_KEY_AQUI" or not API_KEY:
        print("⚠️  No has configurado tu API Key todavía")
        mostrar_instrucciones()
    else:
        obtener_partidos_real_madrid()
    
    print()