import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

# ===========================================================================
# KATALOG SPESIFIKASI SMARTPHONE INDONESIA 2022-2026
# Harga dasar mengacu pada harga ritel resmi di Indonesia (Rp)
# Sumber acuan: Tokopedia/Shopee/erafone harga baru resmi
# ===========================================================================
CATALOG = {
    # -----------------------------------------------------------------------
    # APPLE (iPhone)
    # -----------------------------------------------------------------------
    'Apple': {
        'Flagship': {
            # iPhone 15 / iPhone 14
            'ram': [6], 'rom': [128, 256, 512], 'cam': [48], 'bat': [3349, 3877],
            'layar': (6.1, 6.7),
            'base_price': 14999000,
            'rom_price_step': 2000000  # tiap naik tier ROM +2jt
        },
        'Ultra-Premium': {
            # iPhone 15 Pro Max / 16 Pro Max
            'ram': [8], 'rom': [256, 512, 1024], 'cam': [48], 'bat': [4422, 4685],
            'layar': (6.3, 6.9),
            'base_price': 21999000,
            'rom_price_step': 3000000
        }
    },
    # -----------------------------------------------------------------------
    # SAMSUNG
    # -----------------------------------------------------------------------
    'Samsung': {
        'Entry-Level': {
            # Galaxy A06 / A16
            'ram': [4, 6], 'rom': [64, 128], 'cam': [13, 50], 'bat': [5000],
            'layar': (6.5, 6.7),
            'base_price': 1699000,
            'rom_price_step': 300000
        },
        'Mid-Range': {
            # Galaxy A35 / A55
            'ram': [6, 8], 'rom': [128, 256], 'cam': [50], 'bat': [5000],
            'layar': (6.4, 6.6),
            'base_price': 4999000,
            'rom_price_step': 500000
        },
        'Flagship': {
            # Galaxy S24 / S24+
            'ram': [8, 12], 'rom': [256, 512], 'cam': [50], 'bat': [4000, 4900],
            'layar': (6.2, 6.7),
            'base_price': 13499000,
            'rom_price_step': 1500000
        },
        'Ultra-Premium': {
            # Galaxy S24 Ultra / Z Fold
            'ram': [12], 'rom': [256, 512, 1024], 'cam': [200], 'bat': [5000],
            'layar': (6.8, 7.6),
            'base_price': 19999000,
            'rom_price_step': 2000000
        }
    },
    # -----------------------------------------------------------------------
    # XIAOMI
    # -----------------------------------------------------------------------
    'Xiaomi': {
        'Entry-Level': {
            # Redmi 13 / Redmi A3
            'ram': [4, 6], 'rom': [64, 128], 'cam': [13, 50], 'bat': [5000, 5030],
            'layar': (6.6, 6.8),
            'base_price': 1399000,
            'rom_price_step': 200000
        },
        'Mid-Range': {
            # Redmi Note 13 Pro / POCO X6 Pro
            'ram': [8, 12], 'rom': [256, 512], 'cam': [64, 108, 200], 'bat': [5000, 5100],
            'layar': (6.5, 6.7),
            'base_price': 3499000,
            'rom_price_step': 500000
        },
        'Flagship': {
            # Xiaomi 14 / 14 Ultra
            'ram': [12, 16], 'rom': [256, 512], 'cam': [50], 'bat': [4610, 5000],
            'layar': (6.3, 6.7),
            'base_price': 11999000,
            'rom_price_step': 1500000
        }
    },
    # -----------------------------------------------------------------------
    # OPPO
    # -----------------------------------------------------------------------
    'Oppo': {
        'Entry-Level': {
            # Oppo A18 / A38
            'ram': [4, 6], 'rom': [64, 128], 'cam': [13, 50], 'bat': [5000],
            'layar': (6.5, 6.7),
            'base_price': 1799000,
            'rom_price_step': 300000
        },
        'Mid-Range': {
            # Oppo Reno 12 / Reno 12 Pro
            'ram': [8, 12], 'rom': [256, 512], 'cam': [50, 64], 'bat': [4500, 5000],
            'layar': (6.5, 6.7),
            'base_price': 5499000,
            'rom_price_step': 500000
        },
        'Flagship': {
            # Oppo Find X7 Ultra
            'ram': [12, 16], 'rom': [256, 512], 'cam': [50], 'bat': [5000, 5400],
            'layar': (6.7, 6.8),
            'base_price': 13999000,
            'rom_price_step': 1500000
        }
    },
    # -----------------------------------------------------------------------
    # VIVO
    # -----------------------------------------------------------------------
    'Vivo': {
        'Entry-Level': {
            # Vivo Y18 / Y28
            'ram': [4, 6], 'rom': [64, 128], 'cam': [13, 50], 'bat': [5000, 6000],
            'layar': (6.5, 6.7),
            'base_price': 1699000,
            'rom_price_step': 300000
        },
        'Mid-Range': {
            # Vivo V30 / V30 Pro
            'ram': [8, 12], 'rom': [256, 512], 'cam': [50, 64], 'bat': [4600, 5000],
            'layar': (6.6, 6.8),
            'base_price': 5299000,
            'rom_price_step': 500000
        },
        'Flagship': {
            # Vivo X100 Pro / X200 Pro
            'ram': [12, 16], 'rom': [256, 512], 'cam': [50], 'bat': [5000, 5400],
            'layar': (6.7, 6.8),
            'base_price': 13499000,
            'rom_price_step': 1500000
        }
    },
    # -----------------------------------------------------------------------
    # REALME
    # -----------------------------------------------------------------------
    'Realme': {
        'Entry-Level': {
            # Realme C67 / Realme C75
            'ram': [4, 6, 8], 'rom': [64, 128, 256], 'cam': [13, 50], 'bat': [5000],
            'layar': (6.6, 6.7),
            'base_price': 1599000,
            'rom_price_step': 200000
        },
        'Mid-Range': {
            # Realme 12 Pro / GT Neo 5
            'ram': [8, 12], 'rom': [256, 512], 'cam': [64, 108], 'bat': [5000, 5240],
            'layar': (6.6, 6.7),
            'base_price': 4299000,
            'rom_price_step': 500000
        }
    },
    # -----------------------------------------------------------------------
    # INFINIX
    # -----------------------------------------------------------------------
    'Infinix': {
        'Entry-Level': {
            # Infinix Smart 8 / Hot 40
            'ram': [4, 6, 8], 'rom': [64, 128, 256], 'cam': [13, 50], 'bat': [5000, 6000],
            'layar': (6.6, 6.8),
            'base_price': 1099000,
            'rom_price_step': 150000
        },
        'Mid-Range': {
            # Infinix Note 40 / GT 20 Pro
            'ram': [8, 12], 'rom': [256, 512], 'cam': [64, 108], 'bat': [5000, 5500],
            'layar': (6.7, 6.8),
            'base_price': 2999000,
            'rom_price_step': 400000
        }
    }
}


