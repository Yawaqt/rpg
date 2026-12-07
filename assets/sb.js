/* Monolith RPG: Supabase connection (publishable key, safe for browsers; access is controlled by row-level security) */
window.RPG_SB={url:"https://bhxgtnnafdbbldzlehlw.supabase.co",key:"sb_publishable_vnO5DSg9k0qlfRqpPPhXhA_Tl6q2vmQ"};
window.rpgClient=function(){if(!window.__rpgsb)window.__rpgsb=window.supabase.createClient(RPG_SB.url,RPG_SB.key,{auth:{persistSession:true,autoRefreshToken:true}});return window.__rpgsb};
