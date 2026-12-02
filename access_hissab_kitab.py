"""
HISSAB KITAB Google Sheets Access & Management Script
Service Account: ledger-bot@ledgerweb.iam.gserviceaccount.com
Spreadsheet ID: 1nhGx50fEs2-lLhMsZbbjJuR8lpIBieIF88kPWxWxv_c
"""

import os
import sys
import gspread

SPREADSHEET_ID = '1nhGx50fEs2-lLhMsZbbjJuR8lpIBieIF88kPWxWxv_c'
SPREADSHEET_TITLE = 'HISSAB KITAB '

def get_client():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(current_dir, 'credentials.json'),
        '/etc/secrets/credentials.json',
        r'C:\Users\sgarm\Downloads\ledger_web\credentials.json'
    ]
    creds_path = None
    for path in candidates:
        if os.path.exists(path):
            creds_path = path
            break
            
    if not creds_path:
        raise FileNotFoundError("credentials.json not found in expected locations.")
        
    return gspread.service_account(filename=creds_path)

def open_hissab_kitab(gc=None):
    if gc is None:
        gc = get_client()
    try:
        return gc.open_by_key(SPREADSHEET_ID)
    except Exception:
        return gc.open(SPREADSHEET_TITLE)

def print_summary():
    gc = get_client()
    sh = open_hissab_kitab(gc)
    print("=" * 60)
    print(f"Spreadsheet : {sh.title.strip()}")
    print(f"ID          : {sh.id}")
    print(f"URL         : {sh.url}")
    print("=" * 60)
    
    for ws in sh.worksheets():
        all_vals = ws.get_all_values()
        non_empty = [r for r in all_vals if any(str(c).strip() for c in r)]
        print(f"\nWorksheet: '{ws.title}'")
        print(f"  Total grid size  : {ws.row_count} rows x {ws.col_count} cols")
        print(f"  Rows with data   : {len(non_empty)}")
        if non_empty:
            print("  Top rows preview :")
            for r in non_empty[:3]:
                trimmed = [c for c in r if str(c).strip()]
                print(f"    {trimmed[:6]}")
            if len(non_empty) > 3:
                last_row = [c for c in non_empty[-1] if str(c).strip()]
                print(f"  Last row: {last_row[:6]}")

def get_sheet_data(sheet_name_or_index=1):
    gc = get_client()
    sh = open_hissab_kitab(gc)
    if isinstance(sheet_name_or_index, int):
        ws = sh.get_worksheet(sheet_name_or_index - 1)
    else:
        ws = sh.worksheet(sheet_name_or_index)
    return ws.get_all_values()

if __name__ == '__main__':
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ('--roshan', '-r'):
            data = get_sheet_data('ROSHAN SINGH RATHORE')
            print(f"=== ROSHAN SINGH RATHORE ({len(data)} rows) ===")
            for r in data:
                if any(str(c).strip() for c in r):
                    print(r[:6])
        elif arg in ('--icici', '-i'):
            data = get_sheet_data('ICICI')
            print(f"=== ICICI ({len(data)} rows) ===")
            for r in data:
                if any(str(c).strip() for c in r):
                    print(r[:6])
        elif arg in ('--sheet', '-s') and len(sys.argv) > 2:
            target = sys.argv[2]
            try:
                target = int(target)
            except ValueError:
                pass
            data = get_sheet_data(target)
            print(f"=== Sheet: {target} ({len(data)} rows) ===")
            for r in data[:20]:
                if any(str(c).strip() for c in r):
                    print(r[:6])
        else:
            print_summary()
    else:
        print_summary()
