import pandas as pd
import sqlite3
import os
import time

# Konfiguracja schematu docelowego.
TARGET_COLUMNS = ['data', 'typ', 'kategoria', 'opis', 'kwota']

# Transform

def process_csv_sales(filepath):
    print(f"   Reading CSV: {os.path.basename(filepath)}")
    df = pd.read_csv(filepath)
   
    df['kwota'] = df['qty'] * df['unit_price']

    df = df.rename(columns={
        'order_date': 'data',
        'product_name': 'opis'
    })
    
    df['typ'] = 'PRZYCHOD'
    df['kategoria'] = 'Sprzedaż Sklep'
    
    return df[TARGET_COLUMNS]

def process_json_marketing(filepath):
    print(f"   Reading JSON: {os.path.basename(filepath)}")
    df = pd.read_json(filepath)
    
    df = df.rename(columns={
        'day': 'data',
        'cost': 'kwota',   
        'campaign': 'opis'
    })
    
    df['typ'] = 'KOSZT'
    df['kategoria'] = 'Marketing'
    
    return df[TARGET_COLUMNS]

# Moduł AI

def mock_ai_invoice_extraction(filename):
    """Symulacja AI - zwraca dane w formacie słownika."""
    time.sleep(0.5) 
    return {
        "invoice_number": "FV/2024/05/10",
        "issue_date": "2024-05-10",
        "total_amount": 145.20,
        "vendor": "PGE Obrót S.A.",
        "description": "Faktura za prąd"
    }

def process_invoice_ai(filepath):
    print(f"AI Processing PDF: {os.path.basename(filepath)}")
    
    ai_data = mock_ai_invoice_extraction(filepath)
    
    # DataFrame
    df = pd.DataFrame([ai_data])
    
    df = df.rename(columns={
        'issue_date': 'data',
        'total_amount': 'kwota', 
        'vendor': 'opis'
    })
    
    df['typ'] = 'KOSZT'
    df['kategoria'] = 'Faktura Operacyjna'
    
    return df[TARGET_COLUMNS]
 
# Główna pętla
def main():
    print("--- START ETL PIPELINE ---")
    
    input_folder = 'input_data'
    db_file = 'finanse_firmy.db'
    all_data_frames = [] 
    
    if not os.path.exists(input_folder):
        print("Błąd: Brak folderu input_data. Uruchom najpierw generuj_dane.py!")
        return

    for filename in os.listdir(input_folder):
        filepath = os.path.join(input_folder, filename)
        
        try:
            processed_df = None 
            
            if filename.endswith('.csv'):
                processed_df = process_csv_sales(filepath)
            elif filename.endswith('.json'):
                processed_df = process_json_marketing(filepath)
            elif filename.endswith(('.pdf', '.png')):
                processed_df = process_invoice_ai(filepath)
            
            if processed_df is not None:
                all_data_frames.append(processed_df)
                
        except Exception as e:
            print(f"KRYTYCZNY BŁĄD przy pliku {filename}: {e}")

    # Łączenie i zapis
    if all_data_frames:
        print("\nScalanie danych...")
        final_df = pd.concat(all_data_frames, ignore_index=True)
        
        # Sortowanie po dacie
        final_df = final_df.sort_values(by='data')
        
        print("\nWYNIK KOŃCOWY:")
        print(final_df)
        
        # Zapis do bazy
        conn = sqlite3.connect(db_file)
        final_df.to_sql('transakcje', conn, if_exists='replace', index=False)
        conn.close()
        
        # Prosty bilans
        przychody = final_df[final_df['typ']=='PRZYCHOD']['kwota'].sum()
        koszty = final_df[final_df['typ']=='KOSZT']['kwota'].sum()
        print(f"\nBILANS: +{przychody} - {koszty} = {przychody - koszty:.2f} PLN")
        
    else:
        print("Nie udało się przetworzyć żadnych danych.")

if __name__ == "__main__":
    main()