def generate_smartphone_data(num_samples=5000):
    data = []
    brands = list(CATALOG.keys())
    
    for _ in range(num_samples):
        brand = random.choice(brands)
        tiers = list(CATALOG[brand].keys())
        tier = random.choice(tiers)
        specs = CATALOG[brand][tier]
        
        # Pilih spesifikasi secara random
        ram = random.choice(specs['ram'])
        rom_options = specs['rom']
        rom = random.choice(rom_options)
        cam = random.choice(specs['cam'])
        battery = random.choice(specs['bat'])
        
        # Layar berdasarkan rentang per brand+tier
        layar_min, layar_max = specs['layar']
        screen_size = round(random.uniform(layar_min, layar_max), 1)
        
        year = random.choice([2022, 2023, 2024, 2025, 2026])
        
        # ----- HITUNG HARGA REALISTIS -----
        base = specs['base_price']
        
        # Harga naik berdasarkan ROM tier (posisi di list)
        rom_index = rom_options.index(rom)
        rom_premium = rom_index * specs['rom_price_step']
        
        # Harga naik berdasarkan RAM (per 2GB ekstra dari minimum)
        ram_min = min(specs['ram'])
        ram_premium = ((ram - ram_min) // 2) * 500000
        
        # Harga naik berdasarkan kamera (per 50MP ekstra)
        cam_min = min(specs['cam'])
        cam_premium = max(0, (cam - cam_min)) * 8000
        
        # Depresiasi harga per tahun (15-20%)
        years_old = 2026 - year
        depreciation_rate = random.uniform(0.15, 0.20)
        depreciation = years_old * depreciation_rate
        
        price = (base + rom_premium + ram_premium + cam_premium)
        price = price * (1 - depreciation)
        
        # Noise realistis ±4%
        noise = random.uniform(0.96, 1.04)
        price = price * noise
        
        # Pembulatan ke format harga "cantik" (ratusan ribu)
        price = round(price / 100000) * 100000 - 1000
        if price < 999000:
            price = 999000
        
        data.append({
            'Merek': brand,
            'Tipe_Kelas': tier,
            'RAM': ram,
            'ROM': rom,
            'Ukuran_Layar': screen_size,
            'Kamera': cam,
            'Baterai': battery,
            'Tahun_Rilis': year,
            'Harga_IDR': int(price)
        })
        
    df = pd.DataFrame(data)
    return df


if __name__ == "__main__":
    print("=" * 50)
    print("  GENERATOR DATASET HARGA SMARTPHONE INDONESIA")
    print("=" * 50)
    df = generate_smartphone_data(5000)
    df.to_csv("dataset_hp_indo.csv", index=False)
    
    print(f"\nTotal data: {len(df)} baris")
    print(f"\nRentang harga per Merek & Kelas:")
    print("-" * 50)
    summary = df.groupby(['Merek', 'Tipe_Kelas'])['Harga_IDR'].agg(['min', 'max', 'mean']).reset_index()
    for _, row in summary.iterrows():
        print(f"  {row['Merek']:10s} | {row['Tipe_Kelas']:15s} | Rp {row['min']:>12,.0f} - Rp {row['max']:>12,.0f} (Rata2: Rp {row['mean']:>12,.0f})")
    
    print(f"\nDataset disimpan sebagai dataset_hp_indo.csv!")
