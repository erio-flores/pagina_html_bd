const SUPABASE_URL = "https://zlnfblnwpmokknsvatcn.supabase.co";
const SUPABASE_KEY = "Tsb_publishable_mB-dzVsAFNqeKKdy3RSH5g_eI1U4ZJ3";

const res = await fetch(${SUPABASE_URL}/rest/v1/leads, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "apikey": SUPABASE_KEY,
    "Authorization": Bearer ${SUPABASE_KEY},
    "Prefer": "return=minimal"
  },
  body: JSON.stringify({ nombre, correo })
});