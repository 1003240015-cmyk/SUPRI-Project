import logging
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from menu_data import MENU_ITEMS
from audio_service import bunyikan_pesanan

# Konfigurasi Logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- KONFIGURASI TOKEN ---
# Ganti string di bawah dengan TOKEN dari @BotFather
TOKEN = "GANTI_DENGAN_TOKEN_TELEGRAM_ANDA_DISINI"

# Global Variable untuk Keranjang (Cart) sementara
# Format: {user_id: [list_kode_menu]}
user_carts = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menampilkan pesan selamat datang dan menu utama."""
    user = update.effective_user
    welcome_text = (
        f"Halo {user.first_name}! \n"
        "Selamat datang di **SUPRI (Sistem Unit Pelayan Resto Interaktif)**.\n\n"
        "Silakan pilih menu di bawah ini:"
    )
    
    keyboard = []
    # Membuat tombol menu dari data
    for key, val in MENU_ITEMS.items():
        btn_text = f"{val['nama']} - Rp{val['harga']}"
        keyboard.append([InlineKeyboardButton(btn_text, callback_data=f"add_{key}")])
    
    keyboard.append([InlineKeyboardButton(" Gacha Menu (Acak)", callback_data="gacha")])
    keyboard.append([InlineKeyboardButton(" Lihat Keranjang & Checkout", callback_data="view_cart")])

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani setiap klik tombol."""
    query = update.callback_query
    await query.answer() # Memberi tahu telegram bahwa tombol ditekan
    
    data = query.data
    user_id = query.from_user.id

    # Inisialisasi keranjang user jika belum ada
    if user_id not in user_carts:
        user_carts[user_id] = []

    # --- LOGIKA TAMBAH MENU ---
    if data.startswith("add_"):
        item_id = data.split("_")[1]
        item_name = MENU_ITEMS[item_id]['nama']
        user_carts[user_id].append(item_id)
        await query.edit_message_text(f" **{item_name}** berhasil ditambahkan ke keranjang!\n\nMau pesan lagi? Klik /start")

    # --- LOGIKA GACHA ---
    elif data == "gacha":
        random_id = random.choice(list(MENU_ITEMS.keys()))
        item_name = MENU_ITEMS[random_id]['nama']
        user_carts[user_id].append(random_id)
        await query.edit_message_text(f" Gacha memilihkan untukmu:\n**{item_name}**\n\nMenu otomatis masuk keranjang! Klik /start untuk menu lain.")

    # --- LOGIKA LIHAT KERANJANG ---
    elif data == "view_cart":
        if not user_carts[user_id]:
            await query.edit_message_text("Keranjangmu masih kosong. Silakan pesan dulu! Klik /start")
            return

        cart_text = " **Keranjang Pesanan:**\n"
        total_price = 0
        items_summary = {}

        # Hitung total dan grouping item
        for item_id in user_carts[user_id]:
            name = MENU_ITEMS[item_id]['nama']
            price = MENU_ITEMS[item_id]['harga']
            total_price += price
            if name in items_summary:
                items_summary[name] += 1
            else:
                items_summary[name] = 1

        # Susun teks struk
        audio_text = f"Pesanan baru dari {query.from_user.first_name}. "
        for name, qty in items_summary.items():
            cart_text += f"- {name} x{qty}\n"
            audio_text += f"{qty} buah {name}. "
        
        cart_text += f"\n**Total: Rp{total_price:,}**"
        
        # Tombol Konfirmasi
        keyboard = [[InlineKeyboardButton(" KIRIM PESANAN SEKARANG", callback_data="checkout")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        # Simpan teks audio di context user untuk dipanggil saat checkout
        context.user_data['audio_order'] = audio_text
        
        await query.edit_message_text(cart_text, reply_markup=reply_markup)

    # --- LOGIKA CHECKOUT (Trigger Audio) ---
    elif data == "checkout":
        if 'audio_order' in context.user_data:
            teks_suara = context.user_data['audio_order']
            
            # 1. Update Tampilan CLI (KDS Sederhana)
            print("\n" + "="*40)
            print(f"  PESANAN BARU MASUK!  ")
            print(f"User: {query.from_user.first_name}")
            print(f"Isi: {teks_suara}")
            print("="*40 + "\n")
            
            # 2. Kirim balasan ke user
            await query.edit_message_text(" Pesanan terkirim! Mohon tunggu, pesananmu sedang disiapkan.")
            
            # 3. KOSONGKAN KERANJANG
            user_carts[user_id] = []

            # 4. BUNYIKAN SUARA DI SERVER (Blocking process ditaruh di akhir atau gunakan thread terpisah idealnya)
            bunyikan_pesanan(teks_suara)
            
        else:
            await query.edit_message_text("Terjadi kesalahan data. Silakan ulang dari /start")

def main():
    """Fungsi utama."""
    print("Sistem SUPRI Berjalan...")
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))

    application.run_polling()

if __name__ == "__main__":
    main()