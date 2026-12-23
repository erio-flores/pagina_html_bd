import csv, os
from  dotenv import  load_dotenv
from supabase import create_client, Client

load_dotenv()

supabase = create_client(os.environ.get("SUPABASE_URL"), os.environ.get("SUPABASE_ANON_KEY"))
rows = supabase.table("leads").select("*").execute().data

with open("leads_export.csv", "w", newline="", encoding="utf-8") as f:
  w = csv.DictWriter(f, fieldnames=["id","created_at","nombre","correo"])
  w.writeheader()
  w.writerows(rows)