import discord
from discord.ext import commands
import json
import os

# Configuración
TOKEN = "MTQwMjE2NjE5OTY4MDUwMzgxOA.GoDVD7.1fn0Q8islQYZLY3epaC4nyL_MkMv3O8xrEzWUA"
PREFIX = "!"
PUNTOS_FILE = "puntos.json"

# Si no existe el archivo de puntos, lo crea
if not os.path.exists(PUNTOS_FILE):
    with open(PUNTOS_FILE, "w") as f:
        json.dump({}, f)

# Funciones para manejar puntos
def cargar_puntos():
    with open(PUNTOS_FILE, "r") as f:
        return json.load(f)

def guardar_puntos(puntos):
    with open(PUNTOS_FILE, "w") as f:
        json.dump(puntos, f, indent=4)

# Configurar intents
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def sumar(ctx, miembro: discord.Member, cantidad: int):
    puntos = cargar_puntos()
    puntos[str(miembro.id)] = puntos.get(str(miembro.id), 0) + cantidad
    guardar_puntos(puntos)
    await ctx.send(f"✅ Se sumaron {cantidad} puntos a {miembro.display_name}")

@bot.command()
@commands.has_permissions(administrator=True)
async def restar(ctx, miembro: discord.Member, cantidad: int):
    puntos = cargar_puntos()
    puntos[str(miembro.id)] = puntos.get(str(miembro.id), 0) - cantidad
    guardar_puntos(puntos)
    await ctx.send(f"❌ Se restaron {cantidad} puntos a {miembro.display_name}")

@bot.command()
async def puntos(ctx, miembro: discord.Member = None):
    if miembro is None:
        miembro = ctx.author
    puntos = cargar_puntos()
    await ctx.send(f"📊 {miembro.display_name} tiene {puntos.get(str(miembro.id), 0)} puntos.")

@bot.command()
async def ranking(ctx):
    puntos = cargar_puntos()
    if not puntos:
        await ctx.send("No hay puntos registrados todavía.")
        return
    ranking = sorted(puntos.items(), key=lambda x: x[1], reverse=True)
    mensaje = "**🏆 Ranking de Intermediarios 🏆**\n"
    for i, (user_id, pts) in enumerate(ranking[:10], start=1):
        usuario = await bot.fetch_user(int(user_id))
        mensaje += f"{i}. {usuario.display_name} — {pts} puntos\n"
    await ctx.send(mensaje)

bot.run(TOKEN)