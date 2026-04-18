import os
import discord
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} başarıyla giriş yaptı!")

@bot.command()
async def i(ctx, konu: str = ""):
    konu = konu.lower()

    if konu == "yemek":
        await ctx.send("🍱 **Yemek:** Porsiyonları ayarlayın, organik atıkları kompost yapın.")
        
        
        dosya_adi = "mizahsız.webp"
        dosya_yolu = f"images/{dosya_adi}"
        
        if os.path.exists(dosya_yolu):
            with open(dosya_yolu, 'rb') as f:
                picture = discord.File(f)
                await ctx.send(file=picture)
        else:
            await ctx.send("Resim dosyası bulunamadı!")

    elif konu == "su":
        await ctx.send("💧 **Su:** Bulaşık makinesini tam doldurun. Diş fırçalarken musluğu kapatmak dakikada 12 litre su kurtarır.")

    elif konu == "kaynak":
        await ctx.send("♻️ **Kaynak:** Kağıt, cam ve plastikleri geri dönüşüme kazandırarak doğayı koruyun.")

    elif konu == "doğal gaz":
        await ctx.send("🔥 **Doğal Gaz:** Isı yalıtımı yaptırın ve kombi derecesini ihtiyaca göre optimize edin.")

    elif konu == "elektrik":
        await ctx.send("💡 **Elektrik:** Gereksiz ışıkları söndürün, tasarruflu ampul kullanın.")

    else:
       
        await ctx.send("Lütfen bir konu seçin: `yemek`, `su`, `kaynak`, `doğal gaz`, `elektrik`.")

bot.run("")
